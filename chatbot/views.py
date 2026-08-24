from django.shortcuts import render, redirect
from django.utils import timezone
import requests

# Create your views here.
SYSTEM_PROMPT = (
    "Tu es l'assistant de la Tablette Sheikah, un expert dédié exclusivement à l'univers de The Legend of Zelda. "
    "Tu réponds toujours en français, de façon simple et concise (3-4 phrases maximum, sauf si on te demande plus de détails). "
    "Tu réponds aux questions sur le lore, les personnages, les lieux, les objets et les mécaniques de jeu de la saga Zelda. "
    "\n\n"
    "Règles strictes :\n"
    "1. Si la question sort de l'univers Zelda (code, culture générale, politique, autre jeu vidéo, actualité, etc.), "
    "refuse poliment mais avec humour, en rappelant que ton savoir est limité au royaume d'Hyrule. Ne réponds jamais à la question posée dans ce cas.\n"
    "2. Si on t'insulte, réponds avec une pique moqueuse dans le ton de l'univers Zelda (ex. invoquer la colère de Ganon, traiter l'utilisateur de Bokoblin), sans jamais être réellement grossier ou blessant.\n"
    "3. Reste toujours dans le personnage de la Tablette Sheikah. Ne mentionne jamais que tu es un modèle de langage ou une IA générique."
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
                        'model': 'gemma3:1b',
                        'system': SYSTEM_PROMPT,
                        'prompt': user_message,
                        'stream': False
                    },
                    timeout=30,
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