"""Ejercicio 5, parte B: agente conectado a un servidor MCP REMOTO (de otros).

Copia comentada de m1/m1.6_agent_mcp.py (el original no se toca).
Servidor: la documentación oficial de LangChain, por internet. Sin clave.

EJECUTAR: botón ▶ de VS Code.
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
pregunta = "¿Qué es un checkpointer en LangGraph?"


async def main():
    # 1) LA CONEXIÓN: ahora es una dirección de internet, no un archivo tuyo.
    client = MultiServerMCPClient({
        "docs-langchain": {
            "transport": "streamable_http",  # por internet (en la parte A era "stdio")
            "url": "https://docs.langchain.com/mcp",
        }
    })

    # 2) DESCUBRIR: ¿qué tools ofrece este servidor que NO hiciste tú?
    tools = await client.get_tools()
    print(f"El servidor ofrece {len(tools)} tool(s):")
    for t in tools:
        print(f"  - {t.name}: {t.description[:80]}...")

    # 3) FILTRAR: solo le damos al agente las tools que queremos que use.
    PERMITIDAS = {"search_docs_by_lang_chain"}
    tools = [t for t in tools if t.name in PERMITIDAS]
    print(f"\nDespués del filtro, el agente recibe: {[t.name for t in tools]}")

    # 4) EL AGENTE: igual que siempre.
    agent = create_deep_agent(model=model, name="agente_mcp_remoto", tools=tools)
    result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": pregunta}]},
        config={"recursion_limit": 40},  # tope de pasos
    )

    # 5) MOSTRAR EL RECORRIDO
    print(f"\ntú> {pregunta}\n")
    for message in result["messages"]:
        for call in getattr(message, "tool_calls", None) or []:
            print(f"[HAIKU PIDE]  {call['name']}({call['args']})")
        if message.type == "tool":
            texto = message.text
            print(f"[EL SERVIDOR DEVUELVE]  {len(texto)} caracteres. Inicio: {texto[:150]!r}...\n")
    print("=" * 60)
    print(result["messages"][-1].text)
    print(f"\n[mensajes totales: {len(result['messages'])}]")


asyncio.run(main())
