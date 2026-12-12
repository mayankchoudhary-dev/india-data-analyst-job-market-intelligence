# Methodology

1. Collect records only from sources whose terms permit the intended API use, analysis, and redistribution.
2. Preserve original exports in a secure local raw-data directory.
3. Map provider-specific fields to the canonical input schema documented in the README.
4. Normalize text, dates, numeric fields, salary periods, work modes, and skills.
5. Reject records without a job title or with invalid negative/reversed salary bounds; review the rejection file.
6. Deduplicate by source plus source job ID where available. Otherwise use a conservative title/company/location/date composite key.
7. Load normalized records into PostgreSQL dimensions and fact/bridge tables.
8. Run quality checks before analysis.
9. Publish findings with collection window, source coverage, sample size, missingness, and limitations.
10. Refresh data only according to provider terms and record the collection timestamp.

## Known limitations
- Job board postings are not a census of all Indian vacancies.
- Skills extraction based on text matching can miss synonyms and context.
- Salary disclosure is incomplete and may not represent actual compensation.
- Deduplication can miss reposts or accidentally merge similar postings.
- Experience and work mode can be ambiguous in source descriptions.
