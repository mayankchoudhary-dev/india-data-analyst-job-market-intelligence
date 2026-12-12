# Project Methodology

## 1. Objective

Analyze technology skill demand and employer-stated salary benchmarks in India using public aggregate datasets.

## 2. Data Sources

Source repository:
https://github.com/jobspiq/jobspiq-public

Files:
- skills-demand-india.csv
- tech-salaries-stated-india.csv

Snapshot date: 18 October 2026.

Observation windows:
- Skills demand: 30 days
- Salary benchmarks: 90 days

## 3. Data Scope

The skills dataset measures active technology job postings mentioning particular skills.

The salary dataset contains employer-stated salary benchmarks grouped by:
- Overall market
- Experience
- Role family
- Skill

These datasets are aggregate datasets. They do not provide individual job records, company names, or city-level posting information.

## 4. Data Processing

The workflow includes:
1. Downloading and storing the source CSV files.
2. Inspecting source columns and data types.
3. Validating required fields and missing values.
4. Checking duplicate records.
5. Validating numeric values and salary quartile ordering.
6. Loading cleaned aggregate data into PostgreSQL.
7. Executing SQL analysis queries.
8. Performing Python-based analysis and visualization.
9. Exporting analytical results to CSV.
10. Generating an executive insights report.

## 5. Analytical Methods

### Skills Demand
- Sort skills by active job count.
- Compare percentage share of technology job postings.
- Identify the most frequently demanded skills.

### Salary by Experience
- Compare lower quartile, median, and upper quartile salary.
- Calculate salary differences between experience groups.
- Consider sample sizes when interpreting comparisons.

### Salary by Role Family
- Compare median salary across role families.
- Identify higher and lower salary benchmarks.

### Salary by Skill
- Compare employer-stated salary benchmarks across skills.
- Evaluate sample counts before drawing conclusions.

## 6. Data Quality

Validation includes:
- Required-column checks.
- Missing-value checks.
- Duplicate checks.
- Non-negative count checks.
- Percentage range checks.
- Salary quartile ordering checks.

Automated tests are maintained using Pytest.

## 7. Limitations

- Active job postings are not equivalent to hires.
- Aggregate datasets cannot support individual job-level analysis.
- Employer-stated salary figures may differ from actual compensation.
- Small sample groups may produce less stable benchmarks.
- The dataset is a historical snapshot and does not represent live market conditions.
- Skill demand and salary observation windows are different.

## 8. Attribution

Source: Jobspiq Public Dataset  
https://github.com/jobspiq/jobspiq-public

License: Creative Commons Attribution 4.0 International (CC BY 4.0).
