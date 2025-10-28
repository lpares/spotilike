import unittest

from sys import path
path.append('../classes')
from morceau import Morceau


class TestMorceau(unittest.TestCase):
    def setUp(self):
        self.morceau = Morceau(1, "Test Morceau", 180, 1)
        
    def test_initialization(self):
        self.assertEqual(self.morceau.id, 1)
        self.assertEqual(self.morceau.titre, "Test Morceau")
        self.assertEqual(self.morceau.duree, 180)
        self.assertEqual(self.morceau.id_album, 1)
        
    def test_to_dict(self):
        expected_dict = {
            "id": 1,
            "titre": "Test Morceau", 
            "duree": 180,
            "id_album": 1   
        }
        self.assertEqual(self.morceau.to_dict(), expected_dict)
        
if __name__ == '__main__':
    unittest.main()