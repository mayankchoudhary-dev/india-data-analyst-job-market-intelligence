-- =====================================================
-- DATA QUALITY CHECKS
-- Project: India Technology Job Market Intelligence
-- Source: Jobspiq aggregate datasets
-- =====================================================

-- 1. Record counts
SELECT 'skill_demand' AS table_name, COUNT(*) AS row_count
FROM skill_demand
UNION ALL
SELECT 'salary_benchmarks', COUNT(*)
FROM salary_benchmarks;


-- 2. Duplicate skill records
-- Expected: zero rows
SELECT skill, as_of, COUNT(*) AS occurrences
FROM skill_demand
GROUP BY skill, as_of
HAVING COUNT(*) > 1;


-- 3. Duplicate salary benchmark records
-- Expected: zero rows
SELECT group_type, group_name, as_of, COUNT(*) AS occurrences
FROM salary_benchmarks
GROUP BY group_type, group_name, as_of
HAVING COUNT(*) > 1;


-- 4. Invalid skill demand values
-- Expected: zero rows
SELECT *
FROM skill_demand
WHERE rank <= 0
   OR active_jobs < 0
   OR share_of_tech_jobs_pct < 0
   OR share_of_tech_jobs_pct > 100
   OR window_days <= 0
   OR TRIM(skill) = ''
   OR TRIM(page_url) = '';


-- 5. Invalid salary benchmark values
-- Expected: zero rows
SELECT *
FROM salary_benchmarks
WHERE stated_salaries <= 0
   OR lower_quartile_lpa < 0
   OR median_lpa < 0
   OR upper_quartile_lpa < 0
   OR lower_quartile_lpa > median_lpa
   OR median_lpa > upper_quartile_lpa
   OR window_days <= 0
   OR TRIM(group_type) = ''
   OR TRIM(group_name) = '';


-- 6. Skill demand snapshot consistency
SELECT
    COUNT(DISTINCT as_of) AS snapshot_dates,
    COUNT(DISTINCT window_days) AS observation_windows,
    COUNT(DISTINCT attribution) AS attribution_values
FROM skill_demand;


-- 7. Salary benchmark snapshot consistency
SELECT
    COUNT(DISTINCT as_of) AS snapshot_dates,
    COUNT(DISTINCT window_days) AS observation_windows,
    COUNT(DISTINCT attribution) AS attribution_values
FROM salary_benchmarks;


-- 8. Salary benchmarks with small sample sizes
-- Review observations below 50.
SELECT
    group_type,
    group_name,
    stated_salaries,
    CASE
        WHEN stated_salaries < 10 THEN 'Very small sample'
        WHEN stated_salaries < 30 THEN 'Small sample'
        WHEN stated_salaries < 50 THEN 'Limited sample'
        ELSE '50 or more observations'
    END AS sample_quality
FROM salary_benchmarks
WHERE stated_salaries < 50
ORDER BY stated_salaries;


-- 9. Check source attribution
SELECT DISTINCT attribution
FROM skill_demand
UNION
SELECT DISTINCT attribution
FROM salary_benchmarks;
