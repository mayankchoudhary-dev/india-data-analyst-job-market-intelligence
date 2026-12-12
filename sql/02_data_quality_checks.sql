-- Record counts
SELECT 'jobs' AS table_name, COUNT(*) AS row_count FROM jobs
UNION ALL SELECT 'companies', COUNT(*) FROM companies
UNION ALL SELECT 'locations', COUNT(*) FROM locations
UNION ALL SELECT 'skills', COUNT(*) FROM skills
UNION ALL SELECT 'job_skills', COUNT(*) FROM job_skills;

-- Duplicate source identifiers (review; source may legitimately reuse IDs)
SELECT source, source_job_id, COUNT(*) AS occurrences
FROM jobs
WHERE source_job_id IS NOT NULL
GROUP BY source, source_job_id
HAVING COUNT(*) > 1;

-- Missingness in key fields
SELECT
    COUNT(*) AS total_jobs,
    COUNT(*) FILTER (WHERE company_id IS NULL) AS missing_company,
    COUNT(*) FILTER (WHERE location_id IS NULL) AS missing_location,
    COUNT(*) FILTER (WHERE posting_date IS NULL) AS missing_posting_date,
    COUNT(*) FILTER (WHERE salary_min IS NULL AND salary_max IS NULL) AS salary_not_disclosed
FROM jobs;

-- Invalid salary ranges
SELECT *
FROM jobs
WHERE salary_min < 0 OR salary_max < 0
   OR (salary_min IS NOT NULL AND salary_max IS NOT NULL AND salary_min > salary_max);

-- Orphaned skill relations (should return zero)
SELECT COUNT(*) AS invalid_skill_links
FROM job_skills js
LEFT JOIN jobs j ON j.job_id = js.job_id
LEFT JOIN skills s ON s.skill_id = js.skill_id
WHERE j.job_id IS NULL OR s.skill_id IS NULL;
