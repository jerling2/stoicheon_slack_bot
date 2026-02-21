"""Node that invokes the LLM with the current message history."""

from typing import Callable

from langchain_core.language_models import BaseChatModel

from src.states.agent_state import AgentState


def create_llm_node(llm: BaseChatModel) -> Callable:
    """Return an async node function that calls *llm* with the full message history."""

    async def llm_node(state: AgentState) -> dict:
        return {"messages": [await llm.ainvoke(state.messages)]}

    return llm_node
