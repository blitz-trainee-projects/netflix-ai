from anthropic import Anthropic
from config import settings
from netflix_api import get_movies

client = Anthropic(api_key=settings.anthropic_api_key)
model = "claude-haiku-5-5"

def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages, system=None):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if system:
        params["system"] = system #is hier niet

    message = client.messages.create(**params)
    # Onderstaande zou problemen met index door thinking op moeten lossen
    text = next((block.text for block in message.content if block.type == "text"), "")
    return text



def maak_teaser(film: dict) -> str:
    title = film.get('title')
    prompt = f" Schrijf een teaser en genre voor de film {title}."

    messages = []
    add_user_message(messages, prompt)
    output = chat(messages)
    return output

#movies = get_movies()
#for i in range(5):
#    movie = movies[i]
#    teaser = maak_teaser(movie)
#    print(teaser)