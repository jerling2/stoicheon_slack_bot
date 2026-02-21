import logging
from typing import Annotated

from langchain_core.tools import InjectedToolArg, tool
from slack_sdk.web.async_client import AsyncWebClient

logger = logging.getLogger(__name__)


@tool
async def get_channel_history(
    channel: str,
    client: Annotated[AsyncWebClient, InjectedToolArg],
    limit: int = 10,
) -> str:
    """Retrieve the most recent messages from a Slack channel."""
    try:
        result = await client.conversations_history(
            channel=channel, limit=min(limit, 20)
        )
        messages = result.get("messages", [])
        if not messages:
            return "No messages found."
        return "\n".join(
            f"<@{m.get('user', 'unknown')}>: {m.get('text', '')}" for m in messages
        )
    except Exception as exc:
        logger.warning("get_channel_history failed: %s", exc)
        return f"Error: {exc}"
