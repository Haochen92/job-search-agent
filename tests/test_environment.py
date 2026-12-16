"""Checks that the environment is installed and LangGraph can run a graph."""

from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    count: int


def add_one(state: State) -> dict:
    return {"count": state["count"] + 1}


def test_a_one_node_graph_runs():
    builder = StateGraph(State)
    builder.add_node("add_one", add_one)
    builder.add_edge(START, "add_one")
    builder.add_edge("add_one", END)
    graph = builder.compile()

    assert graph.invoke({"count": 1}) == {"count": 2}
