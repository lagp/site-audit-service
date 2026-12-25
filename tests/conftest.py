from collections.abc import Iterator

import pytest

from site_audit.config import get_settings


@pytest.fixture(autouse=True)
def test_environment(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Give every test a known configuration. Environment variables win over .env."""
    monkeypatch.setenv("DATABASE_URL", "postgresql+asyncpg://test:test@localhost:5432/test")
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()
