
from typing import Optional

from src.users.domain.user import User


class LoginService:
    def login(self, username, password) -> Optional[User]:
        raise NotImplementedError("This method should be implemented")