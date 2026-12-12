# India Technology Job Market Intelligence
### Skills Demand & Salary Analysis

A data analytics project exploring technology skill demand and employer-stated salary benchmarks in India using publicly available aggregate datasets.

## Project Overview

The objective of this project is to analyze the Indian technology job market, identify in-demand technical skills, compare salary benchmarks across experience levels and role families, and extract actionable insights.

The project uses Python, Pandas, SQL, PostgreSQL, Matplotlib and Seaborn to build a reproducible analytics workflow.

**Dataset snapshot:** 18 October 2026

## Business Questions

1. Which technical skills have the highest demand in India's technology job market?
2. What percentage of technology job postings mention each skill?
3. How do salary benchmarks vary across experience levels?
4. Which technology role families have higher median salary benchmarks?
5. How do salary benchmarks differ across technical skills?
6. How reliable are the comparisons when sample sizes differ?

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation |
| PostgreSQL | Relational data storage |
| SQL | Business analysis and querying |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## Data Source

Jobspiq Public Dataset:

https://github.com/jobspiq/jobspiq-public

The project uses:
- `skills-demand-india.csv`
- `tech-salaries-stated-india.csv`

The dataset is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0). Attribution is provided to Jobspiq.

## Project Structure

```text
india-data-analyst-job-market-intelligence/
│
├── data/
│   └── raw/
│       └── jobspiq/
│
├── docs/
│   └── methodology.md
│
├── reports/
│   ├── figures/
│   ├── outputs/
│   └── business_insights_report.md
│
├── sql/
│   ├── 01_schema.sql
│   ├── 04_jobspiq_business_analysis.sql
│   └── 05_advanced_analysis.sql
│
├── src/
│   ├── analyze_job_market.py
│   ├── generate_insights_report.py
│   └── ...
│
├── tests/
│
├── .env.example
├── requirements.txt
└── README.md
```

## Key Findings

### Skills Demand

The leading skills in the observed dataset include:

| Skill | Active Jobs | Share |
|---|---:|---:|
| Python | 20,331 | 29.4% |
| SQL | 14,615 | 21.2% |
| CI/CD | 13,985 | 20.3% |
| AWS | 12,923 | 18.7% |
| Microsoft Azure | 11,930 | 17.3% |

### Salary by Experience

| Experience | Sample Count | Median Salary |
|---|---:|---:|
| 0–1 years | 47 | ₹5.5 LPA |
| 2–4 years | 180 | ₹13 LPA |
| 5–8 years | 151 | ₹21.5 LPA |
| 9+ years | 34 | ₹29.8 LPA |

### Salary by Role Family

| Role Family | Sample Count | Median Salary |
|---|---:|---:|
| Software Development | 146 | ₹16 LPA |
| Data Science, ML & AI | 88 | ₹18.3 LPA |
| DevOps, SRE & Cloud | 39 | ₹17.5 LPA |
| QA & Test Automation | 35 | ₹9 LPA |
| Data Engineering & Analytics | 32 | ₹16.5 LPA |

These are employer-stated salary benchmarks from the source dataset, not guaranteed salaries.

## Analysis Outputs

The project generates:

- Top 10 demanded skills
- Salary comparison by experience
- Salary comparison by role family
- Salary benchmarks by skill
- Salary quartile comparison visualizations
- CSV exports for further analysis
- Executive business insights report

## Data Quality and Testing

The project includes:
- Required-column validation
- Missing-value checks
- Duplicate-record checks
- Numeric range validation
- Salary quartile consistency checks
- Automated tests using Pytest

Run tests:

```bash
pytest -v
```

## Run the Analysis

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Run the analysis:

```bash
python src/analyze_job_market.py
```

Generate the executive report:

```bash
python src/generate_insights_report.py
```

## Important Limitations

- The datasets contain aggregate statistics rather than individual job postings.
- The project does not support company-level or city-level job comparisons.
- Active postings do not represent completed hires.
- Salary values are employer-stated benchmarks.
- Sample sizes differ across salary categories.
- The analysis represents a historical snapshot dated 18 October 2026, not a live job-market feed.
- The skills dataset uses a 30-day observation window; the salary dataset uses a 90-day observation window.

## Author

Data Analytics Portfolio Project

## License and Attribution

Dataset source: Jobspiq Public Dataset  
https://github.com/jobspiq/jobspiq-public

Dataset license: CC BY 4.0

The analysis code and project documentation are separate from the original dataset and should not be interpreted as official Jobspiq findings.
