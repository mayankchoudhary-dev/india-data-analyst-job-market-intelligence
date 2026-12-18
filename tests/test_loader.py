import pandas as pd
import pytest

from src.load_jobspiq_data import (
    SKILL_COLUMNS,
    SALARY_COLUMNS,
    build_records,
    load_source_data,
    validate_columns,
)


def test_real_source_files_load_and_validate():
    skills, salaries = load_source_data()
    assert len(skills) == 76
    assert len(salaries) == 25
    assert skills["as_of"].nunique() == 1
    assert salaries["as_of"].nunique() == 1


def test_missing_required_column_is_rejected():
    frame = pd.DataFrame({"skill": ["Python"]})
    with pytest.raises(ValueError, match="missing required columns"):
        validate_columns(frame, SKILL_COLUMNS, "skills.csv")


def test_empty_source_is_rejected():
    frame = pd.DataFrame(columns=list(SALARY_COLUMNS))
    with pytest.raises(ValueError, match="contains no records"):
        validate_columns(frame, SALARY_COLUMNS, "salary.csv")


def test_fractional_count_is_not_silently_truncated():
    skills = pd.DataFrame({
        "rank": [1.5],
        "skill": ["Python"],
        "active_jobs": [100],
        "share_of_tech_jobs_pct": [20.0],
        "page_url": ["https://example.com"],
        "as_of": [pd.Timestamp("2026-10-18").date()],
        "window_days": [30],
        "attribution": ["source"],
    })
    salaries = pd.DataFrame({
        "group_type": ["experience"],
        "group": ["0-1 years"],
        "stated_salaries": [10],
        "lower_quartile_lpa": [3.0],
        "median_lpa": [5.0],
        "upper_quartile_lpa": [8.0],
        "as_of": [pd.Timestamp("2026-10-18").date()],
        "window_days": [90],
        "attribution": ["source"],
    })

    with pytest.raises(ValueError, match="whole numbers"):
        build_records(skills, salaries)


def test_zero_salary_sample_count_is_rejected(monkeypatch):
    import src.load_jobspiq_data as loader

    skills, salaries = loader.load_source_data()
    salaries.loc[0, "stated_salaries"] = 0

    monkeypatch.setattr(loader.pd, "read_csv", lambda path: (
        skills.copy() if "skills" in str(path) else salaries.copy()
    ))

    with pytest.raises(ValueError, match="greater than zero"):
        loader.load_source_data()
