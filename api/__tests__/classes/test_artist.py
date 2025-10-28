import unittest

from sys import path
path.append('../classes')
from artiste import Artiste

class TestArtiste(unittest.TestCase):
    def setUp(self):
        self.artiste = Artiste(1, "Test Artiste", "Test Avatar", "Test Bio")
        
    def test_initialization(self):
        self.assertEqual(self.artiste.nom, "Test Artiste")
        self.assertEqual(self.artiste.avatar, "Test Avatar")
        self.assertEqual(self.artiste.bio, "Test Bio")

    def test_to_dict(self):
        expected_dict = {
            "id": 1,
            "nom": "Test Artiste",
            "avatar": "Test Avatar",
            "bio": "Test Bio"
        }
        self.assertEqual(self.artiste.to_dict(), expected_dict)