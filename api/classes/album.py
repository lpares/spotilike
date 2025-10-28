from dataclasses import dataclass
from datetime import date

@dataclass
class Album:
    id: int
    title: str
    cover: str
    release_date: date
    artist_id: int

    def __init__(self, title: str, cover: str, release_date: date, artist_id: int):
        self.title = title
        self.cover = cover
        self.release_date = release_date
        self.artist_id = artist_id

    def to_dict(self):
        return {
            "title": self.title,
            "cover": self.cover,
            "release_date": self.release_date,
            "artist_id": self.artist_id
        }