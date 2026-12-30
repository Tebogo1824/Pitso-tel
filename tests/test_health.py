import asyncio

import httpx

from app.core.config import Settings
from app.main import app


async def _get_health_response() -> httpx.Response:
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://testserver",
    ) as client:
        return await client.get("/health")


def test_health_endpoint_returns_ok() -> None:
    response = asyncio.run(_get_health_response())

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_settings_read_environment_variables(monkeypatch) -> None:
    monkeypatch.setenv("PITSO_TEL_APP_NAME", "Test API")
    monkeypatch.setenv("PITSO_TEL_ENVIRONMENT", "testing")

    settings = Settings()

    assert settings.app_name == "Test API"
    assert settings.environment == "testing"
