from lecture_fichier import lecture_fichier
from mots import mots
from renommer_fichier import renommer_fichier

#1 : Récuperer le contenu d'un fichier dans un buffer
#chemin = input("Entrez le chemin du fichier à lire :")
#contenu = lecture_fichier(chemin)

#if contenu:
#    print(contenu)

#2 : Récuperer les mots d'un fichier

#chemin = input("Entrez le chemin du fichier :")
#les_mots = mots(chemin)

#if les_mots:
#    print(f"Nombre de mots : {len(les_mots)}")
#    print(f"\nLes mots : {les_mots}")

#3 : Rename le fichier :

nom = input("Entrez le chemin du fichier à modifier : ")
nouveau_nom = input("Entrez le nouveau nom à appliquer : ")
renommage = renommer_fichier(nom, nouveau_nom)

if renommage:
    print("C'est good !")
else:
    print("OuinnOuinn ça n'a pas renommer !")