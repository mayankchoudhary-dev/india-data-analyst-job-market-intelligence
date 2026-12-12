"""Load cleaned CSV outputs into PostgreSQL."""
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

def main():
    load_dotenv()
    required = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]
    missing = [k for k in required if not os.getenv(k)]
    if missing:
        raise RuntimeError(f"Missing environment settings: {', '.join(missing)}")

    url = (
        f"postgresql+psycopg://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
    )
    engine = create_engine(url)
    jobs = pd.read_csv("data/processed/cleaned_jobs.csv")
    skills = pd.read_csv("data/processed/job_skills.csv")

    # The SQL schema must be applied first. Load dimension tables and then facts.
    with engine.begin() as conn:
        companies = jobs[["company_name"]].dropna().drop_duplicates()
        locations = jobs[["city", "state", "country"]].dropna(how="all").drop_duplicates()
        companies.to_sql("companies_stage", conn, if_exists="replace", index=False)
        locations.to_sql("locations_stage", conn, if_exists="replace", index=False)

        conn.execute(text("""
            INSERT INTO companies (company_name)
            SELECT DISTINCT company_name FROM companies_stage
            WHERE company_name IS NOT NULL
            ON CONFLICT (company_name) DO NOTHING
        """))
        conn.execute(text("""
            INSERT INTO locations (city, state, country)
            SELECT DISTINCT city, state, country FROM locations_stage
            ON CONFLICT (city, state, country) DO NOTHING
        """))

        conn.execute(text("""
            INSERT INTO skills (skill_name)
            SELECT DISTINCT lower(trim(skill_name)) FROM skills_stage
            WHERE skill_name IS NOT NULL
            ON CONFLICT (skill_name) DO NOTHING
        """)) if False else None

        conn.execute(text("DROP TABLE IF EXISTS skills_stage"))
        skills.to_sql("skills_stage", conn, if_exists="replace", index=False)
        conn.execute(text("""
            INSERT INTO skills (skill_name)
            SELECT DISTINCT lower(trim(skill_name)) FROM skills_stage
            WHERE skill_name IS NOT NULL
            ON CONFLICT (skill_name) DO NOTHING
        """))

        jobs.to_sql("jobs_stage", conn, if_exists="replace", index=False)
        conn.execute(text("""
            INSERT INTO jobs (
                job_id, source_job_id, company_id, location_id, job_title,
                salary_min, salary_max, salary_currency, salary_period,
                experience_min, experience_max, employment_type, work_mode,
                education, job_description, posting_date, application_url,
                source, collected_at
            )
            SELECT
                j.job_id, j.source_job_id, c.company_id, l.location_id, j.job_title,
                j.salary_min, j.salary_max, j.salary_currency, j.salary_period,
                j.experience_min, j.experience_max, j.employment_type, j.work_mode,
                j.education, j.job_description, j.posting_date, j.application_url,
                j.source, j.collected_at
            FROM jobs_stage j
            LEFT JOIN companies c ON c.company_name = j.company_name
            LEFT JOIN locations l ON l.city IS NOT DISTINCT FROM j.city
                AND l.state IS NOT DISTINCT FROM j.state
                AND l.country IS NOT DISTINCT FROM j.country
            ON CONFLICT (job_id) DO NOTHING
        """))
        conn.execute(text("""
            INSERT INTO job_skills (job_id, skill_id)
            SELECT DISTINCT js.job_id, s.skill_id
            FROM skills_stage js
            JOIN skills s ON s.skill_name = lower(trim(js.skill_name))
            ON CONFLICT DO NOTHING
        """))
        conn.execute(text("DROP TABLE IF EXISTS companies_stage"))
        conn.execute(text("DROP TABLE IF EXISTS locations_stage"))
        conn.execute(text("DROP TABLE IF EXISTS jobs_stage"))
        conn.execute(text("DROP TABLE IF EXISTS skills_stage"))
    print("PostgreSQL load completed.")

if __name__ == "__main__":
    main()
