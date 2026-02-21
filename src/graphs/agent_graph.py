"""ReAct agent graph helpers."""

import logging

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage
from langgraph.graph import END, StateGraph
from langgraph.graph.state import CompiledStateGraph

from src.nodes.llm_node import create_llm_node
from src.nodes.mock_tool_node import mock_tool_node
from src.states.agent_state import AgentState, InputState, OutputState

logger = logging.getLogger(__name__)


def _should_continue(state: AgentState) -> str:
    last = state.messages[-1]
    if isinstance(last, AIMessage) and last.tool_calls:
        return "tools"
    return END


def compile_graph(llm: BaseChatModel) -> CompiledStateGraph:
    """Compile and return the ReAct agent graph."""
    graph = StateGraph(AgentState, input_schema=InputState, output_schema=OutputState)
    graph.add_node("agent", create_llm_node(llm))
    graph.add_node("tools", mock_tool_node)
    graph.set_entry_point("agent")
    graph.add_conditional_edges("agent", _should_continue, {"tools": "tools", END: END})
    graph.add_edge("tools", "agent")
    return graph.compile()
