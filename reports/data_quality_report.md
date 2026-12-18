# Data Quality Report

## Scope

This report evaluates the supplied Jobspiq aggregate CSV datasets.
It does not describe individual job-posting records.

## Source File Metrics

| Metric | Skills dataset | Salary dataset |
|---|---:|---:|
| Source rows | 76 | 25 |
| Required columns | 8 | 9 |
| Missing cells | 0 | 0 |
| Exact duplicate rows | 0 | 0 |

## Validation

- Both source files passed the loader's required-column and value validation.
- Numeric values, integer fields, date values, and salary quartile ordering were validated.
- Business-key duplicates were checked by the loader.
- Validation is fail-fast; invalid source records stop processing.
- The loader does not create a rejected-records file or maintain a rejected-row counter.

## Snapshot and Observation Windows

- Skills snapshot: 2026-10-18.
- Salary snapshot: 2026-10-18.
- Common snapshot date consistent: Yes.
- Skills observation window (days): 30.
- Salary observation window (days): 90.

## Attribution

- Skills dataset: Jobspiq (https://jobspiq.in/data), CC BY 4.0.
- Salary dataset: Jobspiq (https://jobspiq.in/data), CC BY 4.0.

## Metrics Not Available

- Rejected job-posting rows: not applicable; these are aggregate datasets.
- Missing company, location, or posting date: not applicable; these fields are not provided.
- Rejected-row count: not tracked by the fail-fast loader.

## Conclusion

The supplied source files passed the current loader validation. This is a source-file quality assessment, not an independent audit of the original data collection process.
