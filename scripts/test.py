from anthropic import Anthropic

from config import settings

client = Anthropic(api_key=settings.anthropic_api_key)
for model in client.models.list():
    print(model.id)