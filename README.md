ARN_TABLE — Gestion intelligente des feux tricolores avec Arbres Rouge-Noir
Description du projet

Ce projet implémente un système de gestion intelligente des feux tricolores basé sur :

Un Arbre Rouge-Noir (ARN) pour organiser et optimiser les données du trafic.

Un simulateur de circulation capable de gérer :

les véhicules,

les voies,

les carrefours,

la logique de changement de feux.

Un backend Flask fournissant l'état du trafic à chaque itération.

Un frontend HTML/JS/CSS affichant une visualisation simple du carrefour et des changements de feux.

Ce projet a pour but de démontrer :

l’utilisation d’une structure de données avancée (ARN),

un contrôle dynamique des feux,

une simulation en temps réel,

une architecture claire backend + frontend.

Architecture du projet
arn_projet/
│
├── backend/
│   ├── api.py                    # API Flask (endpoint /state)
│   ├── controle_feux.py          # Logique de contrôle des feux
│   ├── simulation/
│   │   ├── carrefour.py          # Modélisation du carrefour
│   │   ├── traffic_simulator.py  # Simulation du trafic
│   │   ├── vehicule.py           # Modélisation d’un véhicule
│   │   ├── voie.py               # Modélisation d’une voie
│   │   └── __init__.py
│   │
│   └── arn/
│       ├── arbre_rouge_noir.py   # Implémentation de l’ARN
│       ├── noeud.py              # Modèle de nœud ARN
│       └── __init__.py
│
└── frontend/
    ├── index.html                # Interface graphique
    ├── canvas.js                 # Dessin et simulation côté client
    ├── styles.css                # Styles de l'interface
    └── readme.md                 # Documentation frontend

Fonctionnement du Backend
API

Le serveur Flask expose une seule route :

GET /state

Renvoie l'état du carrefour à chaque itération :

{
    "feux": {...},
    "vehicules": [...],
    "iteration": 3
}


Chaque appel effectue un pas de simulation (step) dans TrafficSimulator.

Fonctionnement du Simulateur

Le simulateur gère :

l’arrivée et la sortie des véhicules,

le flux selon les feux,

la durée d’alternance des feux,

l’état général du carrefour.

Les véhicules sont stockés ou triés avec un Arbre Rouge-Noir, afin de garantir :

une insertion en O(log n)

une recherche rapide

une structure équilibrée

Fonctionnement du Frontend

index.html + canvas.js permettent :

d’appeler /state chaque seconde,

d’afficher :

les feux (rouge/vert)

les véhicules

les voies

de visualiser la simulation comme un carrefour animé.

Interface minimaliste mais fonctionnelle.

Installation
1. Installer les dépendances
pip install flask flask-cors

2. Lancer le backend
python backend/api.py


L’API tournera sur :

http://127.0.0.1:5000

3. Lancer le frontend

Ouvrir simplement :

frontend/index.html


Votre navigateur affichera le carrefour et les feux tricolores animés.

Objectifs pédagogiques

Manipuler une structure de données avancée (Arbre Rouge-Noir).

Apprendre la gestion d’une simulation en temps réel.

Comprendre la modélisation d’un carrefour intelligent.

Créer une petite API REST et un frontend simple mais animé.

Auteur

Junior Minko (Minko Son)
Développeur Python, passionné d’IA et de Systèmes intelligents.
