import unittest

from sys import path
path.append('../classes')
from genre import Genre

class TestGenre(unittest.TestCase):
    def setUp(self):
        self.genre = Genre(1, "Test Genre", "Test Description")
        
    def test_initialization(self):
        self.assertEqual(self.genre.id, 1)
        self.assertEqual(self.genre.titre, "Test Genre")
        self.assertEqual(self.genre.description, "Test Description")
        
    def test_to_dict(self):
        expected_dict = {
            "id": 1, 
            "titre": "Test Genre", 
            "description": "Test Description"    
        }
        self.assertEqual(self.genre.to_dict(), expected_dict)
        
if __name__ == '__main__':
    unittest.main()