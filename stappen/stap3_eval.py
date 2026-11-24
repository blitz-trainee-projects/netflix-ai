from netflix_api import get_movies
import json

#file structure niet geoptimaliseerd
from stap3_teaser import add_user_message, maak_teaser
from stap3_teaser import add_assistant_message
from stap3_teaser import chat

from anthropic import Anthropic
from config import settings
from anthropic.types import MessageParam


def grade_by_model(test_case, output):
    """Check op spoilers en toon"""
    # Create evaluation prompt
    eval_prompt = f"""
    You are a film expert. Evaluate whether the teaser and genre of the following film are appropriate.
    The teaser should not contain spoilers, and the language and style of the teaser should be appropriate for the minimum age

    Teaser: {test_case["teaser"]}
    Solution: {output}

    Provide your evaluation as a structured JSON object with:
    - "strengths": An array of 1-3 key strengths
    - "weaknesses": An array of 1-3 key areas for improvement  
    - "reasoning": A concise explanation of your assessment
    - "score": A number between 1-10
    """

    messages = []
    add_user_message(messages, eval_prompt)
    add_assistant_message(messages, "```json") ## manier om JSON als output te garanderen

    eval_text = chat(messages, stop_sequences=["```"])
    return json.loads(eval_text)


def validate_json(text):
    try:
        json.loads(text.strip())
        return 10
    except json.JSONDecodeError:
        return 0

def validate_both_fields(text):
    if ("teaser" in text) and ("genre" in text): #werk niet zo, gaat uit van Json formatting
        return 10
    else:
        return 0

def validate_genre(text):
    genre_list = []
    if text.get("genre") in genre_list:
        return 10
    else:
        return 0

def validate_length(text):
    number_sentences = text.count(".")
    if number_sentences==2:
        return 10
    else:
        return 0

## voer hier de actie uit
client = Anthropic(api_key=settings.anthropic_api_key)
model = "claude-haiku-5-5"

movies = get_movies()
all_totals = []

for movie in movies:
    messages: list[MessageParam] = []
    add_user_message(messages, movie)
    teaser = maak_teaser(movie)
    #validate the answer
    grade =