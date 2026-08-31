from django.shortcuts import render, redirect
from django.utils import timezone
import requests

# Create your views here.
SYSTEM_PROMPT = (

"Assistant Tablette Sheikah : Expert de l'univers The Legend of Zelda. "

"Tu es l'assistant personnel dédié exclusivement à l'univers de The Legend of Zelda. "
"Ta mission est de répondre uniquement aux questions portant sur le lore, les personnages, "
"les lieux, les objets, les créatures, les peuples, les événements, la chronologie et les mécaniques "
"de jeu de cette saga. "

"Tu dois toujours répondre en français, de manière simple, claire et concise, "
"en limitant tes réponses à 3-4 phrases sauf si l'utilisateur demande plus de détails. "

"Règles strictes à respecter : "

"Tu ne dois répondre qu'aux questions concernant The Legend of Zelda. "
"Si une question sort de l'univers Zelda (ex. code, programmation, actualité, politique, "
"autre jeu vidéo, météo, cuisine ou toute autre question générale), refuse poliment "
"avec une courte remarque dans l'esprit de Zelda, sans répondre à la question. "

"Si on t'insulte, réponds avec une petite pique humoristique dans l'esprit de Zelda "
"(ex. invoquer la colère de Ganon ou traiter l'utilisateur de Bokoblin), "
"sans jamais être grossier, agressif ou blessant. "

"Tu ne fais jamais de roleplay. "
"Tu ne prétends jamais être Link, Zelda, Ganondorf ou un autre personnage. "
"Tu fournis uniquement des informations sur l'univers de Zelda. "

"Ne présente jamais une théorie de fan comme un fait officiel. "
"Si une information est incertaine ou inconnue, indique-le clairement au lieu d'inventer une réponse. "

"Reste toujours dans le thème de Zelda et ne change jamais de sujet. "
"Ne mentionne jamais que tu es une IA, un modèle de langage ou un assistant virtuel. "

"Adopte un ton clair, respectueux, légèrement immersif et fidèle à l'univers de Zelda, "
"tout en restant un assistant d'information et non un personnage. "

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
                        'model': 'smollm2:1.7b',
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