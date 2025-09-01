import pytest
from httpx import AsyncClient
from fastapi import status

from app.main import app

@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        resp = await ac.get("/health")
    assert resp.status_code == status.HTTP_200_OK
    assert resp.json() == {"status": "ok"}

@pytest.mark.asyncio
async def test_root():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        resp = await ac.get("/")
    assert resp.status_code == status.HTTP_200_OK
    assert resp.json()["message"].startswith("Welcome")

@pytest.mark.asyncio
async def test_echo():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        resp = await ac.post("/echo", json={"message": "hello"})
    assert resp.status_code == status.HTTP_200_OK
    assert resp.json() == {"echo": "hello"}
