from httpx import ASGITransport, AsyncClient
import pytest

from my_project.main import app_main


@pytest.mark.anyio
async def test_read_main():
    async with AsyncClient(
        transport=ASGITransport(app=app_main), base_url="http://test"
    ) as async_client:
        response = await async_client.get("/")
    assert response.status_code == 200
    assert response.json() == "Welcome to my app!"


@pytest.mark.anyio
async def test_post_db():
    data_chat = {"title": "testing_chat4"}
    async with AsyncClient(
        transport=ASGITransport(app=app_main), base_url="http://test"
    ) as async_client:
        response = await async_client.post("/chats/", json=data_chat)
        assert response.status_code == 201
        result_delete = await async_client.delete(f"/chats/{response.json()["id"]}")
        assert result_delete.status_code == 204

        response = await async_client.get("/chats/1")
        assert response.status_code == 200
        result_data = response.json()
        assert "id" in result_data
        assert "list_message" in result_data
        assert "title" in result_data
        assert "created_at" in result_data

        assert isinstance(result_data["id"], int)
        assert isinstance(result_data["list_message"], list)
        assert isinstance(result_data["title"], str)
        assert isinstance(result_data["created_at"], str)
