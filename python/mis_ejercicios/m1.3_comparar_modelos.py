"""Ejercicio 2 (m1.3 Models): mismo agente, misma pregunta, dos modelos.

No edita models.py: importa los dos modelos que ya define
(`model` = Haiku 4.5, `strong_model` = Sonnet 5.5) y crea un agente con cada uno.
"""
import time

from deepagents import create_deep_agent

from models import model, strong_model

# Cambia la pregunta si quieres (mantén las comillas).
pregunta = "Tengo 3 cajas. Una dice 'manzanas', otra 'naranjas' y otra 'mezcla'. TODAS las etiquetas están mal. Puedo sacar una sola fruta de una sola caja, sin mirar dentro. ¿De qué caja la saco y cómo deduzco el contenido de las tres? Responde en máximo 6 líneas."

for nombre, llm in (("Haiku (model)", model), ("Sonnet (strong_model)", strong_model)):
    agent = create_deep_agent(model=llm)

    inicio = time.time()
    result = agent.invoke({"messages": [{"role": "user", "content": pregunta}]})
    segundos = time.time() - inicio

    respuesta = result["messages"][-1]
    uso = getattr(respuesta, "usage_metadata", None) or {}

    print("=" * 70)
    print(f"MODELO: {nombre}")
    print(f"Tiempo: {segundos:.1f} s")
    print(f"Tokens entrada: {uso.get('input_tokens', '?')}  |  salida: {uso.get('output_tokens', '?')}")
    print(f"Largo de la respuesta: {len(respuesta.text)} caracteres")
    print("-" * 70)
    print(respuesta.text)
