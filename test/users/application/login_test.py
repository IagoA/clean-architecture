from unittest import TestCase

from src.users.application.login import LoginService


class LoginTest(TestCase):
    def test_login_success(self):
        username = "test_user"
        password = "test_password"
        result = LoginService().login(username, password)
        self.assertIsNotNone(result)