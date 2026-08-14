import httpx
from langgraph.graph import END, START, StateGraph

from app.config import settings
from app.graph.state import AgentState


def retrieve_node(state: AgentState) -> dict:
    query = state["query"]
    response = httpx.post(
        f"{settings.retrieval_url}/search",
        json={"query": query},
        timeout=30,
    )
    response.raise_for_status()
    results = response.json()["results"]
    return {"context": results}


def generate_node(state: AgentState) -> dict:
    query = state["query"]
    context = "\n\n".join(state["context"])
    prompt = (
        "Answer using ONLY this context.\n\n"
        f"Context:\n{context}\n\n"
        f"Question:\n{query}\n\n"
        "If the context does not contain the answer, say you do not know."
    )
    response = httpx.post(
        f"{settings.llm_gateway_url}/generate",
        json={"prompt": prompt},
        timeout=30,
    )
    response.raise_for_status()
    answer = response.json()["answer"]
    return {"answer": answer}


def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("generate", generate_node)
    graph.add_edge(START, "retrieve")
    graph.add_edge("retrieve", "generate")
    graph.add_edge("generate", END)
    return graph.compile()


agent_graph = build_graph()

