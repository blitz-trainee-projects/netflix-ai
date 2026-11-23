from anthropic import Anthropic
from config import settings
from anthropic.types import MessageParam

client = Anthropic(api_key=settings.anthropic_api_key)
model = "claude-haiku-5-5"

def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


def chat(messages, system=None, temperature=1.0):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": 1.0
    }
    if system:
        params["system"] = system

    message = client.messages.create(**params)
    return message.content[0].text

system = """
Je bent een Netflix medewerker die vragen over films en series beantwoord.
Praat alleen over films en series.
Zeg het vriendelijk als iemand ergens anders over vraagt.
"""

messages: list[MessageParam] = []

while True:
    question = input()
    if question == 'stop':
        break
    add_user_message(messages, question)
    answer = chat(messages,system=system)
    print(answer)
    add_assistant_message(messages, answer)

    #question = input()
    #if question == 'stop':
    #    break
    #answer = chat([{"role": "user", "content": question}],system=system)
    #print(answer)