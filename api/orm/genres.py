from base import SQLORM

from sys import path
path.append('classes')
from genre import Genre
from album import Album
from song import Song

class GenresORM(SQLORM):
    TABLE_NAME = "genres"

    def __init__(self, conn):
        super().__init__(conn, self.TABLE_NAME)