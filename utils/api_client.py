import allure
import requests


class ApiClient:
    def __init__(self, session: requests.Session, base_url: str):
        self.session = session
        self.base_url = base_url

    @allure.step("GET запрос к {endpoint}")
    def get(self, endpoint: str, params: dict = None):
        return self.session.get(f"{self.base_url}{endpoint}", params=params, timeout=10 )

    @allure.step("POST запрос к {endpoint}")
    def post(self, endpoint: str, json_data: dict = None):
        return self.session.post(f"{self.base_url}{endpoint}", json=json_data, timeout=10)
