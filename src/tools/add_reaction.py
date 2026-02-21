import logging
from typing import Annotated

from langchain_core.tools import InjectedToolArg, tool
from slack_sdk.web.async_client import AsyncWebClient

logger = logging.getLogger(__name__)


@tool
async def add_reaction(
    channel: str,
    timestamp: str,
    emoji: str,
    client: Annotated[AsyncWebClient, InjectedToolArg],
) -> str:
    """Add an emoji reaction to a Slack message."""
    try:
        await client.reactions_add(channel=channel, timestamp=timestamp, name=emoji)
        return f"Reaction :{emoji}: added."
    except Exception as exc:
        logger.warning("add_reaction failed: %s", exc)
        return f"Error: {exc}"
