# Data and Analytical Limitations

## 1. Historical Data

The project uses a Jobspiq dataset snapshot dated 18 October 2026.

It is not a live job-market feed. Dashboard values and reports describe this historical snapshot.

## 2. Aggregate Data

The source contains aggregate skill-demand and salary-benchmark records rather than individual job postings.

Consequently, this project cannot reliably identify:

- Individual job listings.
- Hiring companies.
- Job locations or cities.
- Individual employee compensation.
- Completed hires.
- Unique job counts from summed skill counts.

## 3. Skill-Demand Counts

One job posting may mention multiple skills. Therefore, skill-level active-job counts can overlap.

Adding skill counts would not produce a valid unique-posting total.

## 4. Salary Benchmarks

Salary figures are employer-stated aggregate benchmarks. They are not guaranteed offers, actual employee salaries, or confirmed hiring outcomes.

Salary observations vary by group. A median from one group must not be averaged with another group median to estimate an overall median.

## 5. Sample Sizes

Salary sample sizes differ across experience, role-family, and skill groups.

Groups with fewer observations may have less stable benchmarks. Comparisons should include sample counts and quartiles.

## 6. Different Observation Windows

- Skills demand: 30-day observation window.
- Salary benchmarks: 90-day observation window.

The two measures therefore do not represent identical observation periods.

## 7. No Causal Conclusions

The analysis is descriptive. It does not establish that a particular skill causes higher salary or that demand causes compensation differences.

## 8. Source Coverage

The findings depend on the scope, collection methodology, definitions, and coverage of the original Jobspiq datasets.

They should not be interpreted as a complete census of India's technology labour market.

## 9. Attribution

Source: Jobspiq Public Dataset

https://github.com/jobspiq/jobspiq-public

License: Creative Commons Attribution 4.0 International (CC BY 4.0).
