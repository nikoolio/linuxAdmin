import pytest


@pytest.fixture(autouse=True)
def set_test_flask_secret_key(monkeypatch):
    monkeypatch.setenv("FLASK_SECRET_KEY", "test-only-not-a-production-secret")
