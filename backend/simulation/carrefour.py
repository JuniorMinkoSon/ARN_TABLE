# backend/simulation/carrefour.py

from .voie import Voie


class Carrefour:
    def __init__(self):
        self.voies = {
            "N": Voie("N", "Voie Nord"),
            "S": Voie("S", "Voie Sud"),
            "E": Voie("E", "Voie Est"),
            "W": Voie("W", "Voie Ouest"),
        }
        self.phase = "NS"

    def set_NS(self):
        self.phase = "NS"
        self.voies["N"].feu_vert = True
        self.voies["S"].feu_vert = True
        self.voies["E"].feu_vert = False
        self.voies["W"].feu_vert = False

    def set_EW(self):
        self.phase = "EW"
        self.voies["N"].feu_vert = False
        self.voies["S"].feu_vert = False
        self.voies["E"].feu_vert = True
        self.voies["W"].feu_vert = True

    def appliquer(self, phase):
        if phase == "NS":
            self.set_NS()
        else:
            self.set_EW()
