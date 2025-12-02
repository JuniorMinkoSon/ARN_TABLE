# backend/simulation/vehicule.py

import itertools
import random

_id_generator = itertools.count(1)


class Vehicule:
    def __init__(self, voie_id, type_vehicule="car"):
        self.id = f"V{next(_id_generator)}"
        self.voie_id = voie_id
        self.type = type_vehicule
        self.attente = 0.0

    def tick(self, dt=1.0):
        self.attente += dt

    @staticmethod
    def type_random():
        r = random.random()
        if r < 0.05:
            return "ambulance"
        elif r < 0.20:
            return "bus"
        return "car"
