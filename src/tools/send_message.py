import logging
from typing import Annotated, Optional

from langchain_core.tools import InjectedToolArg, tool
from slack_sdk.web.async_client import AsyncWebClient

logger = logging.getLogger(__name__)


@tool
async def send_message(
    channel: str,
    text: str,
    client: Annotated[AsyncWebClient, InjectedToolArg],
    thread_ts: Optional[str] = None,
) -> str:
    """Send a message to a Slack channel or thread."""
    try:
        kwargs: dict = {"channel": channel, "text": text}
        if thread_ts:
            kwargs["thread_ts"] = thread_ts
        await client.chat_postMessage(**kwargs)
        return f"Message sent to {channel}."
    except Exception as exc:
        logger.warning("send_message failed: %s", exc)
        return f"Error: {exc}"
