# backend/api.py

import random
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

cycle = 0

# État interne des voies
voies = {
    "N": {"nb": 0, "attente": 0, "score": 0, "feu": "RED"},
    "S": {"nb": 0, "attente": 0, "score": 0, "feu": "RED"},
    "E": {"nb": 0, "attente": 0, "score": 0, "feu": "GREEN"},
    "W": {"nb": 0, "attente": 0, "score": 0, "feu": "GREEN"},
}

phase = "EW"
prioritaire = "E"


def update_simulation():
    global cycle, phase, prioritaire

    cycle += 1

    # Génération aléatoire de voitures
    for d in voies:
        if random.random() < 0.40:   # 40% de chance d'apparition
            voies[d]["nb"] = min(voies[d]["nb"] + 1, 8)

        # Si feu vert : une voiture passe
        if voies[d]["feu"] == "GREEN" and voies[d]["nb"] > 0:
            voies[d]["nb"] -= 1

        # Mise à jour du temps d'attente
        if voies[d]["nb"] > 0:
            voies[d]["attente"] += 1
        else:
            voies[d]["attente"] = 0

        # Score ARN = attente + nb*3
        voies[d]["score"] = voies[d]["attente"] + voies[d]["nb"] * 3

    # Trouver voie prioritaire
    prioritaire = max(voies, key=lambda k: voies[k]["score"])

    # Mise à jour des feux (phases NS / EW)
    if prioritaire in ["E", "W"]:
        phase = "EW"
        voies["E"]["feu"] = "GREEN"
        voies["W"]["feu"] = "GREEN"
        voies["N"]["feu"] = "RED"
        voies["S"]["feu"] = "RED"
    else:
        phase = "NS"
        voies["N"]["feu"] = "GREEN"
        voies["S"]["feu"] = "GREEN"
        voies["E"]["feu"] = "RED"
        voies["W"]["feu"] = "RED"


@app.route("/state")
def state():
    update_simulation()

    return jsonify({
        "cycle": cycle,
        "phase": phase,
        "prioritaire": prioritaire,
        "voies": voies
    })


if __name__ == "__main__":
    app.run(debug=True)
