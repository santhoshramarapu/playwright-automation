from playwright.sync_api import APIRequestContext

from config.config import settings


class ReqResClient:
    def __init__(self, request_context: APIRequestContext):
        self.request = request_context
        self.base_url = settings.api_base_url

    def get_users(self, page: int = 2):
        return self.request.get(f"{self.base_url}/api/users?page={page}")

    def create_user(self, name: str, job: str):
        payload = {"name": name, "job": job}
        return self.request.post(f"{self.base_url}/api/users", data=payload)
