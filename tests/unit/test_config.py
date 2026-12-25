import pytest
from pydantic import ValidationError

from site_audit.config import Settings

DATABASE_URL = "postgresql+asyncpg://user:password@localhost:5432/site_audit"


def test_reads_values_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", DATABASE_URL)
    monkeypatch.setenv("PAGESPEED_API_KEY", "not-a-real-key")

    settings = Settings(_env_file=None)

    assert str(settings.database_url) == DATABASE_URL
    assert settings.pagespeed_api_key is not None
    assert settings.pagespeed_api_key.get_secret_value() == "not-a-real-key"


def test_api_key_is_hidden_when_printed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", DATABASE_URL)
    monkeypatch.setenv("PAGESPEED_API_KEY", "not-a-real-key")

    settings = Settings(_env_file=None)

    assert "not-a-real-key" not in repr(settings)


def test_rejects_missing_database_url(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_rejects_non_postgres_database_url(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", "mysql://user:password@localhost/site_audit")

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_rejects_invalid_log_level(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", DATABASE_URL)
    monkeypatch.setenv("LOG_LEVEL", "VERBOSE")

    with pytest.raises(ValidationError, match="log_level"):
        Settings(_env_file=None)
