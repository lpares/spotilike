from dataclasses import dataclass

@dataclass
class Artist:
    id: int
    name: str
    avatar: str
    bio: str

    def __init__(self, name: str, avatar: str, bio: str):
        self.name = name
        self.avatar = avatar
        self.bio = bio

    def to_dict(self):
        return {
            "name": self.name,
            "avatar": self.avatar,
            "bio": self.bio
        }