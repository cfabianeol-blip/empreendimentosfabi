import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ServerError


load_dotenv()

MODEL_NAME = "gemini-3.8-flash"
FALLBACK_MODEL_NAME = "gemini-3.5-flash-lite"


def perguntar_gemini(prompt: str) -> str:
    """Envia uma pergunta ao Gemini e retorna a resposta em texto."""
    api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Chave GOOGLE_GEMINI_API_KEY não encontrada. Confira o arquivo .env."
        )

    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(attempts=1)
        ),
    )

    try:
        response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    except ServerError as error:
        if getattr(error, "code", None) != 503:
            raise
        try:
            response = client.models.generate_content(
                model=FALLBACK_MODEL_NAME,
                contents=prompt,
            )
        except ServerError as fallback_error:
            if getattr(fallback_error, "code", None) != 503:
                raise
            raise RuntimeError(
                "Os modelos estão temporariamente sobrecarregados. Tente novamente daqui a pouco."
            ) from fallback_error

    if not response.text:
        raise RuntimeError("O Gemini retornou uma resposta vazia. Tente outra pergunta.")
    return response.text


if __name__ == "__main__":
    pergunta = input("Qual a sua pergunta? ").strip()
    if pergunta:
        try:
            print("\n--- RESPOSTA DO GEMINI ---")
            print(perguntar_gemini(pergunta))
        except (RuntimeError, ServerError) as error:
            print(f"Não foi possível obter a resposta: {error}")
