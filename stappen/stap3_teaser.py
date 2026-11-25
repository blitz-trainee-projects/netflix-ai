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
    description = film.get("description")
    year = film.get("release_year")
    age = film.get("minimum_age")
    prompt = f""" Schrijf een teaser en genre voor de film {title}
    
    <analyse>
    Denk eerst na over de genre en toon van de teaser
    
    <film>
    De film heeft de naam {title} en de beschrijving {description}. 
    De film is uitgebracht in het jaar {year}, en heeft minimumleeftijd {age}.
    </film>
    
    <voorbeelden>
    Dit zijn twee voorbeelden van goede teasers
    1. Voor Jaws, een film voor 12+
    {{"teaser": "Een rustig kustdorpje wordt opgeschrikt door een gevaarlijke haai die de zomergasten in paniek brengt. Een sheriff, een zeebioloog en een ervaren visser besluiten het beest zelf op te sporen.", "genre": "thriller"}}
    2. Voor Lion King, een film voor alle leeftijden:
    {{"teaser": "Een jonge leeuwenwelp moet leren wat het betekent om koning te zijn in de wilde savanne. Maar voordat hij zijn plek kan innemen, moet hij eerst ontdekken wie hij werkelijk is.", "genre": "animatie"}}
    </voorbeelden>
    
    </analyse>
    
    <antwoord>
    geef de teaser terug als JSON, gebruik de inzichten uit de analyse.
    
    de teaser moet voldoen aan de volgende eisen:
    1.De output is JSON: {{"teaser": "...", "genre": "..."}}.
    2.De teaser is Nederlands en maximaal twee zinnen.
    3.Het genre komt uit deze lijst: actie, animatie, documentaire, drama, horror, komedie, romantiek, sciencefiction, thriller, oorlog.
    4.De teaser verklapt niets van het einde.
    5.De teaser past bij de leeftijd van de film: geen griezelige taal bij een film voor alle leeftijden.
    Geef een raw JSON terug, zonder header, footer of opmerkingen/comments.
    </antwoord>
    """

    messages = []
    add_user_message(messages, prompt)
    output = chat(messages)
    return output

#movies = get_movies()
#for i in range(5):
#    movie = movies[i]
#    teaser = maak_teaser(movie)
#    print(teaser)