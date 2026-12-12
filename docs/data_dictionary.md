# Data Dictionary

## Jobs
| Field | Meaning |
|---|---|
| job_id | Internal unique identifier assigned during cleaning |
| source_job_id | Identifier supplied by the original source, if available |
| job_title | Posted role title |
| company_id | Link to companies |
| location_id | Link to locations |
| salary_min / salary_max | Advertised salary bounds, numeric |
| salary_currency | Currency code, e.g. INR |
| salary_period | Pay period, e.g. year or month |
| experience_min / experience_max | Parsed experience bounds in years, only when source supports it |
| employment_type | Full-time, contract, internship, etc. |
| work_mode | Remote, Hybrid, On-site, or Unspecified |
| posting_date | Original posting date |
| source | Data provider name |
| collected_at | Collection timestamp |

## Skills
`skills` stores normalized skill names. `job_skills` is the many-to-many bridge between jobs and skills.

## Important semantics
NULL means unknown or not supplied. It does not mean zero. Salary comparisons must be grouped by currency and pay period. Keep original source exports and document any parsing assumptions.
