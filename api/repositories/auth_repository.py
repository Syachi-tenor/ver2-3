from api.repositories.base_repository import BaseRepository
from api.core.config import settings

class AuthRepository(BaseRepository):
    def __init__(self):
        super().__init__(settings.USERS_JSON_PATH)

    def find_by_username(self, username: str) -> tuple[dict | None, int]:
        full_data = self._read_data()
        users = full_data.get("data", {})
        user = users.get(username)
        return user, full_data.get("_version", 1)

    def create_user(self, username: str, user_data: dict, current_version: int):
        full_data = self._read_data()
        full_data["data"][username] = user_data
        self._write_data(full_data, current_version)
