from anthropic import Anthropic
from langchain_core.utils import usage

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

    grading_usage = {"input": 0, "output": 0}
    grading_usage["input"] += message.usage.input_tokens
    grading_usage["output"] += message.usage.output_tokens

    # Onderstaande zou problemen met index door thinking op moeten lossen
    text = next((block.text for block in message.content if block.type == "text"), "")
    return text, grading_usage



def maak_teaser(film: dict):
    title = film.get('title')
    description = film.get("description")
    year = film.get("release_year")
    age = film.get("minimum_age")
    prompt = f""" Schrijf een teaser en genre voor de film {title}
    
    Denk eerst na over de genre en toon van de teaser. Noteer deze analyse in <analyse>. 
    Maak vervolgens de teaser met behulp van de inzichten verkregen in de analyse, en sla de teaser op in <antwoord> als een JSON.
    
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
    
    Geef een lijst terug met twee elementen. Het eerste element is de <analyse>, in de vorm van een JSON leesbaar voor een mens. Het tweede element is de teaser <antwoord>, die moet voldoen aan <eisen>
    
    <eisen>
    de teaser in <antwoord> moet voldoen aan de volgende eisen:
    1.De output is JSON: {{"teaser": "...", "genre": "..."}}.
    2.De teaser is Nederlands en maximaal twee zinnen.
    3.Het genre komt uit deze lijst: actie, animatie, documentaire, drama, horror, komedie, romantiek, sciencefiction, thriller, oorlog.
    4.De teaser verklapt niets van het einde.
    5.De teaser past bij de leeftijd van de film: geen griezelige taal bij een film voor alle leeftijden.
    Geef een raw JSON terug, zonder header, footer of opmerkingen/comments.
    </eisen>
    """

    #haal met code <antwoord uit het object dat Claude maakt>
    messages = []
    add_user_message(messages, prompt)
    output, usage = chat(messages)  #eerste element is de tekst, tweede element is usage
    output_teaser = output[1]       #eerste element is analyse

    return output_teaser, usage

#movies = get_movies()
#for i in range(5):
#    movie = movies[i]
#    teaser = maak_teaser(movie)
#    print(teaser)