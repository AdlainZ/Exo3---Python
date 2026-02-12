def lecture_fichier(chemin):
    """Récupere le contenu d'un fichier dans un buffer
    le 'r' pour la lecture
    """

    try:
        with open(chemin, 'r', encoding='utf-8') as fichier:
            buffer = fichier.read()
        return buffer
    except FileNotFoundError:
        print(f"Erreur, le fichier '{chemin}' n existe pas")
    except Exception as erreur:
        print(f"Erreur lors de la lecture du fichier '{erreur}'")
        return None