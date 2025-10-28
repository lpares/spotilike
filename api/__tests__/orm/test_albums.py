import unittest
from sys import path
path.append('../orm')
from albums import AlbumsORM

class TestAlbumsORM(unittest.TestCase):
    def setUp(self):
        self.orm = AlbumsORM()
        self.test_album = Album(id=1, title="Test Album", artist="Test Artist", year=2023)
        self.test_morceau = Morceau(id=1, title="Test Morceau", duration=180, album_id=1)

    def test_get_all(self):
        result = self.orm.get_all()
        self.assertIsInstance(result, dict)

    def test_get(self):
        result = self.orm.get(1)
        self.assertIsInstance(result, Album)

    def test_get_morceaux(self):
        result = self.orm.get_morceaux(1)
        self.assertIsInstance(result, list)
        for morceau in result:
            self.assertIsInstance(morceau, Morceau)

    def test_insert(self):
        result = self.orm.insert(self.test_album)
        self.assertIsInstance(result, int)

    def test_update(self):
        result = self.orm.update(1, {"title": "Updated Album"})
        self.assertIsInstance(result, int)

    def test_delete(self):
        result = self.orm.delete(1)
        self.assertIsInstance(result, int)

    def test_empty(self):
        result = self.orm.empty()
        self.assertIsInstance(result, int)