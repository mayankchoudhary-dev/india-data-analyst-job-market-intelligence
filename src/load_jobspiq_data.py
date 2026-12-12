
import os
from pathlib import Path

import pandas as pd
import psycopg
from dotenv import load_dotenv

load_dotenv(Path.cwd() / ".env")

DATA_DIR = Path("data/raw/jobspiq")

skills_df = pd.read_csv(
    DATA_DIR / "skills-demand-india.csv"
)

salary_df = pd.read_csv(
    DATA_DIR / "tech-salaries-stated-india.csv"
)

skills_query = """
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

salary_query = """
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

skills_records = [
    (
        int(r["rank"]),
        str(r["skill"]),
        int(r["active_jobs"]),
        float(r["share_of_tech_jobs_pct"]),
        str(r["page_url"]),
        pd.to_datetime(r["as_of"]).date(),
        int(r["window_days"]),
        str(r["attribution"])
    )
    for r in skills_df.to_dict("records")
]

salary_records = [
    (
        str(r["group_type"]),
        str(r["group"]),
        int(r["stated_salaries"]),
        float(r["lower_quartile_lpa"]),
        float(r["median_lpa"]),
        float(r["upper_quartile_lpa"]),
        pd.to_datetime(r["as_of"]).date(),
        int(r["window_days"]),
        str(r["attribution"])
    )
    for r in salary_df.to_dict("records")
]

try:
    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    ) as conn:

        with conn.cursor() as cur:
            cur.executemany(skills_query, skills_records)
            cur.executemany(salary_query, salary_records)

        print("DATA LOADED SUCCESSFULLY")
        print("Skill records:", len(skills_records))
        print("Salary records:", len(salary_records))

except Exception as exc:
    print("DATA LOAD FAILED:", exc)
    raise
