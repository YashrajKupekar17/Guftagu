from langgraph.graph import END

from app.models.state import DinnerState


def route_after_actor(state: DinnerState) -> str:
    next_turn = state["writer_output"]["next_turn"]
    if next_turn == "end":
        return END
    if next_turn == "user":
        return "wait_for_user"
    return "writer"  # "npc" — another family member speaks
