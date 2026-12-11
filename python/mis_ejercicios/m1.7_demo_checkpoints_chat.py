"""Demo propia en terminal: chat + línea de tiempo de checkpoints.

Comandos:
  /historial   muestra la línea de tiempo (numerada, de antigua a reciente)
  /volver N    el próximo mensaje se envía DESDE el checkpoint N (time travel)
  /nuevo       empieza un thread nuevo (conversación sin memoria previa)
  /salir       termina
"""
import uuid

from deepagents import create_deep_agent
from langgraph.checkpoint.memory import MemorySaver

from models import model

agent = create_deep_agent(model=model, checkpointer=MemorySaver())


def nuevo_thread():
    return {"configurable": {"thread_id": f"demo-{uuid.uuid4().hex[:6]}"}}


def mostrar_timeline(cfg):
    """Devuelve la lista de checkpoints (antiguo -> reciente) y la imprime."""
    snaps = list(reversed(list(agent.get_state_history(cfg))))
    print(f"\n--- Checkpoint Timeline (thread {cfg['configurable']['thread_id']}) ---")
    for i, s in enumerate(snaps):
        n = len(s.values.get("messages", []))
        print(f"  [{i}] mensajes={n}  siguiente={s.next}")
    print("-" * 50)
    return snaps


cfg = nuevo_thread()
desde = None  # config de un checkpoint antiguo, si el usuario pidió /volver
print(__doc__)

while True:
    texto = input("\ntú> ").strip()
    if not texto:
        continue
    if texto == "/salir":
        break
    if texto == "/nuevo":
        cfg, desde = nuevo_thread(), None
        print("Thread nuevo.")
        continue
    if texto == "/historial":
        mostrar_timeline(cfg)
        continue
    if texto.startswith("/volver"):
        snaps = mostrar_timeline(cfg)
        try:
            n = int(texto.split()[1])
            desde = snaps[n].config
            print(f"OK: el próximo mensaje parte del checkpoint [{n}].")
        except (IndexError, ValueError):
            print("Uso: /volver N  (N = número del historial)")
        continue

    usar = desde or cfg
    result = agent.invoke({"messages": [{"role": "user", "content": texto}]}, config=usar)
    desde = None
    print(f"agente> {result['messages'][-1].text}")
    mostrar_timeline(cfg)
