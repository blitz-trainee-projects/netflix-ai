from anthropic import Anthropic
from config import settings
from anthropic.types import MessageParam

client = Anthropic(api_key=settings.anthropic_api_key)
model = "claude-haiku-5-5"

messages: list[MessageParam] = [
    {"role": "user", "content": "Welke film won de oscar in 2007? Antwoord in een zin."}
]

message = client.messages.create(
    model=model,
    max_tokens=500,
    messages=messages
)

print(message.content[0].text)
print(message.stop_reason)
print(message.usage)