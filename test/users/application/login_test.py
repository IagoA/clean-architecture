import pytest

from src.users.application.login import LoginService
from src.users.domain.user import User
from src.users.infrastructure.inmemory_list_user_repository import InMemoryListUserRepository

@pytest.fixture
def inmemory_user_repository():
    return InMemoryListUserRepository(users=[
        User(username="test_user", password="test_password", department="test_department")
    ])


def test_login_success(inmemory_user_repository):
    username = "test_user"
    password = "test_password"
    result = LoginService(user_repository=inmemory_user_repository).login(username, password)
    assert result is not None


def test_login_failure(inmemory_user_repository):
    username = "test_user"
    password = "wrong_password"
    result = LoginService(user_repository=inmemory_user_repository).login(username, password)
    assert result is None

def test_login_user_not_found(inmemory_user_repository):
    username = "non_existent_user"
    password = "any_password"
    result = LoginService(user_repository=inmemory_user_repository).login(username, password)
    assert result is None
