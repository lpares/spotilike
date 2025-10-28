from dataclasses import dataclass

@dataclass
class Song:
    id: int
    title: str
    duration: int
    artist_id: int
    genre_id: int
    album_id: int

    def __init__(self, title: str, duration: int, artist_id: int, genre_id: int, album_id: int):
        self.title = title
        self.duration = duration
        self.artist_id = artist_id
        self.genre_id = genre_id
        self.album_id = album_id

    def to_dict(self):
        return {
            "title": self.title,
            "duration": self.duration,
            "artist_id": self.artist_id,
            "genre_id": self.genre_id,
            "album_id": self.album_id
        }