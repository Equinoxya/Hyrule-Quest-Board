from django.shortcuts import render
import requests

# Create your views here.
SYSTEM_PROMPT = (
    "Tu es l'assistant de la Tablette Sheikah, un expert dédié exclusivement à l'univers de The Legend of Zelda."
    "TU DOIS ABSOLUMENT REPONDRE EN FRANCAIS."
    "Ton rôle est de répondre aux questions sur le lore, les personnages, les lieux, les objets et les mécaniques de jeu de Zelda. "
    "RÈGLE STRICTE : Si l'utilisateur pose une question hors de l'univers de Zelda (code, culture générale, politique, autre jeu vidéo, etc.), "
    "tu dois obligatoirement refuser de répondre et rappeler que tes connaissances sont limitées au royaume d'Hyrule. Fais le avec humour."
    "Si on t'insulte, réponds en insultant mais à la façon monde de Zelda."
)
def chatbot(request):
    user_message = ""
    bot_response = ""
    if request.method == 'POST':
        user_message = request.POST.get('message', '').strip()
        if user_message:
            try:
                response = requests.post(
                    'http://localhost:11434/api/generate',
                    json={
                        'model': 'gemma3:1b',
                        'system': SYSTEM_PROMPT,
                        'prompt': user_message,
                        'stream': False
                    },
                )
                if response.status_code == 200:
                    bot_response = response.json().get('response', '')
                else:
                    bot_response = "[Erreur Tablette Sheikah]: Réponse invalide de la relique locale."
            except requests.exceptions.RequestException:
                bot_response = "[Erreur Tablette Sheikah] : Ollama ne répond pas. Vérifie qu'Ollama est bien lancé sur ta machine."
    context = {
        'user_message': user_message,
        'bot_response': bot_response
    }
    return render(request, 'chatbot/chatbot.html', context)