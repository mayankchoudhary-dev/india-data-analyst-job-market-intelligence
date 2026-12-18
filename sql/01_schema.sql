-- India Technology Job Market Intelligence
-- Canonical schema for Jobspiq aggregate datasets.
-- Existing records are preserved by CREATE TABLE IF NOT EXISTS.

CREATE TABLE IF NOT EXISTS skill_demand (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    rank INTEGER NOT NULL CHECK (rank > 0),
    skill TEXT NOT NULL CHECK (length(trim(skill)) > 0),
    active_jobs INTEGER NOT NULL CHECK (active_jobs >= 0),
    share_of_tech_jobs_pct NUMERIC NOT NULL
        CHECK (share_of_tech_jobs_pct BETWEEN 0 AND 100),
    page_url TEXT NOT NULL,
    as_of DATE NOT NULL,
    window_days INTEGER NOT NULL CHECK (window_days > 0),
    attribution TEXT NOT NULL,
    CONSTRAINT skill_demand_skill_as_of_key UNIQUE (skill, as_of)
);

CREATE TABLE IF NOT EXISTS salary_benchmarks (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    group_type TEXT NOT NULL,
    group_name TEXT NOT NULL,
    stated_salaries INTEGER NOT NULL CHECK (stated_salaries > 0),
    lower_quartile_lpa NUMERIC NOT NULL CHECK (lower_quartile_lpa >= 0),
    median_lpa NUMERIC NOT NULL CHECK (median_lpa >= 0),
    upper_quartile_lpa NUMERIC NOT NULL CHECK (upper_quartile_lpa >= 0),
    as_of DATE NOT NULL,
    window_days INTEGER NOT NULL CHECK (window_days > 0),
    attribution TEXT NOT NULL,
    CONSTRAINT salary_benchmarks_group_names_not_blank
        CHECK (
            length(trim(group_type)) > 0
            AND length(trim(group_name)) > 0
        ),
    CONSTRAINT salary_benchmarks_quartile_order
        CHECK (
            lower_quartile_lpa <= median_lpa
            AND median_lpa <= upper_quartile_lpa
        ),
    CONSTRAINT salary_benchmarks_group_type_group_name_as_of_key
        UNIQUE (group_type, group_name, as_of)
);
