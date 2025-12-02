# backend/simulation/traffic_simulator.py

import random
from .carrefour import Carrefour
from backend.controle_feux import ControleurFeux


class TrafficSimulator:
    def __init__(self):
        self.carrefour = Carrefour()
        self.ctrl = ControleurFeux(self.carrefour)
        self.cycle_id = 0

    def step(self):
        self.cycle_id += 1

        # arrivée aléatoire
        for voie in self.carrefour.voies.values():
            if random.random() < 0.3:
                voie.ajouter()

        # attente
        for voie in self.carrefour.voies.values():
            voie.tick()

        # choisir phase via ARN
        phase, scores, prioritaire = self.ctrl.cycle()
        self.carrefour.appliquer(phase)

        # passage
        for voie in self.carrefour.voies.values():
            voie.passage()

        # état exportable
        etat = {
            "cycle": self.cycle_id,
            "phase": phase,
            "prioritaire": prioritaire,
            "voies": {}
        }

        for k, v in self.carrefour.voies.items():
            etat["voies"][k] = {
                "nb": v.nb(),
                "attente": round(v.attente_moyenne(), 2),
                "feu": "GREEN" if v.feu_vert else "RED",
                "score": round(scores[k], 2),
            }

        return etat
