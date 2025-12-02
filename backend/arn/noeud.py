# backend/arn/noeud.py

class NoeudARN:
    ROUGE = True
    NOIR = False

    def __init__(self, cle, valeur, couleur=ROUGE, parent=None, gauche=None, droite=None):
        self.cle = cle
        self.valeur = valeur
        self.couleur = couleur
        self.parent = parent
        self.gauche = gauche
        self.droite = droite

    def __repr__(self):
        c = "R" if self.couleur else "N"
        return f"Noeud({self.cle}, {c})"
