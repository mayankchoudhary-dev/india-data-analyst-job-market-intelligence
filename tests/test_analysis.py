
import pandas as pd
import pytest

from src.analyze_job_market import (
    calculate_salary_spread,
    calculate_salary_change,
    rank_skills,
)


def test_salary_spread():
    assert calculate_salary_spread(10, 25) == 15


def test_salary_change():
    difference, percentage = calculate_salary_change(15, 10)

    assert difference == 5
    assert percentage == 50


def test_salary_change_with_zero_previous_salary():
    with pytest.raises(ValueError):
        calculate_salary_change(15, 0)


def test_skill_ranking():
    skills = pd.DataFrame({
        "skill": ["SQL", "Python", "AWS"],
        "active_jobs": [100, 200, 150],
    })

    result = rank_skills(skills)

    assert result.iloc[0]["skill"] == "Python"
    assert result.iloc[0]["demand_rank"] == 1
    assert result.iloc[1]["skill"] == "AWS"
