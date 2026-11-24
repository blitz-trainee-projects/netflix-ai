import json
import re

from stap3_teaser import  maak_teaser
from netflix_api import get_movies

from anthropic import Anthropic
from config import settings


def grade_by_model(movie, teaser):
    """Model-based grading: spoilers and tone, score 1-10 as JSON."""
    prompt = f"""You are a film expert. Check whether the teaser contains no spoilers
and whether its tone suits the minimum age of the film ({movie.get("age")}).
The teasers are meant for a streaming service.

Teaser: {teaser}

The teaser moet voldoen aan deze criteria:
1. De output is JSON.
2. De teaser is Nederlands en maximaal twee zinnen.
3. Het genre komt uit deze lijst: actie, animatie, documentaire, drama, horror, komedie, romantiek, sciencefiction, thriller, oorlog.
4. De teaser verklapt niets van het einde.
5. De teaser verklapt niets van het einde.

Return only a JSON object with :
- "reason": a short explanation
- "score": a number from 1 to 10
and no header, footer or comments or explanation. It should be able to be parsed as a JSON like is"""

    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )
    grading_usage["input"] += response.usage.input_tokens
    grading_usage["output"] += response.usage.output_tokens

    #haalt text uit response en voorkomt errors als 2 blokken
    text = "".join(block.text for block in response.content if block.type == "text")
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match is None:
        raise ValueError(f"No JSON object in model output: {text!r}")
    # voorkomt errors door header
    raw = text.strip().removeprefix("```json").removesuffix("```").strip()
    return json.loads(raw)


def code_checks(output):
    """Code-based grading: each requirement is True or False."""
    try:
        data = json.loads(output.strip())
    except json.JSONDecodeError:
        return {"valid_json": False, "has_fields": False, "valid_genre": False, "max_two_sentences": False}

    # checkt of de JSON een object is
    is_dict = isinstance(data, dict)
    # haal teaser uit output
    teaser = data.get("teaser", "") if is_dict else ""
    # splits teaser op punten, uitroeptekens en vraagtekens
    sentences = [s for s in re.split(r"[.!?]+", teaser) if s.strip()]
    return {
        "valid_json": True,                                                 #check JSOM
        "has_fields": is_dict and "teaser" in data and "genre" in data,     #check velden
        "valid_genre": is_dict and data.get("genre") in genres,             #checkt of genre in lijst genres staat
        "max_two_sentences": 1 <= len(sentences) <= 2,                      #checkt lengte teaser
    } #Geeft bools terug. True wordt bij som gezien als 1, en False als 0

## voer hier de actie uit
client = Anthropic(api_key=settings.anthropic_api_key)
model = "claude-haiku-5-5"
genres = ["actie", "animatie", "documentaire", "drama", "horror", "komedie", "romantiek", "sciencefiction", "thriller", "oorlog"]

grading_usage = {"input": 0, "output": 0}

movies = get_movies()
all_totals = []

for movie in movies:
    teaser = maak_teaser(movie)
    #code validatie
    checks = code_checks(teaser)
    code_score = sum(checks.values()) / len(checks) * 10
    #model validatie
    model_result = grade_by_model(movie, teaser)
    #totale score
    total = (code_score + model_result["score"]) / 2
    all_totals.append(total)
    print(f"{movie.get('title')}: code={code_score:.1f} model={model_result['score']} total={total:.1f}")

average = sum(all_totals) / len(all_totals)
print(f"\nAverage over {len(all_totals)} movies: {average:.2f}")

#check de kost van het model in tokens
print(f"Beoordeling tokens: input={grading_usage['input']}, output={grading_usage['output']}")