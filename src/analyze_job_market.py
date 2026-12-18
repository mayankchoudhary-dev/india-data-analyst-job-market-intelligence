
import os
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

FIGURES_DIR = BASE_DIR / "reports" / "figures"
OUTPUT_DIR = BASE_DIR / "reports" / "outputs"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

def build_database_url():
    return URL.create(
        drivername="postgresql+psycopg",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=int(DB_PORT),
        database=DB_NAME,
    )


engine = create_engine(build_database_url())

sns.set_theme(style="whitegrid")

def validate_data(skills, salaries):
    required_skill_columns = {
        "skill", "active_jobs", "share_of_tech_jobs_pct"
    }
    required_salary_columns = {
        "group_type", "group_name", "stated_salaries",
        "lower_quartile_lpa", "median_lpa", "upper_quartile_lpa"
    }

    if not required_skill_columns.issubset(skills.columns):
        raise ValueError("Missing required skill columns")
    if not required_salary_columns.issubset(salaries.columns):
        raise ValueError("Missing required salary columns")

    if skills[list(required_skill_columns)].isnull().any().any():
        raise ValueError("Missing values in skill data")
    if salaries[list(required_salary_columns)].isnull().any().any():
        raise ValueError("Missing values in salary data")

    skill_key = ["skill", "as_of"] if "as_of" in skills.columns else ["skill"]
    salary_key = (
        ["group_type", "group_name", "as_of"]
        if "as_of" in salaries.columns
        else ["group_type", "group_name"]
    )

    if skills.duplicated(subset=skill_key).any():
        raise ValueError("Duplicate skill records")
    if salaries.duplicated(subset=salary_key).any():
        raise ValueError("Duplicate salary benchmark records")

    skill_numeric = ["active_jobs", "share_of_tech_jobs_pct"]
    salary_numeric = [
        "stated_salaries", "lower_quartile_lpa",
        "median_lpa", "upper_quartile_lpa"
    ]

    for column in skill_numeric:
        values = pd.to_numeric(skills[column], errors="raise")
        if not values.map(lambda x: pd.notna(x) and float("-inf") < float(x) < float("inf")).all():
            raise ValueError(f"Invalid numeric values in skill column: {column}")

    for column in salary_numeric:
        values = pd.to_numeric(salaries[column], errors="raise")
        if not values.map(lambda x: pd.notna(x) and float("-inf") < float(x) < float("inf")).all():
            raise ValueError(f"Invalid numeric values in salary column: {column}")

    if (skills["active_jobs"] < 0).any():
        raise ValueError("Negative active job count")
    if not skills["share_of_tech_jobs_pct"].between(0, 100).all():
        raise ValueError("Invalid skill demand percentage")
    if (salaries["stated_salaries"] <= 0).any():
        raise ValueError("Salary sample counts must be greater than zero")

    quartile_columns = [
        "lower_quartile_lpa", "median_lpa", "upper_quartile_lpa"
    ]
    if (salaries[quartile_columns] < 0).any().any():
        raise ValueError("Salary quartiles cannot be negative")
    if (salaries["lower_quartile_lpa"] > salaries["median_lpa"]).any():
        raise ValueError("Lower quartile exceeds median")
    if (salaries["median_lpa"] > salaries["upper_quartile_lpa"]).any():
        raise ValueError("Median exceeds upper quartile")

    for frame, label in ((skills, "skill"), (salaries, "salary")):
        if "window_days" in frame.columns:
            if frame["window_days"].isnull().any() or (frame["window_days"] <= 0).any():
                raise ValueError(f"Invalid {label} window_days")

    return True


def calculate_salary_spread(lower, upper):
    return round(upper - lower, 2)


def calculate_salary_change(current, previous):
    if previous == 0:
        raise ValueError("Previous salary cannot be zero")

    difference = current - previous
    percentage = (difference / previous) * 100

    return round(difference, 2), round(percentage, 2)


def rank_skills(skills):
    result = skills.copy()

    result["demand_rank"] = (
        result["active_jobs"]
        .rank(method="dense", ascending=False)
        .astype(int)
    )

    return result.sort_values("demand_rank")



def load_data():
    # Use the newest date present in BOTH tables. This prevents mixing snapshots.
    snapshot_query = """
        SELECT MAX(s.as_of) AS snapshot_date
        FROM skill_demand AS s
        INNER JOIN salary_benchmarks AS b
            ON b.as_of = s.as_of
    """

    skills_query = """
        SELECT
            skill,
            active_jobs,
            share_of_tech_jobs_pct,
            as_of,
            window_days
        FROM skill_demand
        WHERE as_of = :snapshot_date
        ORDER BY active_jobs DESC
    """

    salaries_query = """
        SELECT
            group_type,
            group_name,
            stated_salaries,
            lower_quartile_lpa,
            median_lpa,
            upper_quartile_lpa,
            as_of,
            window_days
        FROM salary_benchmarks
        WHERE as_of = :snapshot_date
        ORDER BY group_type, group_name
    """

    with engine.connect() as connection:
        snapshot_date = pd.read_sql_query(
            snapshot_query, connection
        ).iloc[0]["snapshot_date"]

        if pd.isna(snapshot_date):
            raise ValueError(
                "No common snapshot date exists in skill_demand and salary_benchmarks."
            )

        params = {"snapshot_date": snapshot_date}
        skills = pd.read_sql_query(
            text(skills_query), connection, params=params
        )
        salaries = pd.read_sql_query(
            text(salaries_query), connection, params=params
        )

    return skills, salaries


