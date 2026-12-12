import pandas as pd
from src.cleaning.clean_data import normalize_work_mode, normalize_salary_period

def test_work_mode_normalization():
    assert normalize_work_mode("Fully remote") == "Remote"
    assert normalize_work_mode("Hybrid working") == "Hybrid"
    assert normalize_work_mode("Office based") == "On-site"
    assert normalize_work_mode(None) is None

def test_monthly_inr_salary_annualization():
    row = pd.Series({
        "salary_min": 25000.0, "salary_max": 40000.0,
        "salary_currency": "INR", "salary_period": "monthly"
    })
    lo, hi, period = normalize_salary_period(row)
    assert lo == 300000.0
    assert hi == 480000.0
    assert period == "year"
