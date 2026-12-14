# India Data Analyst Job Market Intelligence
### Analyzing Technology Skills Demand & Salary Benchmarks in India

A data analytics project that explores India's technology job market using publicly available aggregate datasets. It combines data processing, Python analytics, PostgreSQL, SQL business analysis, and an interactive Streamlit dashboard to identify in-demand skills and understand salary benchmarks.

**Dataset Snapshot:** 18 October 2026  
**Salary Unit:** INR LPA

---

## 1. Project Overview

The objective of this project is to analyze India's technology job market, identify high-demand technical skills, compare employer-stated salary benchmarks, and generate actionable insights.

The project follows an end-to-end analytics workflow:

- Data inspection and validation
- Data cleaning and transformation
- Exploratory data analysis
- PostgreSQL data storage
- SQL-based business analysis
- Salary and skills benchmarking
- Interactive dashboard development
- Business insights and reporting

## 2. Business Questions

1. Which technical skills have the highest demand in India's technology job market?
2. What percentage of technology job postings mention each skill?
3. How do salary benchmarks vary across experience levels?
4. Which technology role families have higher median salary benchmarks?
5. How do salary benchmarks differ across technical skills?
6. How reliable are comparisons when sample sizes differ?

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation and transformation |
| PostgreSQL | Relational data storage |
| SQL | Business analysis and querying |
| Matplotlib & Seaborn | Data visualization |
| Streamlit | Interactive dashboard |
| Plotly | Interactive charts |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## 4. Data Source

**Jobspiq Public Dataset**

https://github.com/jobspiq/jobspiq-public

Datasets used:

- `skills-demand-india.csv`
- `tech-salaries-stated-india.csv`

The source dataset is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0).

## 5. Dashboard

The project includes an interactive Streamlit dashboard with four analytical sections.

### Market Overview
- Key market indicators
- Most demanded technical skills
- Salary benchmarks across roles and experience

### Skills Demand
- Technical skill demand comparison
- Active job counts
- Skill demand percentages
- Interactive filtering and CSV exports

### Salary Analysis
- Salary benchmarks by skill, role, and experience
- Lower quartile (Q1)
- Median salary
- Upper quartile (Q3)
- Small-sample warnings

### Career Intelligence
- Salary progression across experience levels
- Technology role comparisons
- Interactive salary benchmarking

## 6. Key Findings

### Skills Demand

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

These values represent employer-stated salary benchmarks, not guaranteed compensation.

## 7. Project Structure

```text
india-data-analyst-job-market-intelligence/
│
├── dashboard/
│   ├── app.py
│   └── README.md
│
├── data/
│   └── raw/
│       └── jobspiq/
│
├── docs/
│   └── methodology.md
│
├── notebooks/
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
├── .gitignore
├── requirements.txt
└── README.md
```

## 8. Analysis Outputs

The project generates:

- Top demanded technical skills
- Salary comparison by experience
- Salary comparison by role family
- Salary benchmarks by skill
- Salary quartile comparisons
- CSV exports for further analysis
- Business insights report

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

Configure environment variables using `.env.example` as a reference. Do not commit your actual `.env` file or database credentials.

## 10. Run the Project

Run the analysis:

```bash
python src/analyze_job_market.py
```

Generate the business insights report:

```bash
python src/generate_insights_report.py
```

Launch the interactive dashboard:

```bash
streamlit run dashboard/app.py
```

The dashboard will be available at:

```text
http://localhost:8501
```

## 11. Testing and Data Quality

The project includes automated tests covering data and database-related functionality.

Data quality checks include:

- Required-column validation
- Missing-value checks
- Duplicate-record checks
- Numeric range validation
- Salary quartile consistency checks

Run the test suite:

```bash
python -m pytest -v
```

## 12. Important Limitations

- The datasets contain aggregate statistics rather than individual job postings.
- Company-level and city-level comparisons are not supported by the available data.
- Active postings do not represent completed hires.
- Salary values are employer-stated benchmarks.
- Sample sizes differ across salary categories.
- Skill-level job counts can overlap because one posting may mention multiple skills.
- Group-level salary medians must not be averaged to calculate an overall market median.
- The analysis represents a historical snapshot dated 18 October 2026, not a live job-market feed.
- The skills dataset uses a 30-day observation window; the salary dataset uses a 90-day observation window.

## 13. Author

**Data Analytics Portfolio Project**

## 14. License and Attribution

Dataset source: Jobspiq Public Dataset  
https://github.com/jobspiq/jobspiq-public

Dataset license: Creative Commons Attribution 4.0 International (CC BY 4.0).

The analysis code and documentation are separate from the original dataset and should not be interpreted as official Jobspiq findings.