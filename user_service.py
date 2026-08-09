import re

class UserService:

    def __init__(self):
        self.users = []

    def add_user(self, username, email: str):
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            raise ValueError("Invalid email address")
        user = {
            "username": username,
            "email": email
        }
        self.users.append(user)
        return user

    def find_user(self, username):
        for user in self.users:
            if user["username"] == username:
                return user
        return None

    def delete_user(self, username):
        user = self.find_user(username)

        if user:
            self.users.remove(user)
            return True

        return False