def export_analysis(skills, salaries):
    top_skills = skills.head(10).copy()

    experience = salaries[
        salaries["group_type"] == "experience"
    ].copy()

    roles = salaries[
        salaries["group_type"] == "role_family"
    ].copy()

    skill_salary = salaries[
        salaries["group_type"] == "skill"
    ].copy()

    skills.to_csv(
        OUTPUT_DIR / "skill_demand.csv",
        index=False,
    )

    top_skills.to_csv(
        OUTPUT_DIR / "top_skills.csv",
        index=False,
    )

    experience.to_csv(
        OUTPUT_DIR / "salary_by_experience.csv",
        index=False,
    )

    roles.to_csv(
        OUTPUT_DIR / "salary_by_role.csv",
        index=False,
    )

    skill_salary.to_csv(
        OUTPUT_DIR / "salary_by_skill.csv",
        index=False,
    )

    print("CSV exports completed.")


def plot_top_skills(skills):
    data = skills.head(10).sort_values("active_jobs")

    plt.figure(figsize=(11, 7))

    sns.barplot(
        data=data,
        x="active_jobs",
        y="skill",
    )

    plt.title("Top 10 In-Demand Technology Skills in India")
    plt.xlabel("Active Job Postings")
    plt.ylabel("Skill")

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "top_10_skills.png", dpi=300)
    plt.close()


def plot_salary_by_experience(salaries):
    data = salaries[
        salaries["group_type"] == "experience"
    ].copy()

    order = ["0–1 years", "2–4 years", "5–8 years", "9+ years"]

    data["group_name"] = pd.Categorical(
        data["group_name"],
        categories=order,
        ordered=True,
    )

    data = data.sort_values("group_name")

    plt.figure(figsize=(10, 6))

    for column, label in [
        ("lower_quartile_lpa", "Lower Quartile"),
        ("median_lpa", "Median"),
        ("upper_quartile_lpa", "Upper Quartile"),
    ]:
        plt.plot(
            data["group_name"],
            data[column],
            marker="o",
            label=label,
        )

    plt.title("Salary Benchmarks by Experience")
    plt.xlabel("Experience")
    plt.ylabel("Salary (LPA)")
    plt.legend()

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "salary_by_experience.png", dpi=300)
    plt.close()


def plot_salary_by_role(salaries):
    data = salaries[
        salaries["group_type"] == "role_family"
    ].sort_values("median_lpa")

    plt.figure(figsize=(11, 7))

    sns.barplot(
        data=data,
        x="median_lpa",
        y="group_name",
    )

    plt.title("Median Salary by Technology Role Family")
    plt.xlabel("Median Salary (LPA)")
    plt.ylabel("Role Family")

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "salary_by_role.png", dpi=300)
    plt.close()


def plot_salary_by_skill(salaries):
    data = salaries[
        salaries["group_type"] == "skill"
    ].nlargest(10, "median_lpa").sort_values("median_lpa")

    plt.figure(figsize=(11, 7))

    sns.barplot(
        data=data,
        x="median_lpa",
        y="group_name",
    )

    plt.title("Top 10 Skills by Median Salary Benchmark")
    plt.xlabel("Median Salary (LPA)")
    plt.ylabel("Skill")

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "salary_by_skill.png", dpi=300)
    plt.close()


def plot_salary_quartiles(salaries):
    data = salaries[
        salaries["group_type"] == "role_family"
    ].copy()

    data = data.sort_values("median_lpa")

    plt.figure(figsize=(12, 7))

    for _, row in data.iterrows():
        plt.plot(
            [row["lower_quartile_lpa"], row["upper_quartile_lpa"]],
            [row["group_name"], row["group_name"]],
            linewidth=3,
        )

        plt.scatter(
            row["median_lpa"],
            row["group_name"],
            marker="o",
        )

    plt.title("Salary Quartile Ranges by Role Family")
    plt.xlabel("Salary (LPA)")
    plt.ylabel("Role Family")

    plt.tight_layout()
    plt.savefig(
        FIGURES_DIR / "salary_quartile_comparison.png",
        dpi=300,
    )
    plt.close()


def print_business_metrics(skills, salaries):
    experience = salaries[
        salaries["group_type"] == "experience"
    ]

    roles = salaries[
        salaries["group_type"] == "role_family"
    ]

    print("\n========== BUSINESS METRICS ==========")

    print("\nTop 5 demanded skills:")
    print(skills.head(5).to_string(index=False))

    if not experience.empty:
        lowest = experience.loc[experience["median_lpa"].idxmin()]
        highest = experience.loc[experience["median_lpa"].idxmax()]

        print("\nExperience salary comparison:")
        print("Lowest median:", lowest["median_lpa"], "LPA")
        print("Highest median:", highest["median_lpa"], "LPA")

    if not roles.empty:
        highest_role = roles.loc[roles["median_lpa"].idxmax()]

        print("\nHighest median salary role family:")
        print(highest_role["group_name"])
        print(highest_role["median_lpa"], "LPA")


def main():
    skills, salaries = load_data()

    validate_data(skills, salaries)
    print("Data quality validation passed.")

    print("Skills records:", len(skills))
    print("Salary records:", len(salaries))

    export_analysis(skills, salaries)

    plot_top_skills(skills)
    plot_salary_by_experience(salaries)
    plot_salary_by_role(salaries)
    plot_salary_by_skill(salaries)
    plot_salary_quartiles(salaries)

    print_business_metrics(skills, salaries)

    print("\nAll visualizations generated.")
    print("Figures:", FIGURES_DIR)
    print("CSV outputs:", OUTPUT_DIR)

    engine.dispose()


if __name__ == "__main__":
    main()
