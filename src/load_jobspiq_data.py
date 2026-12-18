"""Validate and load Jobspiq aggregate datasets into PostgreSQL."""

import os
from pathlib import Path

import pandas as pd
import psycopg
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw" / "jobspiq"

SKILLS_FILE = DATA_DIR / "skills-demand-india.csv"
SALARIES_FILE = DATA_DIR / "tech-salaries-stated-india.csv"

SKILL_COLUMNS = {
    "rank", "skill", "active_jobs", "share_of_tech_jobs_pct",
    "page_url", "as_of", "window_days", "attribution",
}
SALARY_COLUMNS = {
    "group_type", "group", "stated_salaries",
    "lower_quartile_lpa", "median_lpa", "upper_quartile_lpa",
    "as_of", "window_days", "attribution",
}

SKILLS_QUERY = """
INSERT INTO skill_demand (
    rank, skill, active_jobs, share_of_tech_jobs_pct,
    page_url, as_of, window_days, attribution
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (skill, as_of)
DO UPDATE SET
    rank = EXCLUDED.rank,
    active_jobs = EXCLUDED.active_jobs,
    share_of_tech_jobs_pct = EXCLUDED.share_of_tech_jobs_pct,
    page_url = EXCLUDED.page_url,
    window_days = EXCLUDED.window_days,
    attribution = EXCLUDED.attribution;
"""

SALARIES_QUERY = """
INSERT INTO salary_benchmarks (
    group_type, group_name, stated_salaries,
    lower_quartile_lpa, median_lpa, upper_quartile_lpa,
    as_of, window_days, attribution
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (group_type, group_name, as_of)
DO UPDATE SET
    stated_salaries = EXCLUDED.stated_salaries,
    lower_quartile_lpa = EXCLUDED.lower_quartile_lpa,
    median_lpa = EXCLUDED.median_lpa,
    upper_quartile_lpa = EXCLUDED.upper_quartile_lpa,
    window_days = EXCLUDED.window_days,
    attribution = EXCLUDED.attribution;
"""


def validate_columns(df: pd.DataFrame, required: set, filename: str) -> None:
    missing = required - set(df.columns)
    if missing:
        raise ValueError(
            f"{filename} is missing required columns: {sorted(missing)}"
        )
    if df.empty:
        raise ValueError(f"{filename} contains no records.")
    if df[list(required)].isnull().any().any():
        raise ValueError(f"{filename} contains missing required values.")


def _numeric_columns(df: pd.DataFrame, columns: list, filename: str) -> None:
    for column in columns:
        df[column] = pd.to_numeric(df[column], errors="raise")
        if not df[column].map(
            lambda value: pd.notna(value) and float("-inf") < float(value) < float("inf")
        ).all():
            raise ValueError(f"{filename}: {column} must contain finite numbers.")


def _require_integers(df: pd.DataFrame, columns: list, filename: str) -> None:
    for column in columns:
        values = df[column]
        if ((values % 1) != 0).any():
            raise ValueError(f"{filename}: {column} must contain whole numbers.")


