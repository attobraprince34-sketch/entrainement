# Projet Python de démonstration

Ce dossier contient plusieurs petits scripts Python pour explorer différentes fonctionnalités de base : informations système, génération d’avatar, vérification de mot de passe, et scan de réseaux Wi‑Fi.

## Contenu du projet

- **main.py** : affiche des informations sur le système d’exploitation actuel (nom, version, fabricant, architecture).
- **app.py** : script similaire à main.py, destiné à afficher les caractéristiques du système via WMI.
- **kid.py** : génère un avatar à partir d’un nom saisi en utilisant l’API Dicebear, puis enregistre l’image dans le fichier **avatar.png**.
- **password.py** : demande un mot de passe à l’utilisateur et vérifie s’il correspond au mot de passe défini dans le script.
- **wifi.py** : scanne les réseaux Wi‑Fi disponibles et affiche leur qualité de signal.

## Prérequis

Assurez-vous d’avoir Python 3 installé sur votre machine.

Installez les dépendances suivantes :

```bash
pip install wmi requests pywifi
```

## Installation

1. Ouvrez un terminal dans le dossier du projet.
2. Installez les dépendances ci-dessus.
3. Exécutez les scripts selon vos besoins.

## Utilisation

### 1. Afficher les informations système
```bash
python main.py
```

ou

```bash
python app.py
```

### 2. Générer un avatar
```bash
python kid.py
```

Entrez un nom lorsque le programme vous le demande. L’image sera enregistrée sous **avatar.png**.

### 3. Vérifier un mot de passe
```bash
python password.py
```

### 4. Scanner les réseaux Wi‑Fi
```bash
python wifi.py
```

## Notes importantes

- Les scripts liés au système et au Wi‑Fi fonctionnent surtout dans un environnement Windows.
- La génération d’avatar nécessite une connexion Internet.
- Le mot de passe vérifié dans **password.py** est défini en dur dans le code.

## Auteur

Projet personnel de démonstration en Python.
