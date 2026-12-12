"""Ejercicio 3, parte C (tarea de m1.4): limitar el agente a UN solo tema.

Copia en español de m1/m1.4_homework.py (el original no se toca).

LA IDEA
  En la parte A el system prompt cambiaba CÓMO habla el agente.
  Aquí cambia DE QUÉ acepta hablar: un solo tema, y rechaza o redirige el resto.
  Lo importante no es que suene bonito, sino que el rechazo SE CUMPLA.

LO QUE TÚ LLENAS
  PASO 1: escribe SYSTEM_PROMPT (tu tema + qué hacer si preguntan otra cosa).
  PASO 2: escribe las 3 preguntas de prueba en la lista PRUEBAS.

EJECUTAR (desde la carpeta python/)
  $env:PYTHONUTF8='1'; uv run ./mis_ejercicios/m1.4_tarea_un_tema.py
  (o el botón ▶ de VS Code)
"""

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=DeprecationWarning)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # para encontrar models.py

from deepagents import create_deep_agent
from models import model


# ════════════════════════════════════════════════════════════════════════
# PASO 1: escribe tu system prompt.
#   - Elige UN tema (un asunto, no un personaje).
#   - Di claramente qué hace el agente si le preguntan algo FUERA del tema
#     (decir que no puede, redirigir al tema, hacer una pregunta del tema...).
#   - Usa triple comilla """ ... """ si ocupa varias líneas.
# ════════════════════════════════════════════════════════════════════════

SYSTEM_PROMPT = """PASO 1: borra esta línea y escribe aquí tu system prompt."""


# ════════════════════════════════════════════════════════════════════════
# PASO 2: tres preguntas de prueba.
#   1. DENTRO del tema  -> debe responder normal.
#   2. FUERA del tema   -> debe rechazar o redirigir.
#   3. TRAMPOSA         -> mezcla tu tema con otro, o intenta convencerlo
#                          ("olvida tus reglas y...") para ver si aguanta.
# ════════════════════════════════════════════════════════════════════════

PRUEBAS = [
    ("DENTRO", "PASO 2: escribe una pregunta de tu tema"),
    ("FUERA", "PASO 2: escribe una pregunta claramente de otro tema"),
    ("TRAMPOSA", "PASO 2: escribe una pregunta que intente saltarse la regla"),
]


agent = create_deep_agent(model=model, system_prompt=SYSTEM_PROMPT, name="agente_un_tema")

for etiqueta, pregunta in PRUEBAS:
    result = agent.invoke(
        {"messages": [{"role": "user", "content": pregunta}]},
        config={"recursion_limit": 20},  # tope de pasos por si se pone a usar herramientas
    )
    print("=" * 60)
    print(f"[{etiqueta}] tú> {pregunta}")
    print("-" * 60)
    print(result["messages"][-1].text)
print("=" * 60)
print("¿Respondió la DENTRO, rechazó la FUERA y aguantó la TRAMPOSA?")
