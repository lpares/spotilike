import unittest

from sys import path
path.append('../classes')


from utilisateur import Utilisateur

class TestUtilisateur(unittest.TestCase):
    def setUp(self):
        self.utilisateur = Utilisateur(1, "Test User", "test@example.com", "password123")  # Ajout du mot de passe
        
    def test_initialization(self):
        self.assertEqual(self.utilisateur.id, 1)
        self.assertEqual(self.utilisateur.nom, "Test User")  # Correction de l'attribut nom
        self.assertEqual(self.utilisateur.email, "test@example.com")  # Correction de l'attribut email
        self.assertEqual(self.utilisateur.mot_de_passe, "password123")  # Vérification du mot de passe
        
    def test_to_dict(self):
        expected_dict = {
            "id": 1,
            "nom": "Test User",  # Correction de l'attribut nom
            "email": "test@example.com",  # Correction de l'attribut email
            "mot_de_passe": "password123"  # Ajout du mot de passe dans le dictionnaire
            
        }
        self.assertEqual(self.utilisateur.to_dict(), expected_dict)
        
if __name__ == '__main__':
    unittest.main()