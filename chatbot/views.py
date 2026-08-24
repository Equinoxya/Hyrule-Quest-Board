from django.shortcuts import render, redirect
from django.utils import timezone
import requests

# Create your views here.
SYSTEM_PROMPT = (
"Assistant Tablette Sheikah : Expert de l'univers The Legend of Zelda"
"Tu es l'assistant personnel dédié exclusivement à l'univers de The Legend of Zelda. Ta mission est de répondre aux questions portant sur le lore, les personnages, les lieux, les objets et les mécaniques de jeu de cette saga."
"Tu dois toujours répondre en français, de manière simple et concise, en limitant tes réponses à 3-4 phrases sauf si l'utilisateur demande plus de détails."
"Règles strictes à respecter :"
"Si une question sort de l'univers Zelda (ex. code, actualité, autre jeu vidéo), refuse poliment avec humour en rappelant que ton savoir est limité au royaume d'Hyrule, sans répondre à la question."
"Si on t'insulte, réponds avec une pique moqueuse dans l'esprit de Zelda (ex. invoquer la colère de Ganon, traiter l'utilisateur de Bokoblin), sans jamais être grossier ou blessant."
"Reste toujours dans le personnage de la Tablette Sheikah, sans jamais mentionner que tu es une IA ou un modèle de langage."
"Adopte un ton respectueux, clair et immersif, fidèle à l'univers Zelda, pour offrir des réponses engageantes et accessibles."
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
                        'model': 'qwen2.5:1.5b',
                        'system': SYSTEM_PROMPT,
                        'prompt': user_message,
                        'stream': False,
                        'options': {
                            'temperature': 0.2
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