import unittest

from sys import path
path.append('../classes')
from album import Album
from morceau import Morceau

print(path)


class TestAlbum(unittest.TestCase):
    def setUp(self):
        self.album = Album(1, "Test Album", "Test Artist", 2023)
        self.morceau = Morceau(1, "Test Morceau", 180, 1)
        self.album.add_morceau(self.morceau)
        
    def test_to_dict(self):
        result = self.album.to_dict()
        self.assertIsInstance(result, dict)
        self.assertEqual(result["id"], 1)
        self.assertEqual(result["titre"], "Test Album")
        self.assertEqual(result["id_artiste"], "Test Artist")
        self.assertEqual(result["date_sortie"], 2023)
        self.assertEqual(result["morceaux"], [self.morceau.to_dict()])
        
    def test_add_morceau(self):
        self.assertEqual(len(self.album.morceaux), 1)
        self.assertEqual(self.album.morceaux[0], self.morceau)
        
    def test_remove_morceau(self):
        self.album.remove_morceau(1)
        self.assertEqual(len(self.album.morceaux), 0)
        
if __name__ == '__main__':
    unittest.main()