
-- =====================================================
-- INDIA TECHNOLOGY JOB MARKET INTELLIGENCE
-- BUSINESS ANALYSIS USING POSTGRESQL
-- Data source: Jobspiq
-- Snapshot: 2026-10-18
-- =====================================================


-- Q1. Top 10 most demanded skills in India

SELECT
    rank,
    skill,
    active_jobs,
    share_of_tech_jobs_pct
FROM skill_demand
ORDER BY active_jobs DESC
LIMIT 10;


-- Q2. Which skills have demand above 10%?

SELECT
    skill,
    active_jobs,
    share_of_tech_jobs_pct
FROM skill_demand
WHERE share_of_tech_jobs_pct > 10
ORDER BY share_of_tech_jobs_pct DESC;


-- Q3. What is the salary distribution by experience?

SELECT
    group_name AS experience_level,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa
FROM salary_benchmarks
WHERE group_type = 'experience'
ORDER BY
    CASE
        WHEN group_name = '0–1 years' THEN 1
        WHEN group_name = '2–4 years' THEN 2
        WHEN group_name = '5–8 years' THEN 3
        WHEN group_name = '9+ years' THEN 4
        ELSE 5
    END;


-- Q4. Which role family has the highest median salary?

SELECT
    group_name AS role_family,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa
FROM salary_benchmarks
WHERE group_type = 'role_family'
ORDER BY median_lpa DESC;


-- Q5. Compare salary benchmarks across skills

SELECT
    group_name AS skill,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa
FROM salary_benchmarks
WHERE group_type = 'skill'
ORDER BY median_lpa DESC;


-- Q6. Overall technology salary benchmark

SELECT
    group_name,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa
FROM salary_benchmarks
WHERE group_type = 'overall';
