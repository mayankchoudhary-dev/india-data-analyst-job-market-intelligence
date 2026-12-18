
-- ============================================================
-- PROJECT: India Technology Job Market Intelligence
-- FILE: 05_advanced_analysis.sql
-- PURPOSE: Advanced SQL Business Analysis
-- DATABASE: india_job_market
-- ============================================================


-- 1. RANK TECHNOLOGY SKILLS BY JOB DEMAND
-- Business question: Which skills have the highest demand?

SELECT
    skill,
    active_jobs,
    share_of_tech_jobs_pct,
    DENSE_RANK() OVER (
        ORDER BY active_jobs DESC
    ) AS demand_rank
FROM skill_demand
WHERE as_of = (
    SELECT MAX(s.as_of)
    FROM skill_demand s
    WHERE EXISTS (
        SELECT 1 FROM salary_benchmarks b
        WHERE b.as_of = s.as_of
    )
)
ORDER BY demand_rank;


-- ============================================================
-- 2. SALARY SPREAD BY EXPERIENCE
-- Business question: How wide is the salary range at each level?

SELECT
    group_name AS experience_level,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa,
    ROUND(
        upper_quartile_lpa - lower_quartile_lpa,
        2
    ) AS salary_spread_lpa
FROM salary_benchmarks
WHERE group_type = 'experience'
  AND as_of = (
    SELECT MAX(b.as_of)
    FROM salary_benchmarks b
    WHERE EXISTS (
        SELECT 1 FROM skill_demand s
        WHERE s.as_of = b.as_of
    )
)
ORDER BY
    CASE group_name
        WHEN '0–1 years' THEN 1
        WHEN '2–4 years' THEN 2
        WHEN '5–8 years' THEN 3
        WHEN '9+ years' THEN 4
        ELSE 5
    END;


-- ============================================================
-- 3. MEDIAN SALARY DIFFERENCE BETWEEN EXPERIENCE LEVELS
-- Business question: How does median salary change across levels?

WITH experience AS (
    SELECT
        group_name,
        median_lpa,
        CASE group_name
            WHEN '0–1 years' THEN 1
            WHEN '2–4 years' THEN 2
            WHEN '5–8 years' THEN 3
            WHEN '9+ years' THEN 4
        END AS experience_order
    FROM salary_benchmarks
    WHERE group_type = 'experience'
      AND as_of = (
    SELECT MAX(b.as_of)
    FROM salary_benchmarks b
    WHERE EXISTS (
        SELECT 1 FROM skill_demand s
        WHERE s.as_of = b.as_of
    )
)
),
comparison AS (
    SELECT
        group_name,
        median_lpa,
        experience_order,
        LAG(median_lpa) OVER (
            ORDER BY experience_order
        ) AS previous_median
    FROM experience
)
SELECT
    group_name AS experience_level,
    median_lpa,
    previous_median,
    ROUND(median_lpa - previous_median, 2)
        AS median_difference_lpa,
    ROUND(
        100.0 * (median_lpa - previous_median)
        / NULLIF(previous_median, 0),
        2
    ) AS median_difference_pct
FROM comparison
ORDER BY experience_order;


-- ============================================================
-- 4. RANK ROLE FAMILIES BY MEDIAN SALARY
-- Business question: Which technology role families pay more?

SELECT
    group_name AS role_family,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa,
    DENSE_RANK() OVER (
        ORDER BY median_lpa DESC
    ) AS salary_rank
FROM salary_benchmarks
WHERE group_type = 'role_family'
  AND as_of = (
    SELECT MAX(b.as_of)
    FROM salary_benchmarks b
    WHERE EXISTS (
        SELECT 1 FROM skill_demand s
        WHERE s.as_of = b.as_of
    )
)
ORDER BY salary_rank;


-- ============================================================
-- 5. IDENTIFY LOW-SAMPLE SALARY BENCHMARKS
-- Business question: Which salary benchmarks have limited evidence?

SELECT
    group_type,
    group_name,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa,
    CASE
        WHEN stated_salaries < 10 THEN 'Very small sample'
        WHEN stated_salaries < 30 THEN 'Small sample'
        WHEN stated_salaries < 50 THEN 'Limited sample'
        ELSE 'Larger sample'
    END AS sample_size_category
FROM salary_benchmarks
WHERE stated_salaries < 50
  AND as_of = (
    SELECT MAX(b.as_of)
    FROM salary_benchmarks b
    WHERE EXISTS (
        SELECT 1 FROM skill_demand s
        WHERE s.as_of = b.as_of
    )
)
ORDER BY stated_salaries ASC;


-- ============================================================
-- 6. COMPARE SKILL DEMAND WITH SKILL SALARY BENCHMARKS
-- Business question: Which skills have both demand and salary data?

SELECT
    s.skill,
    s.active_jobs,
    s.share_of_tech_jobs_pct,
    b.stated_salaries,
    b.lower_quartile_lpa,
    b.median_lpa,
    b.upper_quartile_lpa
FROM skill_demand s
INNER JOIN salary_benchmarks b
    ON LOWER(TRIM(s.skill)) = LOWER(TRIM(b.group_name))
WHERE b.group_type = 'skill'
  AND s.as_of = (
    SELECT MAX(s.as_of)
    FROM skill_demand s
    WHERE EXISTS (
        SELECT 1 FROM salary_benchmarks b
        WHERE b.as_of = s.as_of
    )
)
  AND b.as_of = (
    SELECT MAX(b.as_of)
    FROM salary_benchmarks b
    WHERE EXISTS (
        SELECT 1 FROM skill_demand s
        WHERE s.as_of = b.as_of
    )
)
ORDER BY s.active_jobs DESC;


-- ============================================================
-- END OF ADVANCED SQL ANALYSIS
-- ============================================================
