from sys import path
path.append('classes')
from base import SQLORM
from artist import Artist

class ArtistsORM(SQLORM):
    TABLE_NAME = "artists"
    
    def __init__(self, conn):
        super().__init__(conn, self.TABLE_NAME)