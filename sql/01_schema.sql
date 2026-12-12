CREATE TABLE IF NOT EXISTS companies (
    company_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    company_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS locations (
    location_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    city TEXT,
    state TEXT,
    country TEXT,
    UNIQUE NULLS NOT DISTINCT (city, state, country)
);

CREATE TABLE IF NOT EXISTS skills (
    skill_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    skill_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS jobs (
    job_id BIGINT PRIMARY KEY,
    source_job_id TEXT,
    company_id BIGINT REFERENCES companies(company_id),
    location_id BIGINT REFERENCES locations(location_id),
    job_title TEXT NOT NULL,
    salary_min NUMERIC(14,2),
    salary_max NUMERIC(14,2),
    salary_currency TEXT,
    salary_period TEXT,
    experience_min NUMERIC(5,2),
    experience_max NUMERIC(5,2),
    employment_type TEXT,
    work_mode TEXT,
    education TEXT,
    job_description TEXT,
    posting_date DATE,
    application_url TEXT,
    source TEXT,
    collected_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS job_skills (
    job_id BIGINT NOT NULL REFERENCES jobs(job_id) ON DELETE CASCADE,
    skill_id BIGINT NOT NULL REFERENCES skills(skill_id),
    PRIMARY KEY (job_id, skill_id)
);

CREATE INDEX IF NOT EXISTS idx_jobs_posting_date ON jobs(posting_date);
CREATE INDEX IF NOT EXISTS idx_jobs_location_id ON jobs(location_id);
CREATE INDEX IF NOT EXISTS idx_jobs_company_id ON jobs(company_id);
CREATE INDEX IF NOT EXISTS idx_jobs_salary ON jobs(salary_min, salary_max);
CREATE INDEX IF NOT EXISTS idx_job_skills_skill_id ON job_skills(skill_id);
