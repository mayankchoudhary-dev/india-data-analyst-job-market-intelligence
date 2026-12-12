# India Data Analyst Job Market Intelligence

An end-to-end analytics project to study Data Analyst job postings in India: hiring locations, advertised salaries, required skills, experience, employment types, and work modes.

> **Data integrity:** This repository contains code and templates. Do not describe sample/test data as real market data. Findings should only be published after collecting and validating real job postings from permitted sources.

## Project status
- [ ] Configure a permitted job-data source
- [ ] Collect raw job postings
- [ ] Clean and standardize records
- [ ] Load PostgreSQL tables
- [ ] Run SQL analysis
- [ ] Complete exploratory analysis
- [ ] Build Power BI report
- [ ] Publish verified findings

## Architecture
`Public/authorized job source → Python collection → raw CSV → cleaning → processed CSV → PostgreSQL → SQL analysis → Power BI → report`

## Repository structure
```text
data/
  raw/                 # Original source exports; generally gitignored
  processed/           # Cleaned exports; generally gitignored
  sample/              # Small, clearly-labelled test data only
src/
  collection/          # Source-specific collectors
  cleaning/            # Cleaning and normalization
  database/            # PostgreSQL loading
sql/                   # Schema, checks and analysis
notebooks/             # EDA notebooks
dashboard/             # Power BI file and screenshots
reports/               # Verified findings and data quality report
tests/                 # Automated tests
docs/                  # Data dictionary and methodology
```

## Quick start

### 1. Create environment
```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment
```bash
cp .env.example .env
```
Fill in PostgreSQL settings and credentials for the job-data provider you are authorized to use. Never commit `.env` or API keys.

### 3. Add source data
Export job postings from a permitted API or dataset to:
`data/raw/job_postings.csv`

The collector is intentionally source-specific: implement only an API/feed whose terms permit your intended use. Do not scrape sites in violation of their terms or access controls.

### 4. Clean data
```bash
python -m src.cleaning.clean_data \
  --input data/raw/job_postings.csv \
  --output data/processed/cleaned_jobs.csv \
  --skills-output data/processed/job_skills.csv \
  --rejected-output data/processed/rejected_jobs.csv
```

### 5. Create PostgreSQL schema and load
Create the database `india_job_market`, then run:
```bash
psql -d india_job_market -f sql/01_schema.sql
python -m src.database.load_postgres
```

### 6. Run SQL analysis
```bash
psql -d india_job_market -f sql/02_data_quality_checks.sql
psql -d india_job_market -f sql/03_business_analysis.sql
```

## Canonical input columns
The cleaner accepts these columns (optional columns may be blank):
`source_job_id, job_title, company_name, location, city, state, country, salary_min, salary_max, salary_currency, salary_period, experience_min, experience_max, employment_type, work_mode, required_skills, education, job_description, posting_date, application_url, source, collected_at`

`required_skills` may be a comma- or semicolon-separated string. Preserve source exports separately before transformation.

## Salary methodology
- Store salary amounts as numeric values with an explicit currency and period.
- Convert monthly INR to annual INR only when the period is explicitly known.
- Do not infer salary from job title or market averages.
- Keep records with undisclosed salary; represent unknown values as NULL, not zero.
- Compare salaries only after currency and pay-period normalization.
- Treat salary midpoint as an estimate, not an observed salary.

## Data limitations
Job-board data is not a census of all vacancies in India. Platform coverage, duplicate listings, stale posts, salary disclosure, and inconsistent job-title/skill wording can bias results. Report source coverage, collection dates, missingness, and deduplication rules alongside findings.

## Power BI
Connect Power BI to the PostgreSQL database or exported processed tables. Suggested pages:
1. Market Overview
2. Salary Intelligence
3. Skills Demand
4. Experience & Location

Do not publish dashboard screenshots until they show actual validated data.

## License and source compliance
Check each data provider's API terms, dataset license, attribution requirements, and redistribution restrictions before collecting or publishing records. Do not commit personal data, credentials, or restricted raw exports.
