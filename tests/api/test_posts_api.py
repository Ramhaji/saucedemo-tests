import allure
import pytest
from utils.api_client import ApiClient

BASE_API_URL = "http://127.0.0.1:8089"


@allure.feature("Posts API")
@allure.story("Получение поста по ID")
@pytest.mark.api
@pytest.mark.smoke
def test_get_post_by_id(api_session):
    client = ApiClient(api_session, BASE_API_URL)

    response = client.get("/posts/1")
    body = response.json()

    assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}"
    assert body.get("id") == 1
    assert isinstance(body.get("title"), str) and len(body["title"]) > 0


@allure.feature("Posts API")
@allure.story("Создание нового поста")
@pytest.mark.api
def test_create_post(api_session):
    client = ApiClient(api_session, BASE_API_URL)
    payload = {
        "title": "QA Automation Portfolio",
        "body": "Testing REST API with Pytest and Requests",
        "userId": 10
    }

    response = client.post("/posts", json_data=payload)
    body = response.json()

    assert response.status_code == 201, f"Ожидали 201, получили {response.status_code}"
    assert body.get("title") == payload["title"]
    assert body.get("userId") == payload["userId"]
    assert "id" in body


@allure.feature("Posts API")
@allure.story("Негативные проверки: бизнес-логика (404)")
@pytest.mark.api
@pytest.mark.parametrize("non_existent_id", [999999, 0, -1])
def test_get_non_existent_post_returns_404(api_session, non_existent_id):
    client = ApiClient(api_session, BASE_API_URL)

    response = client.get(f"/posts/{non_existent_id}")
    body = response.json()

    assert response.status_code == 404, (
        f"Для несуществующего id={non_existent_id} ожидали 404, получили {response.status_code}"
    )
    assert body.get("detail") == "Post not found"


@allure.feature("Posts API")
@allure.story("Негативные проверки: валидация типов (422)")
@pytest.mark.api
@pytest.mark.parametrize("invalid_type_id", ["abc", "true", "12.5"])
def test_get_post_invalid_type_returns_422(api_session, invalid_type_id):
    client = ApiClient(api_session, BASE_API_URL)

    response = client.get(f"/posts/{invalid_type_id}")
    body = response.json()

    assert response.status_code == 422, (
        f"Для невалидного типа id={invalid_type_id!r} ожидали 422, получили {response.status_code}"
    )
    assert "detail" in body
