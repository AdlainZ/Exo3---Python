import os

def trouver_extension(repertoire, extension):
    """Trouver les fichiers via extension"""

    if not os.path.exists(repertoire):
        print(f"Erreur, le répertoire '{repertoire}' n'existe pas !")
        return None
    
    if not os.path.isdir(repertoire):
        print(f"Erreur, '{repertoire}' n'est pas un repertoire, il s'agit d'un fichier.")
        return None

    fichiers = []

    if not extension.startswith('.'):
        extension = '.' + extension

        for fichier in os.listdir(repertoire):
            if fichier.endswith(extension):
                fichiers.append(fichier)
        
        return fichiers