def load_source_data():
    if not SKILLS_FILE.exists():
        raise FileNotFoundError(f"Skills source file not found: {SKILLS_FILE}")
    if not SALARIES_FILE.exists():
        raise FileNotFoundError(f"Salary source file not found: {SALARIES_FILE}")

    skills = pd.read_csv(SKILLS_FILE)
    salaries = pd.read_csv(SALARIES_FILE)

    validate_columns(skills, SKILL_COLUMNS, SKILLS_FILE.name)
    validate_columns(salaries, SALARY_COLUMNS, SALARIES_FILE.name)

    for column in ("skill", "page_url", "attribution"):
        if skills[column].astype(str).str.strip().eq("").any():
            raise ValueError(f"Skills dataset contains empty {column} values.")

    for column in ("group_type", "group", "attribution"):
        if salaries[column].astype(str).str.strip().eq("").any():
            raise ValueError(f"Salary dataset contains empty {column} values.")

    _numeric_columns(
        skills,
        ["rank", "active_jobs", "share_of_tech_jobs_pct", "window_days"],
        SKILLS_FILE.name,
    )
    _numeric_columns(
        salaries,
        [
            "stated_salaries", "lower_quartile_lpa", "median_lpa",
            "upper_quartile_lpa", "window_days",
        ],
        SALARIES_FILE.name,
    )

    _require_integers(
        skills, ["rank", "active_jobs", "window_days"], SKILLS_FILE.name
    )
    _require_integers(
        salaries, ["stated_salaries", "window_days"], SALARIES_FILE.name
    )

    if (skills["rank"] <= 0).any():
        raise ValueError("Skill ranks must be greater than zero.")
    if (skills["active_jobs"] < 0).any():
        raise ValueError("Active job counts cannot be negative.")
    if not skills["share_of_tech_jobs_pct"].between(0, 100).all():
        raise ValueError("Skill demand percentages must be between 0 and 100.")
    if (skills["window_days"] <= 0).any():
        raise ValueError("Skills window_days must be greater than zero.")

    if (salaries["stated_salaries"] <= 0).any():
        raise ValueError("Salary sample counts must be greater than zero.")
    if (salaries["window_days"] <= 0).any():
        raise ValueError("Salary window_days must be greater than zero.")

    quartiles = [
        "lower_quartile_lpa", "median_lpa", "upper_quartile_lpa"
    ]
    if (salaries[quartiles] < 0).any().any():
        raise ValueError("Salary quartiles cannot be negative.")
    if (salaries["lower_quartile_lpa"] > salaries["median_lpa"]).any():
        raise ValueError("A salary lower quartile exceeds its median.")
    if (salaries["median_lpa"] > salaries["upper_quartile_lpa"]).any():
        raise ValueError("A salary median exceeds its upper quartile.")

    skills["as_of"] = pd.to_datetime(
        skills["as_of"], errors="raise"
    ).dt.date
    salaries["as_of"] = pd.to_datetime(
        salaries["as_of"], errors="raise"
    ).dt.date

    if skills.duplicated(subset=["skill", "as_of"]).any():
        raise ValueError("Skills dataset contains duplicate skill/date records.")
    if salaries.duplicated(subset=["group_type", "group", "as_of"]).any():
        raise ValueError("Salary dataset contains duplicate group/date records.")

    return skills, salaries


def build_records(skills: pd.DataFrame, salaries: pd.DataFrame):
    _require_integers(
        skills, ["rank", "active_jobs", "window_days"], "Skills dataset"
    )
    _require_integers(
        salaries, ["stated_salaries", "window_days"], "Salary dataset"
    )

    skill_records = [
        (
            int(row.rank), str(row.skill).strip(), int(row.active_jobs),
            float(row.share_of_tech_jobs_pct), str(row.page_url).strip(),
            row.as_of, int(row.window_days), str(row.attribution).strip(),
        )
        for row in skills.itertuples(index=False)
    ]

    salary_records = [
        (
            str(row.group_type).strip(), str(row.group).strip(),
            int(row.stated_salaries), float(row.lower_quartile_lpa),
            float(row.median_lpa), float(row.upper_quartile_lpa),
            row.as_of, int(row.window_days), str(row.attribution).strip(),
        )
        for row in salaries.itertuples(index=False)
    ]

    return skill_records, salary_records


def main() -> None:
    load_dotenv(BASE_DIR / ".env")

    required_settings = [
        "DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"
    ]
    missing = [key for key in required_settings if not os.getenv(key)]
    if missing:
        raise RuntimeError(
            f"Missing database settings in .env: {', '.join(missing)}"
        )

    skills, salaries = load_source_data()
    skill_records, salary_records = build_records(skills, salaries)

    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    ) as connection:
        with connection.cursor() as cursor:
            cursor.executemany(SKILLS_QUERY, skill_records)
            cursor.executemany(SALARIES_QUERY, salary_records)

    print("Aggregate data load completed successfully.")
    print(f"Skill records processed: {len(skill_records)}")
    print(f"Salary records processed: {len(salary_records)}")
    print("Conflict handling: UPSERT using the existing unique keys.")


if __name__ == "__main__":
    main()
