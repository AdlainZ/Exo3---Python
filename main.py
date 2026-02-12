from lecture_fichier import lecture_fichier

#1 : Récuperer le contenu d'un fichier dans un buffer

if __name__ == "__/lecture_fichier.py__":
    chemin = input("Entrez le chemin du fichier à lire :")

    contenu = lecture_fichier(chemin)

    if contenu:
        print(contenu)