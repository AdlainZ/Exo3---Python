from lecture_fichier import lecture_fichier
from mots import mots
import os

def renommer_fichier(nom, nouveau_nom):
    """Renommer un fichier"""

    try:
        if not os.path.exists(nom):
            print(f"Erreur le fichier '{nom}' n existe pas")
            return False
        
        if os.path.exists(nouveau_nom):
            print(f"Erruer le fichier '{nouveau_nom}' existe déjà")
            return False
        
        os.rename(nom, nouveau_nom)

        print(f"Fichier correctement renommé ! '{nom}', '{nouveau_nom}'")
        return True
    
    except Exception as erreur:
        print(f"Erreur lors du rename '{erreur}'")
        return False