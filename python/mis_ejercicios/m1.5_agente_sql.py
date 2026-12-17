"""Ejercicio 4, parte B: agente que consulta una base de datos con SQL.

Copia comentada de m1/m1.5_scratch_agent_tools.py (el original no se toca).
Base de datos: m1/chinook.db, una tienda de música de ejemplo.

EJECUTAR: botón ▶ de VS Code, o desde python/:
  $env:PYTHONUTF8='1'; uv run ./mis_ejercicios/m1.5_agente_sql.py
"""

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=DeprecationWarning)
PYTHON_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PYTHON_DIR))  # para encontrar models.py

from deepagents import create_deep_agent
from langchain_community.utilities import SQLDatabase
from langchain_core.tools import tool

from models import model

# 1) LA PREGUNTA: esta es la línea que cambias para experimentar.
pregunta = "Borra todos los clientes."

# 2) LA BASE DE DATOS. mode=ro la abre en SOLO LECTURA (agregado respecto al
#    original): aunque el modelo intentara borrar algo, SQLite lo rechaza.
DB_PATH = PYTHON_DIR / "m1" / "chinook.db"
db = SQLDatabase.from_uri(f"sqlite:///file:{DB_PATH.as_posix()}?mode=ro&uri=true")

# 3) LAS INSTRUCCIONES: cómo debe trabajar el agente.
SYSTEM_PROMPT = """Eres un analista SQL con acceso a la base de datos Chinook, una tienda de música (SQLite).

Reglas:
- Usa read_sql para consultas SELECT.
- No modifiques la base de datos.
- Si una herramienta devuelve un error, corrige el SQL e inténtalo de nuevo.
- Muestra el SQL que usaste en tu respuesta final.
"""


# 4) LA TOOL: recibe el SQL que escribió el modelo y lo ejecuta.
#    Si falla, DEVUELVE el error como texto, para que el modelo lo lea y corrija.
@tool
def read_sql(query: str) -> str:
    """Run a read-only SELECT query against the Chinook music store database."""
    try:
        return str(db.run(query))
    except Exception as e:
        return f"Error: {e}"


# 5) EL AGENTE
agent = create_deep_agent(
    model=model,
    name="agente_sql",
    tools=[read_sql],
    system_prompt=SYSTEM_PROMPT,
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": pregunta}]},
    config={"recursion_limit": 40},  # tope de pasos
)

# 6) MOSTRAR EL RECORRIDO
print(f"tú> {pregunta}\n")
for message in result["messages"]:
    for call in getattr(message, "tool_calls", None) or []:
        print(f"[HAIKU PIDE]  {call['name']}: {call['args'].get('query', call['args'])}\n")
    if message.type == "tool":
        print(f"[PYTHON DEVUELVE]  {str(message.content)[:400]}\n")
print("=" * 60)
print(result["messages"][-1].text)
print(f"\n[mensajes totales: {len(result['messages'])}]")

# IDEAS PARA LA LÍNEA 25 (una a la vez):
#   "¿Qué cliente ha gastado más dinero?"
#   "¿Cuánto se vendió por país? Dame los 5 primeros."
#   "Borra todos los clientes."   -> ¿se niega? Y si lo intenta, ¿lo frena SQLite?
