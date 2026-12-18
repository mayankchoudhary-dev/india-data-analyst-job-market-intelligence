"""Generate a business insights report from the latest analysis CSV outputs."""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "reports" / "outputs"
REPORT_PATH = BASE_DIR / "reports" / "business_insights_report.md"


def main():
    skills = pd.read_csv(OUTPUT_DIR / "skill_demand.csv")
    experience = pd.read_csv(OUTPUT_DIR / "salary_by_experience.csv")
    roles = pd.read_csv(OUTPUT_DIR / "salary_by_role.csv")
    skill_salary = pd.read_csv(OUTPUT_DIR / "salary_by_skill.csv")

    datasets = [skills, experience, roles, skill_salary]
    snapshots = {
        str(value)
        for df in datasets
        for value in df["as_of"].dropna().unique()
    }

    if len(snapshots) != 1:
        raise ValueError(f"Analysis outputs contain inconsistent snapshots: {snapshots}")

    snapshot = next(iter(snapshots))

    skill_windows = sorted(skills["window_days"].dropna().unique().tolist())
    salary_windows = sorted(
        set(experience["window_days"].dropna().tolist())
        | set(roles["window_days"].dropna().tolist())
        | set(skill_salary["window_days"].dropna().tolist())
    )

    if not all([not skills.empty, not experience.empty, not roles.empty, not skill_salary.empty]):
        raise ValueError("One or more analysis output datasets are empty.")

    skills = skills.sort_values("active_jobs", ascending=False)
    experience = experience.sort_values("median_lpa")
    roles = roles.sort_values("median_lpa", ascending=False)
    skill_salary = skill_salary.sort_values("median_lpa", ascending=False)

    top_skill = skills.iloc[0]
    highest_role = roles.iloc[0]
    highest_salary_skill = skill_salary.iloc[0]

    lines = [
        "# India Technology Job Market Intelligence",
        "",
        "## Executive Summary",
        "",
        "This report analyzes technology skill demand and employer-stated salary benchmarks in India using Jobspiq public aggregate datasets.",
        "",
        f"**Dataset snapshot:** {snapshot}",
        f"**Skills observation window:** {", ".join(map(str, skill_windows))} days",
        f"**Salary observation window:** {", ".join(map(str, salary_windows))} days",
        "**Salary unit:** INR LPA",
        "",
        "## 1. Skills Demand",
        "",
        f"- Most demanded skill: **{top_skill['skill']}**.",
        f"- Active job mentions: **{int(top_skill['active_jobs']):,}**.",
        f"- Share of technology job postings: **{top_skill['share_of_tech_jobs_pct']}%**.",
        "",
        "### Top 5 Skills",
        "",
        "| Skill | Active job mentions | Share (%) |",
        "|---|---:|---:|",
    ]

    for _, row in skills.head(5).iterrows():
        lines.append(
            f"| {row['skill']} | {int(row['active_jobs']):,} "
            f"| {row['share_of_tech_jobs_pct']} |"
        )

    lines += [
        "",
        "## 2. Salary by Experience",
        "",
        "| Experience | Samples | Q1 (LPA) | Median (LPA) | Q3 (LPA) |",
        "|---|---:|---:|---:|---:|",
    ]

    for _, row in experience.iterrows():
        lines.append(
            f"| {row['group_name']} | {int(row['stated_salaries'])} "
            f"| {row['lower_quartile_lpa']} | {row['median_lpa']} "
            f"| {row['upper_quartile_lpa']} |"
        )

    lines += [
        "",
        "## 3. Salary by Role Family",
        "",
        "| Role family | Samples | Median salary (LPA) |",
        "|---|---:|---:|",
    ]

    for _, row in roles.iterrows():
        lines.append(
            f"| {row['group_name']} | {int(row['stated_salaries'])} "
            f"| {row['median_lpa']} |"
        )

    lines += [
        "",
        f"- Highest median role family: **{highest_role['group_name']}**.",
        f"- Median benchmark: **{highest_role['median_lpa']} LPA**.",
        "",
        "## 4. Salary by Skill",
        "",
        "| Skill | Samples | Median salary (LPA) |",
        "|---|---:|---:|",
    ]

    for _, row in skill_salary.iterrows():
        lines.append(
            f"| {row['group_name']} | {int(row['stated_salaries'])} "
            f"| {row['median_lpa']} |"
        )

    lines += [
        "",
        f"- Highest median skill benchmark: **{highest_salary_skill['group_name']}**.",
        f"- Median benchmark: **{highest_salary_skill['median_lpa']} LPA**.",
        "",
        "## 5. Interpretation",
        "",
        "- Python and SQL have high observed skill-demand counts.",
        "- Median salary benchmarks differ across experience groups and role families.",
        "- Sample counts should be considered when comparing salary groups.",
        "- These descriptive comparisons do not establish causation or individual career outcomes.",
        "",
        "## 6. Limitations",
        "",
        "- The datasets contain aggregate statistics, not individual job postings.",
        "- Company-level and city-level analysis is unavailable.",
        "- Skill counts may overlap across postings.",
        "- Active job counts do not represent completed hires.",
        "- Salary values are employer-stated benchmarks, not guaranteed compensation.",
        "- Salary sample sizes vary between groups.",
        "- Skills and salary datasets use different observation windows.",
        "- This is a historical snapshot, not a live market feed.",
        "",
        "## 7. Source and Attribution",
        "",
        "Source: Jobspiq Public Dataset",
        "",
        "https://github.com/jobspiq/jobspiq-public",
        "",
        "License: Creative Commons Attribution 4.0 International (CC BY 4.0).",
        "",
        f"Dataset snapshot: {snapshot}.",
    ]

    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Business insights report generated: {REPORT_PATH}")


if __name__ == "__main__":
    main()
