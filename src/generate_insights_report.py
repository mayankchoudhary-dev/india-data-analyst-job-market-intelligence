
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "reports" / "outputs"
REPORT_DIR = BASE_DIR / "reports"

skills = pd.read_csv(OUTPUT_DIR / "top_skills.csv")
experience = pd.read_csv(OUTPUT_DIR / "salary_by_experience.csv")
roles = pd.read_csv(OUTPUT_DIR / "salary_by_role.csv")
skill_salary = pd.read_csv(OUTPUT_DIR / "salary_by_skill.csv")

# Sort datasets
skills = skills.sort_values("active_jobs", ascending=False)
experience = experience.sort_values("median_lpa")
roles = roles.sort_values("median_lpa", ascending=False)
skill_salary = skill_salary.sort_values("median_lpa", ascending=False)

top_skill = skills.iloc[0]
highest_role = roles.iloc[0]
lowest_experience = experience.iloc[0]
highest_experience = experience.iloc[-1]
highest_skill_salary = skill_salary.iloc[0]

lines = [
    "# India Technology Job Market Intelligence",
    "",
    "## Executive Summary",
    "",
    "This report analyzes technology skill demand and employer-stated "
    "salary benchmarks in India using Jobspiq public aggregate datasets.",
    "",
    "**Data snapshot:** 18 October 2026",
    "",
    "## 1. Skills Demand",
    "",
    f"- Most demanded skill: **{top_skill['skill']}**.",
    f"- Active job count for this skill: **{int(top_skill['active_jobs']):,}**.",
    f"- Share of technology job postings: **{top_skill['share_of_tech_jobs_pct']}%**.",
    "",
    "### Top 5 Skills",
    "",
    "| Skill | Active jobs | Share (%) |",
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
    f"- Lowest median: **{lowest_experience['group_name']}**, "
    f"{lowest_experience['median_lpa']} LPA.",
    f"- Highest median: **{highest_experience['group_name']}**, "
    f"{highest_experience['median_lpa']} LPA.",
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
    f"- Median salary: **{highest_role['median_lpa']} LPA**.",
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
    f"- Highest median skill benchmark: **{highest_skill_salary['group_name']}**.",
    f"- Median salary: **{highest_skill_salary['median_lpa']} LPA**.",
    "",
    "## 5. Business Interpretation",
    "",
    "- Python and SQL are prominent skills in the observed technology market.",
    "- Salary benchmarks generally increase across experience categories.",
    "- Salary differences across role families indicate that role specialization "
    "is relevant when evaluating compensation.",
    "- Skill-level salary comparisons should be interpreted with their sample counts.",
    "",
    "## 6. Data Limitations",
    "",
    "- These are aggregate datasets, not individual job postings.",
    "- The analysis does not provide company-level or city-level comparisons.",
    "- Active postings do not represent completed hires.",
    "- Salaries are employer-stated benchmarks, not guaranteed compensation.",
    "- Small sample sizes can make salary benchmarks less reliable.",
    "- The dataset is a historical snapshot, not a live market feed.",
    "",
    "## 7. Data Source and Attribution",
    "",
    "Source: Jobspiq Public Dataset",
    "",
    "https://github.com/jobspiq/jobspiq-public",
    "",
    "License: Creative Commons Attribution 4.0 International (CC BY 4.0).",
    "",
    "Dataset snapshot: 18 October 2026.",
]

report_path = REPORT_DIR / "business_insights_report.md"
report_path.write_text("\n".join(lines), encoding="utf-8")

print(f"Report generated: {report_path}")
