import os

def afficher_repertoire(chemin, niveau=0):
    """Afficher le contenu d'un repertoire / sous-repertoire"""

    if not os.path.exists(chemin):
        print(f"Erreur : Le chemin '{chemin}' n'existe pas")
        return
    
    if not os.path.isdir(chemin):
        print(f"Erreur : '{chemin}' n'est pas un répertoire")
        return