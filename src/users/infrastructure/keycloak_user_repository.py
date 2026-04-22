from src.users.domain.user import User
from src.users.domain.user_repository import UserRepository

class KeycloakUserRepository(UserRepository):

    def get_user_by_username(self, username) -> User:
        raise NotImplementedError("This method should be implemented to fetch user from Keycloak")