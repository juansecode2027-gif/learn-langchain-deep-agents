# Guía paso a paso — Módulo 1 (Introduction to Deep Agents)

Cómo trabajamos cada ejercicio (siempre igual):

1. **Leer** la lección y el código del laboratorio.
2. **Predecir**: antes de ejecutar, escribir qué crees que va a pasar.
3. **Ejecutar** desde la carpeta `python` con `PYTHONUTF8=1` (Windows).
4. **Observar**: comparar con lo que predijiste.
5. **Modificar** una cosa pequeña en una COPIA (carpeta `mis_ejercicios/`) y ver qué cambia.
6. **Tarea (`*_homework.py`)**: intentarla sin mirar `*_filled.py`; comparar al final.

Reglas: los originales del curso no se editan. Nunca se pegan claves en chats ni capturas.

Comando base (PowerShell, desde la raíz del curso):

```
cd python
$env:PYTHONUTF8='1'; uv run ./m1/ARCHIVO.py
```

## Orden de ejercicios

| # | Lección | Laboratorio | Tarea | Estado |
|---|---|---|---|---|
| 1 | m1.2 Running a Deep Agent | `m1/m1.2_scratch_agent.py` (copia: `mis_ejercicios/m1.2_copia.py`) | — | ☑ hecho: 2 mensajes (HumanMessage + AIMessage); `.text` = string, `.content` = lista de bloques |
| 2 | m1.3 Models | `models.py` (leer y cambiar de modelo) | — | ☐ |
| 3 | m1.4 System Prompt | `m1/m1.4_scratch_agent_butler.py` (+ `_extra_posh`) | `m1.4_homework.py` | ☐ |
| 4 | m1.5 Tools | `m1.5_first_tool.py`, `m1.5_scratch_agent_tools.py` (SQL) | `m1.5_homework.py` | ☐ |
| 5 | m1.6 MCP | `m1.6_agent_mcp.py`, `m1.6_agent_local_mcp.py`, `m1.6_dice_server.py` | `m1.6_homework.py` | ☐ |
| 6 | m1.7 Messages/Threads/Checkpointers | `m1.7_messages_threads_checkpointers.py` | `m1.7_homework.py` | ☑ lab hecho (copia en `mis_ejercicios/`) |
| 7 | m1.8 HITL | `m1.8_hitl.py`, `m1.8_hitl_respond.py` | `m1.8_homework.py` | ☐ |
| 8 | m1.9 Práctica final | `m1/Practice/judge_card_practice.py` (ruta según la lección) | 6 TODOs | ☐ |

## Ejercicio 1 — m1.2: tu primer deep agent

**Objetivo:** ejecutar el agente más pequeño posible y entender qué devuelve.

**Archivo:** `python/m1/m1.2_scratch_agent.py` (5 líneas útiles).

**Qué hace cada línea:**
- `create_deep_agent(model=model)` → crea el agente: un modelo + el harness de deepagents.
- `agent.invoke({"messages": [...]})` → le manda UN mensaje de usuario y espera la respuesta final.
- `result["messages"][-1].text` → el último mensaje de la lista, como texto.

**Pasos:**
1. Predicción: ¿qué responderá a "What is an LLM?" y cuántos mensajes tendrá `result["messages"]`?
2. Ejecutar: `$env:PYTHONUTF8='1'; uv run ./m1/m1.2_scratch_agent.py`
3. Comparar con la salida esperada de la lección (definición de LLM con lista de características).
4. Copia en `mis_ejercicios/m1.2_copia.py` y probar:
   - a) imprimir `len(result["messages"])` y el tipo de cada mensaje;
   - b) imprimir `result["messages"][-1].content` en vez de `.text`;
   - c) cambiar la pregunta.
5. Si algo falla: `Failed to spawn` = carpeta equivocada (usa `cd python`); `ModuleNotFoundError` = no usaste `uv run`.

**Criterio de éxito:** ves la respuesta del modelo y sabes explicar qué es `result`.

(Los siguientes ejercicios se van detallando uno por uno, a medida que llegamos a ellos.)
