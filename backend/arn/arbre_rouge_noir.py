# backend/arn/arbre_rouge_noir.py

from .noeud import NoeudARN


class ArbreRougeNoir:
    def __init__(self):
        self.nil = NoeudARN(cle=None, valeur=None, couleur=NoeudARN.NOIR)
        self.racine = self.nil

    def clear(self):
        self.racine = self.nil

    def insert(self, cle, valeur):
        nouveau = NoeudARN(cle=cle, valeur=valeur, couleur=NoeudARN.ROUGE,
                           gauche=self.nil, droite=self.nil)
        y = self.nil
        x = self.racine

        while x != self.nil:
            y = x
            if cle < x.cle:
                x = x.gauche
            else:
                x = x.droite

        nouveau.parent = y
        if y == self.nil:
            self.racine = nouveau
        elif cle < y.cle:
            y.gauche = nouveau
        else:
            y.droite = nouveau

        self._inserer_correction(nouveau)

    def _inserer_correction(self, z):
        while z.parent.couleur == NoeudARN.ROUGE:
            if z.parent == z.parent.parent.gauche:
                y = z.parent.parent.droite
                if y.couleur == NoeudARN.ROUGE:
                    z.parent.couleur = NoeudARN.NOIR
                    y.couleur = NoeudARN.NOIR
                    z.parent.parent.couleur = NoeudARN.ROUGE
                    z = z.parent.parent
                else:
                    if z == z.parent.droite:
                        z = z.parent
                        self._rotation_gauche(z)
                    z.parent.couleur = NoeudARN.NOIR
                    z.parent.parent.couleur = NoeudARN.ROUGE
                    self._rotation_droite(z.parent.parent)
            else:
                y = z.parent.parent.gauche
                if y.couleur == NoeudARN.ROUGE:
                    z.parent.couleur = NoeudARN.NOIR
                    y.couleur = NoeudARN.NOIR
                    z.parent.parent.couleur = NoeudARN.ROUGE
                    z = z.parent.parent
                else:
                    if z == z.parent.gauche:
                        z = z.parent
                        self._rotation_droite(z)
                    z.parent.couleur = NoeudARN.NOIR
                    z.parent.parent.couleur = NoeudARN.ROUGE
                    self._rotation_gauche(z.parent.parent)
        self.racine.couleur = NoeudARN.NOIR

    def _rotation_gauche(self, x):
        y = x.droite
        x.droite = y.gauche
        if y.gauche != self.nil:
            y.gauche.parent = x
        y.parent = x.parent

        if x.parent == self.nil:
            self.racine = y
        elif x == x.parent.gauche:
            x.parent.gauche = y
        else:
            x.parent.droite = y

        y.gauche = x
        x.parent = y

    def _rotation_droite(self, x):
        y = x.gauche
        x.gauche = y.droite
        if y.droite != self.nil:
            y.droite.parent = x

        y.parent = x.parent
        if x.parent == self.nil:
            self.racine = y
        elif x == x.parent.droite:
            x.parent.droite = y
        else:
            x.parent.gauche = y

        y.droite = x
        x.parent = y

    def max(self):
        if self.racine == self.nil:
            return None
        node = self.racine
        while node.droite != self.nil:
            node = node.droite
        return node
