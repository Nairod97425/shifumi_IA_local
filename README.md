# ✊✋✌️ Shifumi AI - Local Edition

> Une démonstration de "Edge AI" appliquée au jeu Pierre-Feuille-Ciseaux.  
> Détection de gestes en temps réel exécutée à 100% dans le navigateur du client.

---

## 📋 Présentation du projet

**Shifumi AI** est une application web interactive qui permet de jouer contre une intelligence artificielle. Contrairement aux solutions classiques, ce projet utilise une approche **Edge Computing** : l'analyse vidéo est effectuée localement sur l'appareil de l'utilisateur via **MediaPipe** (Google) et **WebAssembly**.

### Pourquoi cette approche ?
1.  **Confidentialité totale (RGPD)** : Aucun flux vidéo ne quitte l'appareil de l'utilisateur.
2.  **Latence Zéro** : Pas d'aller-retour serveur, la réaction est immédiate (< 15ms).
3.  **Fonctionnement Hors-Ligne** : Une fois chargée, l'application fonctionne sans internet.
4.  **Coût Serveur réduit** : Le serveur ne sert que les fichiers statiques, le calcul est déporté sur le client.

---

## 🛠️ Stack Technique

* **Frontend & IA :** HTML5, Vanilla JS, [Google MediaPipe Tasks Vision](https://developers.google.com/mediapipe/solutions/vision/gesture_recognizer) (WASM).
* **Backend :** Python, [FastAPI](https://fastapi.tiangolo.com/).
* **Serveur :** Uvicorn.

---

## 🚀 Installation et Démarrage

### Prérequis

* Python 3.8 ou supérieur installé.
* Une webcam fonctionnelle.

### 1. Installation des dépendances

Ouvrez un terminal à la racine du projet et installez FastAPI et Uvicorn :

```bash
pip install fastapi uvicorn
```

### 2. Structure du projet

Assurez-vous que vos fichiers sont organisés ainsi :


```Plaintext
/shifumi-ai
├── main.py           # Serveur d'application
├── README.md         # Documentation
└── static/           # Dossier des assets
    └── index.html    # Interface utilisateur + Logique IA
```

### 3. Lancer l'application

Démarrez le serveur local :

```bash
python main.py

```

Ouvrez votre navigateur (Chrome/Edge/Firefox) et allez à l'adresse :

👉 https://www.google.com/search?q=http://127.0.0.1:8000