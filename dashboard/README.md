# Streamlit Dashboard

Interactive dashboard for exploring historical India technology job-market skill demand and salary benchmarks using Jobspiq aggregate datasets.

## Sections

1. Market Overview
2. Skills Demand
3. Salary Analysis
4. Career Intelligence

## Run

From the project root:

```bash
python src/analyze_job_market.py
streamlit run dashboard/app.py
```

Open http://localhost:8501.

## Data Scope

- Source: Jobspiq public aggregate datasets.
- Snapshot: 18 October 2026.
- Skills observation window: 30 days.
- Salary observation window: 90 days.
- Salary unit: INR LPA.
- Dashboard reads prepared CSV analysis outputs.
- It does not retrieve live job-market information.
- Company-level and city-level analysis is unavailable.
- Skill counts may overlap across postings.
- Salary benchmarks are aggregate employer-stated values.
