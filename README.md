🏠 StudentShelter CAN

**StudentShelter CAN** est une plateforme basée sur l’IA visant à faciliter l’accès au logement pour les étudiants (notamment étrangers) pendant la CAN au Maroc.
Le projet propose un système intelligent de mise en relation entre étudiants et hébergeurs locaux, en s’appuyant sur des techniques de NLP, de matching algorithmique et une interface web développée avec  **Streamlit** .

---

## 🏗️ Architecture du projet

L’architecture du projet est conçue selon le principe de  **Separation of Concerns** , afin de garantir lisibilité, maintenabilité et évolutivité.

### 📂 1. Racine du projet

Les fichiers à la racine pilotent l’ensemble de l’application.

#### `app.py` — Point d’entrée de l’application

* Point d’entrée unique de l’application Streamlit
* Lancement via :
  ```bash
  streamlit run app.py
  ```
* Ne contient pas de logique complexe
* Gère :
  * La structure de la page (sidebar, titres, formulaires)
  * Le chargement des données
  * L’appel aux modules métier et d’affichage

#### `generate_data.py` — Génération des données

* Script indépendant utilisé pour générer des **données synthétiques**
* Utilise la librairie **Faker**
* Génère :
  * Des profils d’étudiants
  * Des logements réalistes (prix, quartiers, descriptions)
* Sauvegarde les données dans le dossier `data/`

#### `requirements.txt` — Dépendances

* Liste toutes les librairies nécessaires au projet
* Indispensable pour l’installation et le déploiement cloud
* Exemple : `streamlit`, `pandas`, `scikit-learn`, `faker`, etc.

#### `.gitignore`

* Empêche l’envoi sur GitHub de fichiers inutiles ou sensibles
* Garantit un dépôt propre et sécurisé

#### `README.md`

* Document de présentation du projet
* Explique :
  * Le concept
  * L’architecture
  * Le fonctionnement global
* Premier point de contact pour un jury ou un recruteur

---

### 📂 2. Dossier `data/` — Stockage des données

* Contient les données brutes sous forme de fichiers CSV :
  * `students.csv`
  * `hosts.csv`
* Choix volontaire des CSV pour une démo rapide (alternative légère à une base de données)

---

### 📂 3. Dossier `modules/` — Logique métier & IA

Ce dossier contient le cœur fonctionnel du projet.

#### `__init__.py`

* Indique à Python que `modules` est un package importable

#### `matching_engine.py` — Moteur IA

* Contient toute la logique de matching intelligent
* Étapes principales :
  * Nettoyage et vectorisation des textes (NLP)
  * Calcul de similarité (TF-IDF + Cosine Similarity)
  * Sélection des logements les plus compatibles
* Renvoie les meilleurs résultats à l’interface

#### `contract_gen.py` — Génération de contrat (bonus)

* Génère automatiquement un contrat de bail temporaire en PDF
* Remplit un template avec les informations :
  * Étudiant
  * Hébergeur
  * Prix
* Renforce la crédibilité administrative du projet

#### `ui.py` — Fonctions d’affichage

* Centralise les composants d’interface
* Permet de garder `app.py` léger
* Exemple : affichage des cartes logement, scores de compatibilité, etc.

---

### 📂 4. Dossier `assets/` — Ressources statiques

* Contient les éléments visuels :
  * Logos
  * Images
* Séparation claire entre code et ressources graphiques

---

## 🔄 Flux global de l’application

1. Exécution de `generate_data.py` → génération des données
2. Lancement de `app.py`
3. Chargement des données depuis `data/`
4. L’utilisateur remplit le formulaire
5. Envoi des informations au moteur IA (`matching_engine.py`)
6. Calcul des correspondances
7. Affichage des résultats via `ui.py`

---

## 🎯 Pourquoi cette architecture ?

Cette organisation démontre :

* Une compréhension des **bonnes pratiques logicielles**
* Une séparation claire entre interface, logique métier et données
* Une capacité à concevoir un projet **scalable et maintenable**

C’est exactement ce type de structuration qui est attendu dans un  **challenge technique orienté cloud, data et IA** .
