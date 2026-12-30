import asyncio

import httpx

from pitso_tel.main import app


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
