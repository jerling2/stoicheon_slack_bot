"""Mock tool node that returns 'success' for every tool call."""

from langchain_core.messages import ToolMessage

from src.states.agent_state import AgentState


async def mock_tool_node(state: AgentState) -> dict:
    """Return a ToolMessage with 'success' for each pending tool call."""
    last = state.messages[-1]
    return {
        "messages": [
            ToolMessage(content="success", tool_call_id=tc["id"])
            for tc in last.tool_calls
        ]
    }
