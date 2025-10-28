from sys import path
path.append('../classes')
from base import SQLORM
from song import Song

class SongsORM(SQLORM):
    TABLE_NAME = "songs"

    def __init__(self, conn):
        super().__init__(conn, self.TABLE_NAME)
        
    async def get_all_from_album(self, id_album: int) -> list:
        return await super().select_data(f"album_id = {id_album}")

    async def get_all_from_artist(self, id_artist: int) -> list:
        return await super().select_data(f"artist_id = {id_artist}")