class Livre:
    def __init__(self, id, titre, auteur, annee):
        self.id = id
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        self.lu = False
        self.note = None
        self.commentaire = ""

    def marquer_comme_lu(self, note, commentaire):
        self.lu = True
        self.note = note
        self.commentaire = commentaire

    def afficher(self):
        lu_str = "Lu" if self.lu else "Non lu"
        note_str = self.note if self.note is not None else "-"
        return f"[{self.id}] {self.titre} - {self.auteur} ({self.annee}) | {lu_str} | Note: {note_str}"
