-- =====================================================
-- INDIA TECHNOLOGY JOB MARKET INTELLIGENCE
-- BUSINESS ANALYSIS USING POSTGRESQL
-- Source: Jobspiq aggregate datasets
-- Salary unit: INR LPA
-- =====================================================


-- 1. Market overview
SELECT
    (SELECT COUNT(*) FROM skill_demand WHERE as_of = (
    SELECT MAX(s.as_of)
    FROM skill_demand s
    WHERE EXISTS (
        SELECT 1 FROM salary_benchmarks b
        WHERE b.as_of = s.as_of
    )
))
        AS skill_records,
    (SELECT COUNT(*) FROM salary_benchmarks WHERE as_of = (
    SELECT MAX(b.as_of)
    FROM salary_benchmarks b
    WHERE EXISTS (
        SELECT 1 FROM skill_demand s
        WHERE s.as_of = b.as_of
    )
))
        AS salary_records,
    (
    SELECT MAX(s.as_of)
    FROM skill_demand s
    WHERE EXISTS (
        SELECT 1 FROM salary_benchmarks b
        WHERE b.as_of = s.as_of
    )
) AS common_snapshot,
    (SELECT COUNT(DISTINCT as_of) FROM skill_demand)
        AS skill_snapshot_dates,
    (SELECT COUNT(DISTINCT as_of) FROM salary_benchmarks)
        AS salary_snapshot_dates;


-- 2. Top 10 most demanded skills
SELECT
    rank,
    skill,
    active_jobs,
    share_of_tech_jobs_pct
FROM skill_demand
WHERE as_of = (
    SELECT MAX(s.as_of)
    FROM skill_demand s
    WHERE EXISTS (
        SELECT 1 FROM salary_benchmarks b
        WHERE b.as_of = s.as_of
    )
)
ORDER BY active_jobs DESC
LIMIT 10;


-- 3. Skills with demand share above 10%
SELECT
    skill,
    active_jobs,
    share_of_tech_jobs_pct
FROM skill_demand
WHERE as_of = (
    SELECT MAX(s.as_of)
    FROM skill_demand s
    WHERE EXISTS (
        SELECT 1 FROM salary_benchmarks b
        WHERE b.as_of = s.as_of
    )
)
  AND share_of_tech_jobs_pct > 10
ORDER BY share_of_tech_jobs_pct DESC;


-- 4. Salary distribution by experience
SELECT
    group_name AS experience_level,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa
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


-- 5. Role families ranked by median salary
SELECT
    group_name AS role_family,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa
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
ORDER BY median_lpa DESC;


-- 6. Salary benchmarks by skill
SELECT
    group_name AS skill,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa
FROM salary_benchmarks
WHERE group_type = 'skill'
  AND as_of = (
    SELECT MAX(b.as_of)
    FROM salary_benchmarks b
    WHERE EXISTS (
        SELECT 1 FROM skill_demand s
        WHERE s.as_of = b.as_of
    )
)
ORDER BY median_lpa DESC;


-- 7. Overall technology salary benchmark
SELECT
    group_name,
    stated_salaries,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa
FROM salary_benchmarks
WHERE group_type = 'overall'
  AND as_of = (
    SELECT MAX(b.as_of)
    FROM salary_benchmarks b
    WHERE EXISTS (
        SELECT 1 FROM skill_demand s
        WHERE s.as_of = b.as_of
    )
);


-- 8. Salary spread by experience
SELECT
    group_name AS experience_level,
    lower_quartile_lpa,
    median_lpa,
    upper_quartile_lpa,
    ROUND(upper_quartile_lpa - lower_quartile_lpa, 2)
        AS salary_spread_lpa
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
ORDER BY median_lpa;


-- 9. Rank skills by demand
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


-- 10. Salary benchmarks with fewer than 50 observations
SELECT
    group_type,
    group_name,
    stated_salaries,
    median_lpa,
    CASE
        WHEN stated_salaries < 10 THEN 'Very small sample'
        WHEN stated_salaries < 30 THEN 'Small sample'
        ELSE 'Limited sample'
    END AS sample_warning
FROM salary_benchmarks
WHERE as_of = (
    SELECT MAX(b.as_of)
    FROM salary_benchmarks b
    WHERE EXISTS (
        SELECT 1 FROM skill_demand s
        WHERE s.as_of = b.as_of
    )
)
  AND stated_salaries < 50
ORDER BY stated_salaries;


-- 11. Compare skill demand with salary benchmarks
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


-- 12. Salary change between experience levels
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
    ROUND(median_lpa - previous_median, 2) AS median_difference_lpa,
    ROUND(
        100.0 * (median_lpa - previous_median)
        / NULLIF(previous_median, 0),
        2
    ) AS median_difference_pct
FROM comparison
ORDER BY experience_order;
