from google import genai
from google.genai import types

from app.config import GEMINI_API_KEY, GEMINI_MODEL
from app.esquemas import InterpretacaoGemini

# Cria a conexão com o Gemini.
cliente = genai.Client(api_key=GEMINI_API_KEY)


def consultar_gemini(mensagem: str) -> InterpretacaoGemini:
    resposta = cliente.models.generate_content(
        model=GEMINI_MODEL,
        contents=mensagem,
        config=types.GenerateContentConfig(
            response_mime_type="application/json", response_schema=InterpretacaoGemini
        ),
    )

    # Valida o JSON recebido usando o Pydantic.
    resultado = InterpretacaoGemini.model_validate_json(resposta.text)

    return resultado
