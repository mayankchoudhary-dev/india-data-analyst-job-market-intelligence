
from src.analyze_job_market import build_database_url


def test_database_url_uses_postgresql():
    url = build_database_url()

    assert url.drivername == "postgresql+psycopg"


def test_database_url_contains_database_name():
    url = build_database_url()

    assert url.database == "india_job_market"


def test_database_url_preserves_password():
    url = build_database_url()

    assert url.password is not None
