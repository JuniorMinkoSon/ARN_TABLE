# backend/simulation/voie.py

from .vehicule import Vehicule


class Voie:
    def __init__(self, id_voie, nom):
        self.id = id_voie
        self.nom = nom
        self.vehicules = []
        self.capacite = 10
        self.feu_vert = False

    def ajouter(self):
        if len(self.vehicules) < self.capacite:
            self.vehicules.append(Vehicule(self.id, Vehicule.type_random()))

    def tick(self, dt=1.0):
        for v in self.vehicules:
            v.tick(dt)

    def passage(self):
        if self.feu_vert and self.vehicules:
            self.vehicules.pop(0)

    def nb(self):
        return len(self.vehicules)

    def attente_moyenne(self):
        if not self.vehicules:
            return 0
        return sum(v.attente for v in self.vehicules) / len(self.vehicules)

    def contient(self, type_veh):
        return any(v.type == type_veh for v in self.vehicules)
