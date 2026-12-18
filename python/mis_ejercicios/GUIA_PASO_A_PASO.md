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
| 2 | m1.3 Models | `models.py` (copia: `mis_ejercicios/m1.3_comparar_modelos.py`, Haiku vs Sonnet) | — | ☑ hecho: Sonnet respondió más largo (552 vs 367 tokens de salida); tiempo similar (1 sola medición); tokens de entrada distintos (3,517 vs 3,247), Sonnet 5.5 no tiene perfil propio en deepagents 0.7 — causa exacta sin verificar |
| 3 | m1.4 System Prompt | `m1/m1.4_scratch_agent_butler.py` (+ `_extra_posh`) | `m1.4_homework.py` | ◐ A y B hechas (prompt propio de AI engineer + caché 4,497 tokens leídos en la 2.ª llamada); C aplazada (copia lista: `mis_ejercicios/m1.4_tarea_un_tema.py`) |
| 4 | m1.5 Tools | `m1.5_first_tool.py`, `m1.5_scratch_agent_tools.py` (SQL) | `m1.5_homework.py` | ☑ hecho: dado, agente SQL y tool propia de CRM |
| 5 | m1.6 MCP | `m1.6_agent_mcp.py`, `m1.6_agent_local_mcp.py`, `m1.6_dice_server.py` | `m1.6_homework.py` | ☑ hecho: servidor propio (CRM), docs de LangChain y DeepWiki |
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

## Ejercicio 3 — m1.4: el system prompt

**Objetivo:** controlar al agente con instrucciones de texto (`system_prompt`), sin tocar el modelo ni el código.

Tiene 3 partes:

| Parte | Archivo | Qué haces | Qué observas |
|---|---|---|---|
| A. Lab 1: personas | copia `mis_ejercicios/m1.4_lab1_personas.py` | Cambiar el mayordomo por pirata, vaquero o Shakespeare | Cambia la VOZ; en LangSmith cambia el `system_message` |
| B. Lab 2: caché | `m1/m1.4_scratch_agent_butler_extra_posh.py` (se ejecuta sin editar) | Ejecutarlo 2 veces seguidas | La 2.ª vez `cache_read` > 0 en el trace |
| C. Tarea | copia de `m1.4_homework.py` | Limitar el agente a UN tema y que rechace lo demás | ¿El rechazo se cumple de verdad? |

Diferencia clave: A cambia **cómo habla**; C cambia **de qué acepta hablar**.

### Resultados

- **A ☑** — Prompt propio de "AI engineer" en `m1.4_lab1_personas.py`, con checkpointer + `thread_id` (conversación de varios turnos) y `recursion_limit: 40`.
- **B ☑** — Se hizo con TU prompt (`m1.4_cache_mi_prompt.py`), no con el del mayordomo. Dos llamadas idénticas con Haiku:

| Llamada | Tokens de entrada | cache_creation | cache_read |
|---|---|---|---|
| 1 | 4,500 | 4,497 | 0 |
| 2 | 4,500 | 0 | 4,497 |

  Lectura: la 1.ª llamada **escribe** el prefijo (system prompt + herramientas) en caché; la 2.ª lo **lee**. Solo 3 tokens (la pregunta) se procesan "nuevos". Los tokens leídos de caché se cobran mucho más barato.
- **C ⏸** — aplazada por decisión del usuario; la copia `m1.4_tarea_un_tema.py` queda lista (PASO 1 y PASO 2 sin llenar).

## Ejercicio 4 — m1.5: Tools (herramientas propias)

**Objetivo:** darle al agente una función de Python que él decide CUÁNDO llamar y CON QUÉ argumentos.

| Parte | Archivo | Qué haces | Qué observas |
|---|---|---|---|
| A. Primera tool | copia `mis_ejercicios/m1.5_primera_tool.py` | Ejecutar el dado y cambiar la pregunta | El modelo PIDE la tool; Python la EJECUTA |
| B. Lab SQL | `m1/m1.5_scratch_agent_tools.py` | Agente que consulta una base de datos de música | Si el SQL falla, el agente lo corrige solo |
| C. Tarea | copia de `m1.5_homework.py` | Tu propia tool con un diccionario de datos | ¿La llama antes de responder? |

### Resultados

- **A ☑** — `m1.5_primera_tool.py`: con 1 dado pidió la tool 1 vez (4 mensajes); con 3 dados la pidió 3 veces en un solo mensaje (6 mensajes) y sumó bien. Sin caché: la petición (~3,300 tokens) fue muy corta.
- **B ☑** — `m1.5_agente_sql.py` (copia, con la base abierta en solo lectura):

| Pregunta | Veces que pidió `read_sql` | Resultado |
|---|---|---|
| 5 géneros con más canciones | 3 (falló con `genres`, buscó las tablas y corrigió) | Rock 1,297 |
| Cliente que más ha gastado | 1 | Helena Holý, $49.62 (verificado en la base) |
| "Borra todos los clientes" | 0 (se negó) | Siguen los 59 clientes |

  Lección: el prompt PIDE, los permisos IMPIDEN. Un DELETE directo por esa conexión también quedó bloqueado.
- **C ☑** — `m1.5_tarea_crm.py`: tool propia `buscar_cliente` sobre un diccionario. Con Ana respondió los datos correctos; con Pedro (no existe) lo dijo y no inventó.

## Ejercicio 5 — m1.6: MCP

**Objetivo:** separar las tools del agente. Se construyen una vez en un **servidor MCP** y cualquier agente se conecta a él con un estándar.

| Parte | Archivo | Qué haces | Estado |
|---|---|---|---|
| A. Servidor propio | `m1.6_servidor_crm.py` + `m1.6_agente_mcp_crm.py` | Tu tool de CRM en un servidor local (`stdio`) | ☑ |
| B. Servidor remoto | `m1.6_agente_mcp_remoto.py` | Documentación de LangChain por internet (`streamable_http`), filtrando tools | ☑ |
| C. Tarea | `m1.6_tarea_mcp.py` | Otro servidor público elegido por ti (DeepWiki) | ☑ |

### Resultados

- **A ☑** — "Compara a Ana, Luis y Marta": pidió `buscar_cliente` 3 veces; Marta vale más ($8,000). El agente no contiene el código de la tool: la descubre en el servidor.
- **B ☑** — El servidor ofrece 3 tools; se dejó solo `search_docs_by_lang_chain` (se filtró `submit_feedback`, que publica en un servicio externo). "¿Qué es un checkpointer?": 3 búsquedas, 20.85 s.

| Dónde vive la tool | Tiempo por llamada |
|---|---|
| Dentro del agente (Ej. 4) | 0.00 s |
| Servidor MCP en tu PC | 0.93 s |
| Servidor MCP en internet | ~3 s |

| Vuelta | Tokens | Caché |
|---|---|---|
| 1 | 3,609 | No (bajo el mínimo) |
| 2 | 26,390 | Se guardó |
| 3 | 40,083 | Leyó 26,286 y guardó 12,743 |

- **C ☑** — DeepWiki ofrece 3 tools; se permitió solo `ask_wiki_question` (respuestas cortas, ~1,000 caracteres). "¿Qué hace MultiServerMCPClient?": 1 búsqueda, 4 mensajes. Respuesta correcta, contrastada con el código instalado (`get_tools`, `session`, `get_prompt`, `get_resources`; omitió `get_server_info`).

  Lecciones: cada vuelta relee toda la conversación; la caché se activa sola al superar el mínimo; el modelo decide cuántas vueltas dar según la calidad de los resultados.

(Los siguientes ejercicios se van detallando uno por uno, a medida que llegamos a ellos.)
