# Hyrule Quest Board & Sheikah AI

Application web Django permettant de gérer le tableau de quêtes du royaume d'Hyrule, de consulter les lieux associés et d'interagir avec une IA locale. L'application intègre un chatbot basé sur Ollama, strictement limité à l'univers de *The Legend of Zelda*.

---

## 🚀 Fonctionnalités

- **Page d'accueil** : Statistiques dynamiques des quêtes (totales, disponibles, terminées) calculées via l'ORM Django.
- **Gestion des quêtes** : Liste filtrable par statut, détails d'une quête avec récompenses en rubis et niveaux de difficulté.
- **Lieux d'Hyrule** : Consultation des lieux et comptage dynamique des quêtes associées (annotate).
- **Chatbot Sheikah (IA)** : Assistant virtuel 100 % local via Ollama (\gemma3:1b\), cadré par des consignes système strictes et de l'humour.

---

## 🛠️ Configuration et Installation

### 1. Prérequis
- Python 3.10+
- Ollama (installé et fonctionnel en arrière-plan)

### 2. Installation de l'environnement Python
Bash
# Création et activation de l'environnement virtuel
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\ScriptActivate
# Installation des dépendances
pip install -r requirements.txt

### 3. Téléchargement du modèle IA
Assure-toi qu'Ollama est lancé, puis exécute dans un terminal :
\\Bash
ollama pull gemma3:1b
\
### 4. Lancement de l'application
\\Bash
# Application des migrations
python manage.py migrate

# Lancement du serveur
python manage.py runserver
. Rends-toi sur http://127.0.0.1:8000/ dans ton navigateur.


 📁 Structure du Projet

```
├── hyrule_board/         # Configuration globale du projet Django
│   ├── settings.py
│   └── urls.py
├── quests/               # Application dédiée aux quêtes et lieux
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── static/quests/    # Feuillets de style Sheikah Slate (CSS)
├── chatbot/              # Application dédiée au Chatbot Sheikah
│   ├── views.py          # Logique d'appel API Ollama & System Prompt
│   ├── urls.py
│   └── templates/        # Interface de la Tablette Sheikah
├── manage.py
└── README.md