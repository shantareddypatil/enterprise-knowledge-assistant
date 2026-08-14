from typing import TypedDict


class AgentState(TypedDict):
    query: str
    context: list[str]
    answer: str

