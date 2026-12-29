class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display(self):
        return f"{self.name} - {self.email}"


def create_user(name, email):
    return User(name, email)
