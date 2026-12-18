# India Data Analyst Job Market Intelligence

### Analyzing Technology Skills Demand and Salary Benchmarks in India

An end-to-end data analytics project using Jobspiq public aggregate datasets. The project combines Python, PostgreSQL, SQL, data validation, statistical analysis, and an interactive Streamlit dashboard.

**Dataset snapshot:** 18 October 2026
**Salary unit:** INR LPA

---

## 🚀 Live Dashboard

**[Open Interactive Dashboard](https://india-da-job-market-intelligence.streamlit.app)**

Explore skills demand, salary benchmarks, and career insights through the interactive dashboard.

---

## 1. Project Overview

The objective is to analyze India's technology job market, identify demanded technical skills, and examine employer-stated salary benchmarks across experience levels, role families, and technical skills.

### Analytical workflow

1. Inspect and validate source datasets.
2. Load aggregate data into PostgreSQL.
3. Perform SQL-based business analysis.
4. Analyze skills demand and salary benchmarks using Python.
5. Generate CSV outputs and visualizations.
6. Generate a business insights report.
7. Explore results through a Streamlit dashboard.

## 2. Business Questions

- Which technical skills have the highest observed demand?
- What share of technology job postings mention each skill?
- How do salary benchmarks vary by experience?
- Which role families have higher median salary benchmarks?
- How do salary benchmarks differ across technical skills?
- How should sample sizes affect interpretation?

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation |
| PostgreSQL | Relational data storage |
| SQL | Business analysis |
| Matplotlib and Seaborn | Data visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| Pytest | Automated testing |
| Git and GitHub | Version control |

## 4. Data Source

**Jobspiq Public Dataset**

https://github.com/jobspiq/jobspiq-public

Datasets used:

- `skills-demand-india.csv`
- `tech-salaries-stated-india.csv`

License: Creative Commons Attribution 4.0 International (CC BY 4.0).

The analysis uses aggregate datasets, not individual job-posting records.

## 5. Dashboard

The Streamlit dashboard contains four sections:

- **Market Overview:** Key indicators and market summaries.
- **Skills Demand:** Skill counts, demand shares, filtering, and CSV exports.
- **Salary Analysis:** Salary benchmarks by skill, role, and experience, including quartiles and sample-size warnings.
- **Career Intelligence:** Salary comparisons across experience levels and role categories.

Run the dashboard from the project root:

```bash
streamlit run dashboard/app.py
```

Open `http://localhost:8501` in your browser.

## 6. Key Findings

### Skills demand

| Skill | Active Jobs | Share |
|---|---:|---:|
| Python | 20,331 | 29.4% |
| SQL | 14,615 | 21.2% |
| CI/CD | 13,985 | 20.3% |
| AWS | 12,923 | 18.7% |
| Microsoft Azure | 11,930 | 17.3% |

### Salary by experience

| Experience | Samples | Median Salary |
|---|---:|---:|
| 0–1 years | 47 | ₹5.5 LPA |
| 2–4 years | 180 | ₹13.0 LPA |
| 5–8 years | 151 | ₹21.5 LPA |
| 9+ years | 34 | ₹29.8 LPA |

### Salary by role family

| Role Family | Samples | Median Salary |
|---|---:|---:|
| Software Development | 146 | ₹16.0 LPA |
| Data Science, ML & AI | 88 | ₹18.3 LPA |
| DevOps, SRE & Cloud | 39 | ₹17.5 LPA |
| QA & Test Automation | 35 | ₹9.0 LPA |
| Data Engineering & Analytics | 32 | ₹16.5 LPA |

These are employer-stated salary benchmarks, not guaranteed compensation.

## 7. Project Structure

```text
india-data-analyst-job-market-intelligence/
├── dashboard/
│   ├── app.py
│   └── README.md
├── data/
│   ├── raw/
│   │   └── jobspiq/
│   └── processed/
├── docs/
│   ├── business_questions.md
│   ├── data_dictionary.md
│   ├── findings.md
│   ├── limitations.md
│   ├── methodology.md
│   ├── project_architecture.md
│   └── resume_project_description.md
├── notebooks/
│   └── README.md
├── reports/
│   ├── figures/
│   ├── outputs/
│   ├── business_insights_report.md
│   └── data_quality_report.md
├── sql/
│   ├── 01_schema.sql
│   ├── 02_data_quality_checks.sql
│   ├── 03_business_analysis.sql
│   └── 05_advanced_analysis.sql
├── src/
│   ├── cleaning/
│   ├── collection/
│   ├── database/
│   ├── analyze_job_market.py
│   ├── generate_insights_report.py
│   ├── inspect_data.py
│   └── load_jobspiq_data.py
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 8. Analysis Outputs

The analysis generates:

- Top demanded skills.
- Salary benchmarks by experience.
- Salary benchmarks by role family.
- Salary benchmarks by technical skill.
- Salary quartile comparisons.
- CSV exports.
- Charts and visualizations.
- A business insights report.

## 9. Installation and Setup

Clone the repository:

```bash
git clone git@github.com:mayankchoudhary-dev/india-data-analyst-job-market-intelligence.git
cd india-data-analyst-job-market-intelligence
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure PostgreSQL and create the project database.

Copy `.env.example` to `.env` and enter your own database connection settings. Never commit `.env` or expose database credentials.

## 10. Run the Project

Run these commands from the project root, in order.

**Step 1 — Apply the database schema**

Execute `sql/01_schema.sql` against your configured PostgreSQL database using your PostgreSQL client.

**Step 2 — Load the aggregate datasets**

```bash
python src/load_jobspiq_data.py
```

**Step 3 — Run SQL data quality checks**

Execute `sql/02_data_quality_checks.sql` against the project database.

**Step 4 — Run Python analysis**

```bash
python src/analyze_job_market.py
```

**Step 5 — Generate the business insights report**

```bash
python src/generate_insights_report.py
```

**Step 6 — Launch the dashboard**

```bash
streamlit run dashboard/app.py
```

Open `http://localhost:8501`.

## 11. Testing

Run the automated test suite:

```bash
python -m pytest -v
```

Check Python syntax:

```bash
python -m compileall -q src dashboard tests
```

## 12. Data Limitations

- The source contains aggregate statistics rather than individual job postings.
- Company-level and city-level analysis is not supported by the available datasets.
- Active job counts do not represent completed hires.
- Salary figures are employer-stated benchmarks, not guaranteed compensation.
- Sample sizes vary across salary categories.
- Skill counts can overlap because one posting may mention multiple skills.
- Group-level medians must not be averaged to calculate an overall market median.
- The analysis is based on a historical snapshot dated 18 October 2026, not a live job-market feed.
- The skills dataset uses a 30-day observation window; the salary dataset uses a 90-day observation window.

## 13. Attribution

Source: Jobspiq Public Dataset
https://github.com/jobspiq/jobspiq-public

Dataset license: Creative Commons Attribution 4.0 International (CC BY 4.0).

This project is an independent analysis and is not an official Jobspiq report.

## Dashboard Preview

### Market Overview
![Market Overview](assets/screenshots/market-overview.png)

### Skills Demand
![Skills Demand](assets/screenshots/skills-demand.png)

### Salary Analysis
![Salary Analysis](assets/screenshots/salary-analysis.png)

### Career Intelligence
![Career Intelligence](assets/screenshots/career-intelligence.png)
