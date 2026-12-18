"""Lista los modelos disponibles para tu API key de Anthropic."""
import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

for modelo in client.models.list(limit=50):
    print(f"{modelo.id}  -  {modelo.display_name}")
