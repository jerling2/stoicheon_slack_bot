"""Core agent invocation logic."""

import logging

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from src.states.agent_state import InputState, SlackContext

logger = logging.getLogger(__name__)


async def run_agent(text: str, slack_ctx: SlackContext) -> str | None:
    """Invoke the agent graph and return the last AI response text."""
    from src.utils.config import config  # local import avoids circular dependency

    initial_state = InputState(
        messages=[
            SystemMessage(content=config.system_prompt),
            HumanMessage(content=text or "Hello!"),
        ],
        slack_context=slack_ctx,
    )
    result = await config.agent_graph.ainvoke(
        initial_state,
        config={
            "configurable": {
                "thread_id": f"{slack_ctx.channel_id}-{slack_ctx.thread_ts}"
            }
        },
    )
    for msg in reversed(result["messages"]):
        if isinstance(msg, AIMessage) and msg.content:
            return str(msg.content)
    return None
