-- 1. Market overview
SELECT COUNT(*) AS total_postings,
       COUNT(DISTINCT company_id) AS unique_companies,
       COUNT(DISTINCT location_id) AS locations_covered,
       COUNT(*) FILTER (WHERE salary_min IS NOT NULL OR salary_max IS NOT NULL) AS salary_disclosed
FROM jobs;

-- 2. Job postings by city
SELECT l.city, l.state, COUNT(*) AS job_postings
FROM jobs j JOIN locations l USING (location_id)
GROUP BY l.city, l.state
ORDER BY job_postings DESC;

-- 3. Most active hiring companies
SELECT c.company_name, COUNT(*) AS job_postings
FROM jobs j JOIN companies c USING (company_id)
GROUP BY c.company_name
ORDER BY job_postings DESC
LIMIT 20;

-- 4. Work mode distribution
SELECT COALESCE(work_mode, 'Unknown') AS work_mode, COUNT(*) AS postings
FROM jobs
GROUP BY 1 ORDER BY postings DESC;

-- 5. Employment type distribution
SELECT COALESCE(employment_type, 'Unknown') AS employment_type, COUNT(*) AS postings
FROM jobs GROUP BY 1 ORDER BY postings DESC;

-- 6. Salary summary: only compare matching currency and pay period
SELECT salary_currency, salary_period,
       COUNT(*) AS records,
       ROUND(AVG(salary_min), 2) AS avg_min_salary,
       ROUND(AVG(salary_max), 2) AS avg_max_salary,
       ROUND(
           AVG((salary_min + salary_max) / 2.0)
               FILTER (WHERE salary_min IS NOT NULL AND salary_max IS NOT NULL),
           2
       ) AS avg_range_midpoint
FROM jobs
WHERE salary_min IS NOT NULL OR salary_max IS NOT NULL
GROUP BY salary_currency, salary_period
ORDER BY records DESC;

-- 7. Top demanded skills
SELECT s.skill_name, COUNT(DISTINCT js.job_id) AS jobs_requiring_skill
FROM job_skills js JOIN skills s USING (skill_id)
GROUP BY s.skill_name
ORDER BY jobs_requiring_skill DESC
LIMIT 25;

-- 8. Jobs requiring both SQL and Python (adjust labels to the normalized dictionary)
SELECT COUNT(DISTINCT j.job_id) AS jobs_requiring_both
FROM jobs j
WHERE EXISTS (
    SELECT 1 FROM job_skills js JOIN skills s USING (skill_id)
    WHERE js.job_id = j.job_id AND s.skill_name = 'sql'
)
AND EXISTS (
    SELECT 1 FROM job_skills js JOIN skills s USING (skill_id)
    WHERE js.job_id = j.job_id AND s.skill_name = 'python'
);

-- 9. Experience bands
SELECT CASE
    WHEN experience_min IS NULL AND experience_max IS NULL THEN 'Not specified'
    WHEN COALESCE(experience_max, experience_min) <= 1 THEN '0–1 years'
    WHEN COALESCE(experience_min, 0) < 3 AND COALESCE(experience_max, 3) <= 3 THEN '1–3 years'
    WHEN COALESCE(experience_min, 0) < 5 AND COALESCE(experience_max, 5) <= 5 THEN '3–5 years'
    ELSE '5+ years / mixed'
END AS experience_band,
COUNT(*) AS postings
FROM jobs
GROUP BY 1 ORDER BY postings DESC;

-- 10. Monthly posting trend
SELECT DATE_TRUNC('month', posting_date)::date AS posting_month,
       COUNT(*) AS postings
FROM jobs
WHERE posting_date IS NOT NULL
GROUP BY 1 ORDER BY 1;

-- 11. Salary by experience band (same currency and period required)
SELECT
    CASE
        WHEN experience_min < 1 THEN 'Under 1 year'
        WHEN experience_min < 3 THEN '1–2 years'
        WHEN experience_min < 5 THEN '3–4 years'
        ELSE '5+ years'
    END AS experience_band,
    salary_currency, salary_period,
    COUNT(*) AS records,
    ROUND(AVG((salary_min + salary_max) / 2.0), 2) AS avg_midpoint
FROM jobs
WHERE salary_min IS NOT NULL AND salary_max IS NOT NULL
GROUP BY 1, 2, 3
ORDER BY records DESC;

-- 12. City ranking within each state
WITH city_counts AS (
    SELECT l.state, l.city, COUNT(*) AS postings
    FROM jobs j JOIN locations l USING (location_id)
    GROUP BY l.state, l.city
)
SELECT state, city, postings,
       DENSE_RANK() OVER (PARTITION BY state ORDER BY postings DESC) AS city_rank
FROM city_counts
ORDER BY state, city_rank;

-- 13. Remote share by city
SELECT l.city,
       COUNT(*) AS total_postings,
       COUNT(*) FILTER (WHERE j.work_mode = 'Remote') AS remote_postings,
       ROUND(100.0 * COUNT(*) FILTER (WHERE j.work_mode = 'Remote')
             / NULLIF(COUNT(*), 0), 2) AS remote_pct
FROM jobs j JOIN locations l USING (location_id)
GROUP BY l.city
HAVING COUNT(*) >= 5
ORDER BY remote_pct DESC;

-- 14. Top skills by work mode
SELECT COALESCE(j.work_mode, 'Unknown') AS work_mode,
       s.skill_name,
       COUNT(DISTINCT j.job_id) AS postings
FROM jobs j
JOIN job_skills js USING (job_id)
JOIN skills s USING (skill_id)
GROUP BY 1, 2
ORDER BY 1, postings DESC;

-- 15. Salary by work mode, separated by currency and period
SELECT work_mode, salary_currency, salary_period,
       COUNT(*) AS records,
       ROUND(AVG((salary_min + salary_max) / 2.0), 2) AS avg_midpoint
FROM jobs
WHERE salary_min IS NOT NULL AND salary_max IS NOT NULL
GROUP BY work_mode, salary_currency, salary_period
ORDER BY records DESC;
