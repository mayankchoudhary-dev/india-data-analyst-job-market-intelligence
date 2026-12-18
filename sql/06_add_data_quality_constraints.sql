-- Add missing data-quality constraints to existing tables.
-- Safe to rerun: constraints are checked by name before creation.
-- Existing tables, rows, primary keys and unique constraints are preserved.

BEGIN;

DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conname = 'skill_demand_share_pct_range'
          AND conrelid = 'skill_demand'::regclass
    ) THEN
        ALTER TABLE skill_demand
        ADD CONSTRAINT skill_demand_share_pct_range
        CHECK (share_of_tech_jobs_pct BETWEEN 0 AND 100);
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conname = 'skill_demand_window_days_positive'
          AND conrelid = 'skill_demand'::regclass
    ) THEN
        ALTER TABLE skill_demand
        ADD CONSTRAINT skill_demand_window_days_positive
        CHECK (window_days > 0);
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conname = 'skill_demand_skill_not_blank'
          AND conrelid = 'skill_demand'::regclass
    ) THEN
        ALTER TABLE skill_demand
        ADD CONSTRAINT skill_demand_skill_not_blank
        CHECK (length(trim(skill)) > 0);
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conname = 'salary_benchmarks_samples_positive'
          AND conrelid = 'salary_benchmarks'::regclass
    ) THEN
        ALTER TABLE salary_benchmarks
        ADD CONSTRAINT salary_benchmarks_samples_positive
        CHECK (stated_salaries > 0);
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conname = 'salary_benchmarks_quartiles_nonnegative'
          AND conrelid = 'salary_benchmarks'::regclass
    ) THEN
        ALTER TABLE salary_benchmarks
        ADD CONSTRAINT salary_benchmarks_quartiles_nonnegative
        CHECK (
            lower_quartile_lpa >= 0
            AND median_lpa >= 0
            AND upper_quartile_lpa >= 0
        );
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conname = 'salary_benchmarks_window_days_positive'
          AND conrelid = 'salary_benchmarks'::regclass
    ) THEN
        ALTER TABLE salary_benchmarks
        ADD CONSTRAINT salary_benchmarks_window_days_positive
        CHECK (window_days > 0);
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conname = 'salary_benchmarks_group_names_not_blank'
          AND conrelid = 'salary_benchmarks'::regclass
    ) THEN
        ALTER TABLE salary_benchmarks
        ADD CONSTRAINT salary_benchmarks_group_names_not_blank
        CHECK (
            length(trim(group_type)) > 0
            AND length(trim(group_name)) > 0
        );
    END IF;
END
$$;

COMMIT;
