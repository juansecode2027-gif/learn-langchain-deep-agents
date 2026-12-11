from deepagents import create_deep_agent

from models import model

agent = create_deep_agent(model=model)

# EXPERIMENTO C: cambia esta pregunta por otra tuya y vuelve a ejecutar
pregunta = "Explícame qué es un agente en una frase"

result = agent.invoke({"messages": [{"role": "user", "content": pregunta}]})

print("=== Respuesta (.text) ===")
print(result["messages"][-1].text)

# EXPERIMENTO A: cuántos mensajes hay y de qué tipo es cada uno
print("\n=== Experimento A: mensajes ===")
print("Cantidad de mensajes:", len(result["messages"]))
for i, msg in enumerate(result["messages"]):
    print(f"  [{i}] tipo={type(msg).__name__}")

# EXPERIMENTO B: .content en vez de .text (el contenido "crudo")
print("\n=== Experimento B: .content ===")
print(result["messages"][-1].content)
