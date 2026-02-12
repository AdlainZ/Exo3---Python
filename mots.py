from lecture_fichier import lecture_fichier

def mots(chemin):
    """Récupere tous les mots d'un fichier"""

    try:
        fichier = open(chemin, 'r', encoding='utf-8')

        contenu = fichier.read()

        mots = contenu.split()

        fichier.close()

        return mots
    
    except FileNotFoundError:
        print(f"Erreur le fichier '{chemin}' n existe pas")
        return None
    except Exception as erreur:
        print(f"Erreur lors de la lecture de {erreur}")
        return None