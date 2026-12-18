"""Ejercicio 5, parte A: agente que usa tu tool a través de MCP.

Basado en m1/m1.6_agent_local_mcp.py (el original no se toca).
EJECUTAR ESTE ARCHIVO con ▶. Él solo enciende m1.6_servidor_crm.py.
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

# LA PREGUNTA: esta es la línea que cambias para experimentar.
pregunta = "Compara a Ana, Luis y Marta. ¿Quién vale más?"

SYSTEM_PROMPT = """Eres un asistente de ventas amable y breve. Usa buscar_cliente antes de responder sobre un cliente. Si el cliente no existe, dilo y no inventes datos."""

SERVIDOR = Path(__file__).parent / "m1.6_servidor_crm.py"


async def main():
    # 1) LA CONEXIÓN: dónde está el servidor y cómo hablar con él.
    client = MultiServerMCPClient({
        "crm": {
            "transport": "stdio",  # el servidor corre en tu propia PC
            "command": sys.executable,  # el mismo Python que ejecuta este archivo
            "args": [str(SERVIDOR)],
        }
    })

    # 2) DESCUBRIR: le pregunta al servidor qué tools ofrece.
    tools = await client.get_tools()
    print("Tools que ofrece el servidor:", [t.name for t in tools])

    # 3) EL AGENTE: igual que siempre. No sabe que la tool viene de otro programa.
    agent = create_deep_agent(
        model=model, name="agente_mcp_crm", tools=tools, system_prompt=SYSTEM_PROMPT
    )
    result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": pregunta}]},
        config={"recursion_limit": 40},  # tope de pasos
    )

    # 4) MOSTRAR EL RECORRIDO
    print(f"\ntú> {pregunta}\n")
    for message in result["messages"]:
        for call in getattr(message, "tool_calls", None) or []:
            print(f"[HAIKU PIDE]  {call['name']}({call['args']})")
        if message.type == "tool":
            print(f"[EL SERVIDOR DEVUELVE]  {message.text}")
    print("=" * 60)
    print(result["messages"][-1].text)
    print(f"\n[mensajes totales: {len(result['messages'])}]")


asyncio.run(main())
