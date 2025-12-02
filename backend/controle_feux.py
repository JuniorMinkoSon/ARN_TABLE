# backend/controle_feux.py

from backend.arn.arbre_rouge_noir import ArbreRougeNoir


class ControleurFeux:
    def __init__(self, carrefour):
        self.carrefour = carrefour
        self.arn = ArbreRougeNoir()

    def score(self, voie):
        n = voie.nb()
        attente = voie.attente_moyenne() * 0.5
        bonus = 0

        if voie.contient("bus"):
            bonus += 20
        if voie.contient("ambulance"):
            bonus += 100

        return n + attente + bonus

    def cycle(self):
        self.arn.clear()
        scores = {}

        for idv, voie in self.carrefour.voies.items():
            sc = self.score(voie)
            scores[idv] = sc
            self.arn.insert(sc, voie)

        max_node = self.arn.max()
        voie_prioritaire = max_node.valeur

        if voie_prioritaire.id in ("N", "S"):
            phase = "NS"
        else:
            phase = "EW"

        return phase, scores, voie_prioritaire.id
