# Project Findings

**Dataset snapshot:** 18 October 2026

**Source:** Jobspiq public aggregate datasets

## 1. Technology Skills Demand

| Rank | Skill | Active job mentions | Share |
|---:|---|---:|---:|
| 1 | Python | 20,331 | 29.4% |
| 2 | SQL | 14,615 | 21.2% |
| 3 | CI/CD | 13,985 | 20.3% |
| 4 | AWS | 12,923 | 18.7% |
| 5 | Microsoft Azure | 11,930 | 17.3% |

Python and SQL have the highest observed demand counts in the supplied skills dataset.

These are skill-level counts. A single posting can mention multiple skills, so the counts are not unique job totals.

## 2. Salary by Experience

| Experience | Samples | Q1 (LPA) | Median (LPA) | Q3 (LPA) |
|---|---:|---:|---:|---:|
| 0–1 years | 47 | 3.5 | 5.5 | 9.0 |
| 2–4 years | 180 | 8.0 | 13.0 | 20.0 |
| 5–8 years | 151 | 15.0 | 21.5 | 31.5 |
| 9+ years | 34 | 21.0 | 29.8 | 47.5 |

The observed median benchmarks increase across the four experience categories.

This is a comparison of aggregate groups, not evidence that an individual employee will experience the same salary progression.

## 3. Salary by Role Family

| Role family | Samples | Median (LPA) |
|---|---:|---:|
| Data Science, ML & AI | 88 | 18.3 |
| DevOps, SRE & Cloud | 39 | 17.5 |
| Data Engineering & Analytics | 32 | 16.5 |
| Software Development | 146 | 16.0 |
| QA & Test Automation | 35 | 9.0 |

Data Science, ML & AI has the highest median benchmark among the role families in this dataset.

## 4. Salary by Technical Skill

| Skill | Samples | Median (LPA) |
|---|---:|---:|
| LLMs | 72 | 21.8 |
| Google Cloud | 77 | 21.5 |
| AWS | 152 | 19.0 |
| CI/CD | 152 | 19.0 |
| PostgreSQL | 76 | 19.0 |
| Microsoft Azure | 114 | 19.0 |
| Python | 214 | 16.8 |
| SQL | 142 | 16.3 |

LLMs have the highest median salary benchmark among the 15 skill salary groups included in the analysis.

## 5. Interpretation

- Python and SQL are prominent in the observed skill-demand dataset.
- Salary benchmarks vary across experience groups and role families.
- Sample sizes differ between groups and should be considered when comparing medians.
- Demand counts and salary samples measure different things and must not be treated as directly equivalent.

## 6. Evidence and Limitations

The analysis uses 76 skill-demand records and 25 salary-benchmark records.

The source datasets are historical aggregate snapshots, not live job-market feeds. They do not support company-level, city-level, individual job-posting, or causal conclusions.

See [Data Limitations](limitations.md) and [Project Methodology](methodology.md).
