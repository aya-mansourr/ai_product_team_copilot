import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY")

print("API key loaded:", bool(OLLAMA_API_KEY))
print("Key starts with:", OLLAMA_API_KEY[:4] if OLLAMA_API_KEY else "NONE")