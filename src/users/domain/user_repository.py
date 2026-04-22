from typing import Protocol, runtime_checkable

from src.users.domain.user import User

@runtime_checkable
class UserRepository(Protocol):
    def get_user_by_username(self, username) -> User:
        pass
