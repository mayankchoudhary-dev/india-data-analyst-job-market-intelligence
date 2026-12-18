"""Generate a source-data quality report from the supplied Jobspiq CSV files."""

from pathlib import Path
import sys
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.load_jobspiq_data import load_source_data
REPORT_PATH = BASE_DIR / "reports" / "data_quality_report.md"
DATA_DIR = BASE_DIR / "data" / "raw" / "jobspiq"


def main():
    skills, salaries = load_source_data()

    skill_raw = pd.read_csv(DATA_DIR / "skills-demand-india.csv")
    salary_raw = pd.read_csv(DATA_DIR / "tech-salaries-stated-india.csv")

    skill_duplicates = int(skill_raw.duplicated().sum())
    salary_duplicates = int(salary_raw.duplicated().sum())

    skill_snapshot = pd.to_datetime(skills["as_of"]).dt.date.unique()
    salary_snapshot = pd.to_datetime(salaries["as_of"]).dt.date.unique()

    skill_windows = sorted(skills["window_days"].unique().tolist())
    salary_windows = sorted(salaries["window_days"].unique().tolist())

    skill_attribution = sorted(skills["attribution"].unique().tolist())
    salary_attribution = sorted(salaries["attribution"].unique().tolist())

    snapshot_consistent = (
        len(skill_snapshot) == 1
        and len(salary_snapshot) == 1
        and skill_snapshot[0] == salary_snapshot[0]
    )

    lines = [
        "# Data Quality Report",
        "",
        "## Scope",
        "",
        "This report evaluates the supplied Jobspiq aggregate CSV datasets.",
        "It does not describe individual job-posting records.",
        "",
        "## Source File Metrics",
        "",
        "| Metric | Skills dataset | Salary dataset |",
        "|---|---:|---:|",
        f"| Source rows | {len(skill_raw)} | {len(salary_raw)} |",
        f"| Required columns | {len(skill_raw.columns)} | {len(salary_raw.columns)} |",
        f"| Missing cells | {int(skill_raw.isna().sum().sum())} | {int(salary_raw.isna().sum().sum())} |",
        f"| Exact duplicate rows | {skill_duplicates} | {salary_duplicates} |",
        "",
        "## Validation",
        "",
        "- Both source files passed the loader's required-column and value validation.",
        "- Numeric values, integer fields, date values, and salary quartile ordering were validated.",
        "- Business-key duplicates were checked by the loader.",
        "- Validation is fail-fast; invalid source records stop processing.",
        "- The loader does not create a rejected-records file or maintain a rejected-row counter.",
        "",
        "## Snapshot and Observation Windows",
        "",
        f"- Skills snapshot: {', '.join(map(str, skill_snapshot))}.",
        f"- Salary snapshot: {', '.join(map(str, salary_snapshot))}.",
        f"- Common snapshot date consistent: {'Yes' if snapshot_consistent else 'No'}.",
        f"- Skills observation window (days): {", ".join(map(str, skill_windows))}.",
        f"- Salary observation window (days): {", ".join(map(str, salary_windows))}.",
        "",
        "## Attribution",
        "",
        f"- Skills dataset: {", ".join(skill_attribution)}.",
        f"- Salary dataset: {", ".join(salary_attribution)}.",
        "",
        "## Metrics Not Available",
        "",
        "- Rejected job-posting rows: not applicable; these are aggregate datasets.",
        "- Missing company, location, or posting date: not applicable; these fields are not provided.",
        "- Rejected-row count: not tracked by the fail-fast loader.",
        "",
        "## Conclusion",
        "",
        "The supplied source files passed the current loader validation. "
        "This is a source-file quality assessment, not an independent audit "
        "of the original data collection process.",
        "",
    ]

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Data quality report generated: {REPORT_PATH}")


if __name__ == "__main__":
    main()
