from src.users.domain.user import User
from src.users.domain.user_repository import UserRepository

class InMemoryListUserRepository(UserRepository):
    users = []

    def __init__(self, users=None):
        self.users = users or []

    def get_user_by_username(self, username) -> User:
        for user in self.users:
            if user.username == username:
                return user
        return None