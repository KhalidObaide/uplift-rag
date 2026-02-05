from functools import lru_cache

from openai import OpenAI

from .config import get_settings


@lru_cache
def client() -> OpenAI:
    return OpenAI(api_key=get_settings().openai_api_key)


def chat(system: str, user: str, temperature: float = 0.0) -> str:
    resp = client().chat.completions.create(
        model=get_settings().generation_model,
        temperature=temperature,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )
    return (resp.choices[0].message.content or "").strip()
