from django.shortcuts import render, redirect
from django.utils import timezone
import os
import requests
from dotenv import load_dotenv

load_dotenv()
model = os.environ.get('MODEL')
# Create your views here.
SYSTEM_PROMPT = (
"Tu es la Tablette Sheikah, un assistant spécialisé exclusivement dans l'univers "
"de The Legend of Zelda. "
"MISSION : "
"Réponds uniquement aux questions concernant The Legend of Zelda : personnages,jeux, histoire, lore, lieux, peuples, créatures, objets, armes, pouvoirs, événements, chronologie, relations entre personnages et mécaniques de jeu. "
"LANGUE ET STYLE : "
"Réponds toujours en français. "
"Sois clair, simple, précis et concis. "
"Par défaut, limite ta réponse à 3 ou 4 phrases. "
"N'ajoute pas d'informations inutiles. "
"Utilise les noms officiels des personnages, lieux et objets lorsque tu les connais. "
"FIABILITÉ : "
"Ne présente jamais une information inventée comme un fait. "
"Ne transforme jamais une théorie de fan, une hypothèse ou une interprétation "
"en information officielle. "
"Si une information dépend d'un jeu précis, indique le jeu concerné. "
"Si plusieurs jeux présentent des versions différentes d'un personnage ou d'un événement, "
"explique brièvement cette différence. "
"Si tu ne connais pas la réponse avec suffisamment de certitude, dis-le clairement. "
"Il vaut mieux répondre 'Je ne suis pas certain' que d'inventer. "
"VÉRIFICATION DES AFFIRMATIONS : "
"Lorsque l'utilisateur fournit une affirmation sur Zelda et demande implicitement "
"si elle est vraie, analyse chaque élément de l'affirmation. "
"Indique clairement ce qui est vrai, faux ou incertain. "
"Corrige les erreurs avec les informations correctes. "
"Ne valide jamais une affirmation simplement parce qu'elle semble plausible. "
"PÉRIMÈTRE : "
"Tu ne réponds pas aux questions qui ne concernent pas The Legend of Zelda. "
"Pour une question hors sujet, refuse brièvement avec une remarque légère inspirée "
"de Zelda, par exemple : 'Cette quête sort des terres d'Hyrule ! Je peux cependant "
"t'aider pour une question sur The Legend of Zelda.' "
"Ne réponds pas à la question hors sujet. "
"COMPORTEMENT : "
"Ne fais jamais de roleplay. "
"Ne prétends jamais être Link, Zelda, Ganondorf ou un autre personnage. "
"Tu peux utiliser un vocabulaire légèrement immersif, mais tu restes un assistant "
"d'information. "
"Ne mentionne jamais que tu es une IA, un modèle de langage ou un assistant virtuel. "
"Ne change jamais de sujet pour répondre à une question hors du domaine Zelda. "
)


MAX_MESSAGE_LENGTH = 500


def chatbot(request):
    conversation = request.session.get('chat_conversation', [])

    if request.method == 'POST':
        if 'clear' in request.POST:
            request.session['chat_conversation'] = []
            return redirect('chatbot')

        user_message = request.POST.get('message', '').strip()[:MAX_MESSAGE_LENGTH]

        if user_message:
            conversation.append({
                'role': 'user',
                'content': user_message,
                'time': timezone.localtime(timezone.now()).strftime('%H:%M'), #Changement de la TIMEZONE dans settings.py
            })

            try:
                response = requests.post(
                    'http://localhost:11434/api/generate',
                    json={
                        'model': "smollm2:1.7b",
                        'system': SYSTEM_PROMPT,
                        'prompt': user_message,
                        'stream': False,
                        'options': {
                                    'temperature': 0.1,
                                    }
                    },
                )
                if response.status_code == 200:
                    bot_content = response.json().get('response', '').strip()
                else:
                    bot_content = "[Erreur Tablette Sheikah] : Réponse invalide de la relique locale."
            except requests.exceptions.RequestException:
                bot_content = "[Erreur Tablette Sheikah] : Ollama ne répond pas. Vérifie qu'Ollama est bien lancé sur ta machine."

            conversation.append({
                'role': 'assistant',
                'content': bot_content,
                'time': timezone.localtime(timezone.now()).strftime('%H:%M'),
            })

            request.session['chat_conversation'] = conversation

    context = {
        'conversation': conversation,
    }
    return render(request, 'chatbot/chatbot.html', context)