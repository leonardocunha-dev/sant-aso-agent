import os

from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

# Lê as configurações do Gemini.
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")
