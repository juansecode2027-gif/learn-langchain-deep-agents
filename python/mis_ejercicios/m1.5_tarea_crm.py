"""Ejercicio 4, parte C (tarea de m1.5): TU propia tool, con un mini CRM.

Basado en m1/m1.5_homework.py (el original no se toca).
Llena los PASOS 1, 2 y 3. Los datos y el resto ya están listos.

EJECUTAR: botón ▶ de VS Code.
"""

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=DeprecationWarning)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # para encontrar models.py

from deepagents import create_deep_agent
from langchain_core.tools import tool

from models import model

# LOS DATOS: un diccionario con clientes ficticios. La clave va en minúsculas.
CLIENTES = {
    "ana": {"empresa": "Café Andino", "etapa": "negociación", "valor_usd": 5000},
    "luis": {"empresa": "TecnoSur", "etapa": "primer contacto", "valor_usd": 1200},
    "marta": {"empresa": "Flores del Valle", "etapa": "ganado", "valor_usd": 8000},
}


@tool
def buscar_cliente(nombre: str) -> str:
    """Busca un cliente del CRM por su nombre y devuelve su empresa, etapa de venta y valor en dólares. Úsala siempre que pregunten por un cliente."""
    cliente = CLIENTES.get(nombre.lower())
    if cliente is None:
        return f"No existe el cliente {nombre}. Clientes disponibles: {list(CLIENTES)}"
    return str(cliente)


# PASO 3: escribe las instrucciones del agente.
SYSTEM_PROMPT = """Eres un asistente de ventas amable y breve. Usa buscar_cliente antes de responder sobre un cliente. Si el cliente no existe, dilo y no inventes datos."""

# LA PREGUNTA: cámbiala para experimentar.
pregunta = "¿En qué etapa está Ana y cuánto vale su negocio?"

# Aviso si falta algún paso (así no gastas tokens por error).
faltan = [
    paso
    for paso, texto in (
        ("PASO 1", buscar_cliente.description),
        ("PASO 2", buscar_cliente.invoke({"nombre": "ana"})),
        ("PASO 3", SYSTEM_PROMPT),
    )
    if paso in texto
]
if faltan:
    sys.exit(f"Te falta completar: {', '.join(faltan)}")

agent = create_deep_agent(
    model=model,
    name="agente_crm",
    tools=[buscar_cliente],
    system_prompt=SYSTEM_PROMPT,
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": pregunta}]},
    config={"recursion_limit": 40},  # tope de pasos
)

print(f"tú> {pregunta}\n")
for message in result["messages"]:
    for call in getattr(message, "tool_calls", None) or []:
        print(f"[HAIKU PIDE]  {call['name']}({call['args']})")
    if message.type == "tool":
        print(f"[PYTHON DEVUELVE]  {message.content}")
print("=" * 60)
print(result["messages"][-1].text)
print(f"\n[mensajes totales: {len(result['messages'])}]")
