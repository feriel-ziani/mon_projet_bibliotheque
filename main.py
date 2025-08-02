from bibliotheque import Bibliotheque

def menu():
    biblio = Bibliotheque()

    while True:
        print("\nMENU")
        print("1. Afficher tous les livres")
        print("2. Ajouter un livre")
        print("3. Supprimer un livre")
        print("4. Rechercher un livre")
        print("5. Marquer un livre comme lu")
        print("6. Afficher les livres lus")
        print("7. Afficher les livres non lus")
        print("8. Trier les livres")
        print("9. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            biblio.afficher_livres()
        elif choix == "2":
            titre = input("Titre : ")
            auteur = input("Auteur : ")
            annee = int(input("Année : "))
            biblio.ajouter_livre(titre, auteur, annee)
        elif choix == "3":
            id = int(input("ID du livre à supprimer : "))
            biblio.supprimer_livre(id)
        elif choix == "4":
            mot = input("Mot-clé (titre ou auteur) : ")
            biblio.rechercher(mot)
        elif choix == "5":
            id = int(input("ID du livre : "))
            note = int(input("Note (0 à 10) : "))
            commentaire = input("Commentaire : ")
            biblio.marquer_lu(id, note, commentaire)
        elif choix == "6":
            biblio.afficher_livres(lus=True)
        elif choix == "7":
            biblio.afficher_livres(lus=False)
        elif choix == "8":
            critere = input("Trier par (annee, auteur, note) : ")
            biblio.trier(critere)
            biblio.afficher_livres()
        elif choix == "9":
            biblio.sauvegarder()
            print("Sauvegarde effectuée. À bientôt.")
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    menu()
