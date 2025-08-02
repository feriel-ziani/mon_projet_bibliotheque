import json
from livre import Livre

class Bibliotheque:
    def __init__(self, fichier="bibliotheque.json"):
        self.fichier = fichier
        self.livres = []
        self.charger()

    def charger(self):
        try:
            with open(self.fichier, "r", encoding="utf-8") as f:
                donnees = json.load(f)
                for d in donnees:
                    livre = Livre(**d)
                    self.livres.append(livre)
        except FileNotFoundError:
            pass

    def sauvegarder(self):
        with open(self.fichier, "w", encoding="utf-8") as f:
            json.dump([vars(l) for l in self.livres], f, indent=2, ensure_ascii=False)

    def generer_id(self):
        return max([livre.id for livre in self.livres], default=0) + 1

    def ajouter_livre(self, titre, auteur, annee):
        id = self.generer_id()
        livre = Livre(id, titre, auteur, annee)
        self.livres.append(livre)
        print("Livre ajouté avec succès.")
        self.sauvegarder()

    def afficher_livres(self, tous=True, lus=None):
        livres = self.livres
        if lus is not None:
            livres = [l for l in livres if l.lu == lus]
        for l in livres:
            print(l.afficher())

    def rechercher(self, mot_cle):
        resultats = [l for l in self.livres if mot_cle.lower() in l.titre.lower() or mot_cle.lower() in l.auteur.lower()]
        for l in resultats:
            print(l.afficher())

    def supprimer_livre(self, id):
        for l in self.livres:
            if l.id == id:
                self.livres.remove(l)
                print("Livre supprimé.")
                self.sauvegarder()
                return
        print("Livre introuvable.")

    def marquer_lu(self, id, note, commentaire):
        for l in self.livres:
            if l.id == id:
                l.marquer_comme_lu(note, commentaire)
                print("Livre marqué comme lu.")
                self.sauvegarder()
                return
        print("Livre non trouvé.")

    def trier(self, critere):
        if critere == "annee":
            self.livres.sort(key=lambda l: l.annee)
        elif critere == "auteur":
            self.livres.sort(key=lambda l: l.auteur.lower())
        elif critere == "note":
            self.livres.sort(key=lambda l: (l.note if l.note is not None else -1), reverse=True)
        print("Livres triés.")
