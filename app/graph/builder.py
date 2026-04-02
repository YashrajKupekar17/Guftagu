from langgraph.graph import StateGraph

from app.models.state import DinnerState
from app.graph.nodes.writer import writer_node, wait_for_user_node
from app.graph.nodes.dialogue import dialogue_writer_node
from app.graph.nodes.actor import actor_node
from app.graph.routing import route_after_actor


def build_graph() -> StateGraph:
    graph = StateGraph(DinnerState)

    # Add nodes
    graph.add_node("writer", writer_node)
    graph.add_node("dialogue_writer", dialogue_writer_node)
    graph.add_node("actor", actor_node)
    graph.add_node("wait_for_user", wait_for_user_node)

    # Wire edges
    graph.set_entry_point("writer")
    graph.add_edge("writer", "dialogue_writer")
    graph.add_edge("dialogue_writer", "actor")
    graph.add_conditional_edges("actor", route_after_actor)
    graph.add_edge("wait_for_user", "writer")

    return graph


def compile_graph(checkpointer=None):
    graph = build_graph()
    return graph.compile(checkpointer=checkpointer)
