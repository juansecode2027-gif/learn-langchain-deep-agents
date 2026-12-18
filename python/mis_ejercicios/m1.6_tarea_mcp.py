"""Ejercicio 5, parte C (tarea de m1.6): conectar tu agente a OTRO servidor MCP.

Basado en m1/m1.6_homework.py (el original no se toca).
Llena los PASOS 1, 2 y 3, uno a la vez, ejecutando con ▶ después de cada uno.
Mientras falte el PASO 2 o el 3, el programa NO llama a Haiku (no gasta tokens).
"""

import asyncio
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=DeprecationWarning)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # para encontrar models.py

from deepagents import create_deep_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

from models import model

# PASO 1: la dirección del servidor. Elige una (ninguna pide clave):
#   DeepWiki (preguntas sobre repositorios de GitHub): https://mcp.deepwiki.com/mcp
#   X Docs   (documentación de la API de X):          https://docs.x.com/mcp
URL_SERVIDOR = "https://mcp.deepwiki.com/mcp"

# PASO 2: los nombres de las tools que permites, entre comillas y separados por comas.
#   Déjalo vacío la primera vez: el programa te mostrará la lista de tools del servidor.
PERMITIDAS = {"ask_wiki_question"}

# PASO 3: una pregunta que tenga sentido para ESE servidor.
pregunta = "En el repositorio langchain-ai/langchain-mcp-adapters, ¿qué hace MultiServerMCPClient? Responde en 5 líneas."


async def main():
    if "PASO 1" in URL_SERVIDOR:
        sys.exit("Te falta completar: PASO 1 (la dirección del servidor)")

    # Conectarse y descubrir las tools
    client = MultiServerMCPClient({"mi-servidor": {"transport": "streamable_http", "url": URL_SERVIDOR}})
    tools = await client.get_tools()
    print(f"El servidor ofrece {len(tools)} tool(s):")
    for t in tools:
        print(f"  - {t.name}  (datos que pide: {list(t.args)})")
        print(f"      {t.description[:110]}...")

    if not PERMITIDAS:
        sys.exit("\nTe falta completar: PASO 2 (elige de la lista qué tools permites)")
    if "PASO 3" in pregunta:
        sys.exit("\nTe falta completar: PASO 3 (tu pregunta)")

    # Filtrar: solo las tools que tú permitiste
    tools = [t for t in tools if t.name in PERMITIDAS]
    print(f"\nEl agente recibe: {[t.name for t in tools]}")
    if not tools:
        sys.exit("Ningún nombre de PERMITIDAS coincide con la lista. Revisa cómo los escribiste.")

    agent = create_deep_agent(model=model, name="agente_tarea_mcp", tools=tools)
    result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": pregunta}]},
        config={"recursion_limit": 40},  # tope de pasos
    )

    print(f"\ntú> {pregunta}\n")
    for message in result["messages"]:
        for call in getattr(message, "tool_calls", None) or []:
            print(f"[HAIKU PIDE]  {call['name']}({call['args']})")
        if message.type == "tool":
            print(f"[EL SERVIDOR DEVUELVE]  {len(message.text)} caracteres\n")
    print("=" * 60)
    print(result["messages"][-1].text)
    print(f"\n[mensajes totales: {len(result['messages'])}]")


asyncio.run(main())
