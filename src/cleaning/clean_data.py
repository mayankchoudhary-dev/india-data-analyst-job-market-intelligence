"""Normalize a source-exported job CSV into analysis-ready tables."""
from __future__ import annotations
import argparse
import re
from pathlib import Path
import pandas as pd

REQUIRED = ["job_title"]
OPTIONAL = [
    "source_job_id", "company_name", "location", "city", "state", "country",
    "salary_min", "salary_max", "salary_currency", "salary_period",
    "experience_min", "experience_max", "employment_type", "work_mode",
    "required_skills", "education", "job_description", "posting_date",
    "application_url", "source", "collected_at"
]

def normalize_text(value):
    if pd.isna(value):
        return None
    value = re.sub(r"\s+", " ", str(value)).strip()
    return value or None

def normalize_work_mode(value):
    if not value:
        return None
    v = value.lower()
    if "remote" in v or "work from home" in v:
        return "Remote"
    if "hybrid" in v:
        return "Hybrid"
    if "on-site" in v or "onsite" in v or "office" in v:
        return "On-site"
    return "Unspecified"

def normalize_salary_period(row):
    period = row.get("salary_period")
    currency = row.get("salary_currency")
    lo, hi = row.get("salary_min"), row.get("salary_max")
    if pd.isna(period) or pd.isna(currency):
        return lo, hi, period
    p = str(period).strip().lower()
    c = str(currency).strip().upper()
    if c == "INR" and p in {"month", "monthly", "per month"}:
        lo = lo * 12 if pd.notna(lo) else lo
        hi = hi * 12 if pd.notna(hi) else hi
        return lo, hi, "year"
    aliases = {"annual": "year", "yearly": "year", "per year": "year",
               "monthly": "month", "per month": "month"}
    return lo, hi, aliases.get(p, p)

def run(input_path, output_path, skills_path, rejected_path):
    df = pd.read_csv(input_path)
    for col in OPTIONAL:
        if col not in df.columns:
            df[col] = pd.NA
    for col in REQUIRED:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    text_cols = ["job_title", "company_name", "location", "city", "state",
                 "country", "salary_currency", "salary_period", "employment_type",
                 "required_skills", "education", "job_description", "application_url", "source"]
    for col in text_cols:
        df[col] = df[col].map(normalize_text)

    df["job_title"] = df["job_title"].str.strip()
    df["work_mode"] = df["work_mode"].map(normalize_text).map(normalize_work_mode)
    df["posting_date"] = pd.to_datetime(df["posting_date"], errors="coerce").dt.date
    df["collected_at"] = pd.to_datetime(df["collected_at"], errors="coerce")

    for col in ["salary_min", "salary_max", "experience_min", "experience_max"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    invalid_salary = (df["salary_min"].notna() & (df["salary_min"] < 0)) | \
                     (df["salary_max"].notna() & (df["salary_max"] < 0)) | \
                     (df["salary_min"].notna() & df["salary_max"].notna() &
                      (df["salary_min"] > df["salary_max"]))
    missing_title = df["job_title"].isna() | (df["job_title"] == "")
    rejected_mask = invalid_salary | missing_title
    rejected = df.loc[rejected_mask].copy()
    rejected["rejection_reason"] = [
        "missing_job_title" if missing_title.loc[i] else "invalid_salary"
        for i in rejected.index
    ]

    clean = df.loc[~rejected_mask].copy()
    clean[["salary_min", "salary_max", "salary_period"]] = clean.apply(
        lambda r: pd.Series(normalize_salary_period(r)), axis=1
    )

    # Prefer source ID for deduplication; otherwise use a conservative composite key.
    clean["_dedupe_key"] = clean["source_job_id"].astype("string")
    fallback = clean["source_job_id"].isna() | (clean["source_job_id"].astype("string").str.strip() == "")
    composite = (
        clean["job_title"].fillna("").str.lower() + "|" +
        clean["company_name"].fillna("").str.lower() + "|" +
        clean["location"].fillna("").str.lower() + "|" +
        clean["posting_date"].astype("string").fillna("")
    )
    clean.loc[fallback, "_dedupe_key"] = composite.loc[fallback]
    clean = clean.drop_duplicates(subset=["source", "_dedupe_key"], keep="first")
    clean = clean.drop(columns=["_dedupe_key"])

    # Stable internal ID for relational loading; source ID remains preserved.
    clean.insert(0, "job_id", range(1, len(clean) + 1))

    skill_rows = []
    for job_id, raw in zip(clean["job_id"], clean["required_skills"]):
        if pd.isna(raw):
            continue
        skills = {s.strip().lower() for s in re.split(r"[,;|]", str(raw)) if s.strip()}
        for skill in sorted(skills):
            skill_rows.append({"job_id": job_id, "skill_name": skill})
    skills = pd.DataFrame(skill_rows, columns=["job_id", "skill_name"])

    for path in [output_path, skills_path, rejected_path]:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(output_path, index=False)
    skills.to_csv(skills_path, index=False)
    rejected.to_csv(rejected_path, index=False)
    print(f"Input rows: {len(df)}")
    print(f"Accepted rows: {len(clean)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Extracted job-skill pairs: {len(skills)}")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", default="data/raw/job_postings.csv")
    p.add_argument("--output", default="data/processed/cleaned_jobs.csv")
    p.add_argument("--skills-output", default="data/processed/job_skills.csv")
    p.add_argument("--rejected-output", default="data/processed/rejected_jobs.csv")
    a = p.parse_args()
    run(a.input, a.output, a.skills_output, a.rejected_output)

if __name__ == "__main__":
    main()
