# Data Dictionary

## Project Data Source

This project uses aggregate technology job-market datasets from Jobspiq.

The source contains two datasets:

1. Skill demand
2. Salary benchmarks

It does not contain individual job postings, company records, or
city-level job information.

## 1. Skill Demand

Database table: `skill_demand`

| Column | Data Type | Description |
|---|---|---|
| id | BIGINT | Database-generated unique identifier |
| rank | INTEGER | Skill ranking in the source dataset |
| skill | TEXT | Technology skill name |
| active_jobs | INTEGER | Number of active jobs associated with the skill |
| share_of_tech_jobs_pct | NUMERIC | Percentage share of technology jobs |
| page_url | TEXT | Source reference URL |
| as_of | DATE | Date of the dataset snapshot |
| window_days | INTEGER | Observation window in days |
| attribution | TEXT | Source attribution information |

Unique key: `(skill, as_of)`

## 2. Salary Benchmarks

Database table: `salary_benchmarks`

| Column | Data Type | Description |
|---|---|---|
| id | BIGINT | Database-generated unique identifier |
| group_type | TEXT | Benchmark category, such as role, experience, or skill |
| group_name | TEXT | Name of the role, experience group, or skill |
| stated_salaries | INTEGER | Number of salary observations |
| lower_quartile_lpa | NUMERIC | Lower salary quartile in LPA |
| median_lpa | NUMERIC | Median salary in LPA |
| upper_quartile_lpa | NUMERIC | Upper salary quartile in LPA |
| as_of | DATE | Date of the dataset snapshot |
| window_days | INTEGER | Observation window in days |
| attribution | TEXT | Source attribution information |

Unique key: `(group_type, group_name, as_of)`

## Important Definitions

- LPA: Lakhs Per Annum.
- Active jobs: Job postings associated with a skill in the source dataset.
- Stated salaries: Number of salary observations available for a benchmark.
- Quartiles: Salary distribution boundaries representing the 25th, 50th,
  and 75th percentiles.

## Data Interpretation Notes

- One job posting may require multiple skills.
- Skill-level active-job counts must not be added to calculate unique jobs.
- Salary benchmarks represent groups, not individual employees.
- Group medians must not be averaged to calculate an overall median.
- Salary observations can differ between groups.
- Aggregate data does not support company-level or city-level conclusions.
