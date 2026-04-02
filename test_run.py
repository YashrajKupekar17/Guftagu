"""Quick test: run the Rastogi dinner for a few turns."""
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command

from app.families.loader import get_family
from app.graph.builder import compile_graph

family = get_family("rastogi")
checkpointer = MemorySaver()
graph = compile_graph(checkpointer=checkpointer)

initial_state = {
    "family_id": "rastogi",
    "storyline": [b.model_dump() for b in family.beats],
    "characters": [c.model_dump() for c in family.characters],
    "story_log": [],
    "conversations": [],
    "current_beat": 1,
    "turn_count": 1,
    "writer_output": {},
    "dialogue_output": {},
}

config = {"configurable": {"thread_id": "test-1"}}

print("=== Starting Rastogi dinner ===\n")

# First invocation — runs until it hits interrupt (user turn) or ends
result = graph.invoke(initial_state, config)

# Loop: when interrupted, provide user input and resume
for i in range(5):
    state = graph.get_state(config)
    if not state.next:
        print("\n=== Dinner ended ===")
        break

    user_input = input("\n> Your turn (type in Hindi/English): ")
    result = graph.invoke(Command(resume=user_input), config)
else:
    print("\n=== Test limit reached ===")
