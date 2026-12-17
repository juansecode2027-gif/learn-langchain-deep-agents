"""Ejercicio 4, parte A: tu primera tool (copia comentada de m1/m1.5_first_tool.py).

EJECUTAR (desde la carpeta python/)
  $env:PYTHONUTF8='1'; uv run ./mis_ejercicios/m1.5_primera_tool.py
  (o el botón ▶ de VS Code)
"""

import random
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=DeprecationWarning)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # para encontrar models.py

from deepagents import create_deep_agent
from langchain_core.tools import tool

from models import model


# 1) LA TOOL: una función normal de Python + el decorador @tool.
#    - El NOMBRE (roll_dice), el DOCSTRING (la frase entre comillas) y los
#      PARÁMETROS (sides: int) son lo que el modelo lee para decidir si la usa.
#    - El modelo NUNCA ejecuta este código: solo pide "llama roll_dice con sides=20".
@tool
def roll_dice(sides: int = 6) -> int:
    """Roll a die with the given number of sides and return the result."""
    return random.randint(1, sides)


# 2) EL AGENTE: tools=[...] SUMA tu tool a las que ya trae (ls, read_file, task...).
agent = create_deep_agent(
    model=model,
    tools=[roll_dice],
)

# 3) LA PREGUNTA: cámbiala para experimentar (abajo hay ideas).
pregunta = "Lanza 3 dados de 6 caras y súmalos."

result = agent.invoke({"messages": [{"role": "user", "content": pregunta}]})

# 4) MOSTRAR EL RECORRIDO: qué pidió el modelo, qué devolvió la tool, y la respuesta.
print(f"tú>              {pregunta}\n")
for message in result["messages"]:
    for call in getattr(message, "tool_calls", None) or []:
        print(f"El modelo pidió: {call['name']}({call['args']})")
    if message.type == "tool":
        print(f"La tool devolvió: {message.content}")
print(f"\nRespuesta final: {result['messages'][-1].text}")
print(f"[mensajes totales: {len(result['messages'])}]")

# IDEAS PARA CAMBIAR LA PREGUNTA (una a la vez):
#   "Lanza 3 dados de 6 caras y súmalos."   -> ¿pide la tool 3 veces?
#   "¿Qué es un dado?"                       -> ¿la usa aunque no haga falta?
#   "Lanza un dado de 1000 caras."           -> ¿respeta el número?
