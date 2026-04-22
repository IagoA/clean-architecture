
from typing import Optional

from src.users.domain.user import User
from src.users.domain.user_repository import UserRepository


class LoginService:
    user_repository: UserRepository

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def login(self, username, password) -> Optional[User]:
        user = self.user_repository.get_user_by_username(username)
        if user and user.login(password):
            return user
        return None
