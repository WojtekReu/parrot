from unittest.mock import AsyncMock, patch

import httpx
import pytest
from fastapi import FastAPI

from api.routes.v2.translation import router


app = FastAPI()
app.include_router(router, prefix="/api/v2")


@pytest.mark.asyncio
async def test_translate(monkeypatch):
    monkeypatch.setattr(
        "api.routes.v2.translation.settings.TRANSLATION_API_URL",
        "http://llama:8081/v1/chat/completions",
    )
    upstream = httpx.Response(
        200, json={"choices": [{"message": {"content": " Zgodził się. "}}]},
        request=httpx.Request("POST", "http://localhost"),
    )
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
        with patch("api.routes.v2.translation.httpx.AsyncClient") as model_client:
            post = model_client.return_value.__aenter__.return_value.post = AsyncMock(return_value=upstream)
            response = await client.post("/api/v2/translation/translate", json={
                "source_language": "English", "destination_language": "Polish", "phrase": "He agreed."
            })
    assert response.status_code == 200
    assert response.json() == {"translation": "Zgodził się."}
    post.assert_awaited_once_with(
        "http://llama:8081/v1/chat/completions",
        json={"messages": [{"role": "user", "content": (
            "Translate the following text from English into Polish. Reply with only the translation.\n\n"
            "Text:\nHe agreed."
        )}], "temperature": 0, "max_tokens": 200},
    )


@pytest.mark.asyncio
@pytest.mark.parametrize("upstream", [
    httpx.Response(500, request=httpx.Request("POST", "http://localhost")),
    httpx.Response(200, json={"choices": []}, request=httpx.Request("POST", "http://localhost")),
    httpx.ConnectError("connection failed"),
])
async def test_translate_upstream_failure(upstream):
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
        with patch("api.routes.v2.translation.httpx.AsyncClient") as model_client:
            post = model_client.return_value.__aenter__.return_value.post
            if isinstance(upstream, Exception):
                post.side_effect = upstream
            else:
                post.return_value = upstream
            response = await client.post("/api/v2/translation/translate", json={
                "source_language": "English", "destination_language": "Polish", "phrase": "Hello"
            })
    assert response.status_code == 502


@pytest.mark.asyncio
async def test_translate_requires_fields():
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/api/v2/translation/translate", json={"phrase": ""})
    assert response.status_code == 422