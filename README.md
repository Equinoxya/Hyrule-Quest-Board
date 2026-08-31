# Hyrule Quest Board & Sheikah AI

Application web Django permettant de gérer le tableau de quêtes du royaume d'Hyrule, de consulter les lieux associés et d'interagir avec une IA locale. L'application intègre un chatbot basé sur Ollama, strictement limité à l'univers de *The Legend of Zelda*.

---

## 🚀 Fonctionnalités

- **Page d'accueil** : statistiques dynamiques des quêtes (totales, disponibles, terminées) calculées via l'ORM Django.
- **Gestion des quêtes** : liste filtrable par statut, détail d'une quête avec récompense en rubis et niveau de difficulté.
- **Lieux d'Hyrule** : consultation des lieux et comptage dynamique des quêtes associées (`annotate`).
- **Chatbot Sheikah (IA)** : assistant virtuel 100 % local via Ollama (`smollm2:1.7b`), cadré par des consignes système strictes.

---

## 🛠️ Configuration et Installation

### 1. Prérequis
- Python 3.10+
- Ollama (installé et fonctionnel en arrière-plan)

### 2. Installation de l'environnement Python

```bash
# Création et activation de l'environnement virtuel
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scripts\activate

# Installation des dépendances
pip install -r requirements.txt
```

### 3. Téléchargement du modèle IA

Assure-toi qu'Ollama est lancé, puis exécute dans un terminal :

```bash
ollama pull smollm2:1.7b
```

### 4. Configuration des variables d'environnement

Crée un fichier `.env` à la racine du projet (non fourni sur le repo pour des raisons de sécurité) :

```
SECRET_KEY=une_cle_secrete_de_ton_choix
DEBUG=True
```

### 5. Lancement de l'application

```bash
# Application des migrations
python manage.py migrate

# Chargement des données de démonstration (4 lieux, 8 quêtes)
python manage.py loaddata quests/fixtures/initial_data.json

# Lancement du serveur
python manage.py runserver
```

Rends-toi ensuite sur [http://127.0.0.1:8000/](http://127.0.0.1:8000/) dans ton navigateur.

---

## 📁 Structure du projet

```
├── Hyrule_board/          # Configuration globale du projet Django
│   ├── settings.py
│   └── urls.py
├── quests/                # Application dédiée aux quêtes et lieux
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── fixtures/          # Données de démonstration (initial_data.json)
│   ├── static/quests/     # Feuille de style Sheikah Slate (CSS)
│   └── templates/quests/  # Templates (base, home, quêtes, lieux)
├── chatbot/                # Application dédiée au Chatbot Sheikah
│   ├── views.py            # Logique d'appel API Ollama & system prompt
│   ├── urls.py
│   └── templates/chatbot/  # Interface de la Tablette Sheikah
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🔒 Notes sur la sécurité

- `SECRET_KEY` et `DEBUG` sont chargés depuis un fichier `.env` (non versionné) via `python-dotenv`, plutôt que codés en dur dans `settings.py`.
- `db.sqlite3` n'est pas versionné : utilise la fixture `quests/fixtures/initial_data.json` pour repeupler la base après un clone.
