from sys import path
path.append('classes')
from base import SQLORM
from album import Album
from song import Song

class AlbumsORM(SQLORM):
    TABLE_NAME = "albums"

    def __init__(self, conn):
        super().__init__(conn, self.TABLE_NAME)

    async def get_song(self, id_album: int) -> list:
        return await super().select_data(f"id = {id_album}", "song")