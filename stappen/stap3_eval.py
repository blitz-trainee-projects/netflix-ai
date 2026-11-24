from netflix_api import get_movies
import json

#file structure niet geoptimaliseerd
from stap3_teaser import add_user_message
from stap3_teaser import add_assistant_message
from stap3_teaser import chat

def grade_by_model(test_case, output):
    """Check op spoilers en toon"""
    # Create evaluation prompt
    eval_prompt = f"""
    You are an expert code reviewer. Evaluate this AI-generated solution.

    Task: {test_case["task"]}
    Solution: {output}

    Provide your evaluation as a structured JSON object with:
    - "strengths": An array of 1-3 key strengths
    - "weaknesses": An array of 1-3 key areas for improvement  
    - "reasoning": A concise explanation of your assessment
    - "score": A number between 1-10
    """

    messages = []
    add_user_message(messages, eval_prompt)
    add_assistant_message(messages, "```json") ##Dit werk wss niet in deze versie van Claude

    eval_text = chat(messages, stop_sequences=["```"]) ##Dit werk wss niet in deze versie van Claude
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
movies = get_movies()

for movie in movies:
    pass