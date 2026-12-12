
import pandas as pd
import pytest

from src.analyze_job_market import validate_data


def valid_data():
    skills = pd.DataFrame({
        "skill": ["Python", "SQL"],
        "active_jobs": [200, 150],
        "share_of_tech_jobs_pct": [20.0, 15.0],
    })

    salaries = pd.DataFrame({
        "group_type": ["experience"],
        "group_name": ["0–1 years"],
        "stated_salaries": [47],
        "lower_quartile_lpa": [3.5],
        "median_lpa": [5.5],
        "upper_quartile_lpa": [9.0],
    })

    return skills, salaries


def test_valid_data():
    skills, salaries = valid_data()

    assert validate_data(skills, salaries) is True


def test_duplicate_skills():
    skills, salaries = valid_data()
    skills.loc[1, "skill"] = "Python"

    with pytest.raises(ValueError, match="Duplicate skill"):
        validate_data(skills, salaries)


def test_invalid_demand_percentage():
    skills, salaries = valid_data()
    skills.loc[0, "share_of_tech_jobs_pct"] = 150

    with pytest.raises(ValueError, match="Invalid skill demand"):
        validate_data(skills, salaries)


def test_invalid_salary_quartiles():
    skills, salaries = valid_data()
    salaries.loc[0, "median_lpa"] = 2

    with pytest.raises(ValueError, match="Lower quartile exceeds median"):
        validate_data(skills, salaries)


def test_missing_values():
    skills, salaries = valid_data()
    skills.loc[0, "skill"] = None

    with pytest.raises(ValueError, match="Missing values"):
        validate_data(skills, salaries)
