from dataclasses import dataclass

@dataclass
class User:
    id: int
    name: str
    password: str
    email: str
    is_admin: bool

    def __init__(self, name: str, password: str, email: str, is_admin: bool):
        self.name = name
        self.password = password
        self.email = email
        self.is_admin = is_admin
        self.token = ""  # Initialiser le token comme chaîne vide

    def to_dict(self):
        return {
            "name": self.name,
            "password": self.password,
            "email": self.email,
            "is_admin": self.is_admin,
        }