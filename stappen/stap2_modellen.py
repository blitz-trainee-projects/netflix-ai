from anthropic import Anthropic
from config import settings
from anthropic.types import MessageParam
from netflix_api import get_movies
import time

client = Anthropic(api_key=settings.anthropic_api_key)

movies = get_movies()
movie = get_movies()[0].get("title")

messages: list[MessageParam] = [
    {"role": "user", "content": f"Geef een wervende beschrijving van 3 zinnen voor de film: {movie}"}
]


start = time.perf_counter()
message_haiku = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    messages=messages
)
print(message_haiku.content[0].text)
end = time.perf_counter()
print(end - start)
print(message_haiku.usage)

start = time.perf_counter()
message_sonnet = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1000,
    messages=messages
)
print(message_sonnet.content[0].text)
end = time.perf_counter()
print(end - start)
print(message_sonnet.usage)

start = time.perf_counter()
message_opus = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1000,
    messages=messages
)

print(message_opus.content[1].text)
end = time.perf_counter()
print(end - start)
print(message_opus.usage)