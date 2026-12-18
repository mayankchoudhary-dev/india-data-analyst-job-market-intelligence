# Project Architecture

## Overview

The project implements an analytics workflow using public aggregate datasets, Python, PostgreSQL, SQL, Pandas, visualization libraries, and Streamlit.

## Architecture

```text
Jobspiq Public Aggregate CSV Files
                 |
                 v
       Source Data Inspection
                 |
                 v
      Python Validation Layer
       src/load_jobspiq_data.py
                 |
                 v
             PostgreSQL
       skill_demand
       salary_benchmarks
                 |
          +------+------+
          |             |
          v             v
      SQL Analysis   Python Analysis
      sql/*.sql      src/analyze_job_market.py
          |             |
          +------+------+
                 |
                 v
         CSV Analysis Outputs
          reports/outputs/
                 |
          +------+------+
          |             |
          v             v
     Visualizations  Markdown Reports
     reports/figures reports/
          |
          v
     Streamlit Dashboard
       dashboard/app.py
```

## Main Components

### Source Data

`data/raw/jobspiq/`

Contains the original aggregate CSV datasets.

### Validation and Loading

`src/load_jobspiq_data.py`

- Checks required columns and values.
- Validates numeric fields.
- Checks duplicate business keys.
- Validates dates and salary quartiles.
- Loads data into PostgreSQL using conflict-aware UPSERT operations.

### Database

PostgreSQL stores:

- `skill_demand`
- `salary_benchmarks`

The project also preserves pre-existing database tables outside these canonical aggregate tables.

### SQL Analysis

`sql/`

Contains the schema, data-quality queries, business analysis, advanced analysis, and database constraint migration.

### Python Analysis

`src/analyze_job_market.py`

- Reads the latest common snapshot from PostgreSQL.
- Validates analytical inputs.
- Produces CSV exports.
- Generates charts.

### Reports

`reports/outputs/` contains analytical CSV files.

`reports/figures/` contains generated visualizations.

`reports/business_insights_report.md` contains the analytical report.

`reports/data_quality_report.md` contains source-data validation results.

### Dashboard

`dashboard/app.py` uses prepared CSV outputs to display the historical analysis interactively.

It does not fetch live job-market data.

## Reproduction Order

1. Configure PostgreSQL and `.env`.
2. Apply `sql/01_schema.sql`.
3. Apply `sql/06_add_data_quality_constraints.sql` when migrating an existing database.
4. Run `python src/load_jobspiq_data.py`.
5. Execute SQL quality and analysis scripts.
6. Run `python src/analyze_job_market.py`.
7. Generate reports.
8. Launch `streamlit run dashboard/app.py`.
