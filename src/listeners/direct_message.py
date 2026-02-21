"""Listener for message events in direct message (IM) channels."""

import logging

from src.agent import run_agent
from src.states.agent_state import SlackContext

logger = logging.getLogger(__name__)


async def on_direct_message(event: dict, say) -> None:
    if event.get("channel_type") != "im" or event.get("bot_id"):
        return

    channel_id: str = event["channel"]
    user_id: str = event.get("user", "")
    text: str = event.get("text", "")
    thread_ts: str = event.get("thread_ts") or event["ts"]

    slack_ctx = SlackContext(
        channel_id=channel_id,
        user_id=user_id,
        thread_ts=thread_ts,
        event_ts=event.get("ts"),
    )
    try:
        reply = await run_agent(text, slack_ctx)
        if reply:
            await say(text=reply, thread_ts=thread_ts)
    except Exception:
        logger.exception("Error handling DM from %s", user_id)
        await say(text="Sorry, I ran into an error processing your request.")
