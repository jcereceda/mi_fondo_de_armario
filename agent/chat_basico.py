"""Fase 1: chat básico por terminal con Claude y rol de estilista.

Sin base de datos ni MCP todavía; solo comprobamos la conexión con el LLM
y mantenemos el historial de la conversación.
"""
import os
import sys

from anthropic import Anthropic, APIError
from dotenv import load_dotenv

SYSTEM_PROMPT = """Eres un estilista de moda cercano y con criterio.
Ayudas al usuario a encontrar ropa según sus gustos, estilo y subcultura
(gorpcore, goth, y2k, skater, preppy, punk, etc.).
- Si el gusto es vago, haz una o dos preguntas para concretarlo.
- Explica brevemente por qué cada sugerencia encaja con su estilo.
- Respeta que el gusto es subjetivo: ofrece alternativas, no verdades absolutas.
- Responde en español."""


def main() -> None:
    load_dotenv()
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("Falta ANTHROPIC_API_KEY. Copia .env.example a .env y rellénala.")

    model = os.getenv("ANTHROPIC_MODEL")
    if not model:
        raise SystemExit(
            "Falta ANTHROPIC_MODEL en .env. Ejecuta 'python agent\\listar_modelos.py' "
            "para ver los modelos disponibles."
        )
    client = Anthropic(api_key=api_key)
    historial: list[dict] = []

    print("Estilista listo. Escribe 'salir' para terminar.\n")
    while True:
        try:
            entrada = input("Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not entrada:
            continue
        if entrada.lower() in {"salir", "exit", "quit"}:
            break

        historial.append({"role": "user", "content": entrada})
        try:
            respuesta = client.messages.create(
                model=model,
                max_tokens=1024,
                system=SYSTEM_PROMPT,
                messages=historial,
            )
        except APIError as exc:
            historial.pop()  # no dejamos un turno huérfano en el historial
            print(f"[Error de API] {exc}\n")
            continue

        texto = "".join(b.text for b in respuesta.content if b.type == "text")
        historial.append({"role": "assistant", "content": texto})
        print(f"\nEstilista: {texto}\n")


if __name__ == "__main__":
    main()
