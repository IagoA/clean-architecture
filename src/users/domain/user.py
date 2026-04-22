class User:
    username: str
    password: str
    department: str

    def __init__(self, username, password, department):
        self.username = username
        self.password = password
        self.department = department

    def login(self, password):
        return self.password == password
