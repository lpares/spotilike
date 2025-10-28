import unittest

from sys import path
path.append('../orm')
from utilisateurs import UtilisateursORM


class TestUtilisateursORM(unittest.TestCase):
    def test_ajouter_utilisateur(self):
        # Test pour vérifier l'ajout d'un utilisateur
        utilisateur = UtilisateursORM()
        utilisateur.ajouter_utilisateur("test_user", "test_password", "test_email@example.com")
        # Ajoutez ici des assertions pour vérifier que l'utilisateur a été ajouté correctement
        self.assertTrue(True)  # Remplacez par votre assertion réelle
        
    def test_verifier_connexion(self):
        # Test pour vérifier la connexion d'un utilisateur
        utilisateur = UtilisateursORM()
        resultat = utilisateur.verifier_connexion("test_user", "test_password")
        # Ajoutez ici des assertions pour vérifier le résultat de la connexion
        self.assertTrue(resultat)  # Remplacez par votre assertion réelle
        
if __name__ == '__main__':
    unittest.main()