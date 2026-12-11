from deepagents import create_deep_agent
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import MemorySaver

from models import model

agent = create_deep_agent(
    model=model,
    checkpointer=MemorySaver(),
)

thread_a: RunnableConfig = {"configurable": {"thread_id": "m1-7-thread-a"}}
thread_b: RunnableConfig = {"configurable": {"thread_id": "m1-7-thread-b"}}

result = agent.invoke(
    {"messages": [{"role": "user", "content": "Remember that my favorite colour is blue."}]},
    config=thread_a,
)
print("Thread A, turn 1:")
print(result["messages"][-1].text)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What is my favorite colour?"}]},
    config=thread_a,
)
print("\nThread A, turn 2:")
print(result["messages"][-1].text)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What is my favorite colour?"}]},
    config=thread_b,
)
print("\nThread B, turn 1:")
print(result["messages"][-1].text)

# --- AGREGADO EN LA COPIA: historial de checkpoints (lo que la demo no mostró) ---
for nombre, cfg in (("A", thread_a), ("B", thread_b)):
    print(f"\n=== Checkpoints del thread {nombre} (del más reciente al más antiguo) ===")
    for snap in agent.get_state_history(cfg):
        msgs = snap.values.get("messages", [])
        print(
            f"checkpoint={snap.config['configurable']['checkpoint_id'][:8]}... "
            f"mensajes={len(msgs)} siguiente_nodo={snap.next}"
        )
