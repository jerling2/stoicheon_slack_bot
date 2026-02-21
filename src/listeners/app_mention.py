"""Listener for app_mention events (when the bot is @mentioned in a channel)."""

import logging
import re

from src.agent import run_agent
from src.states.agent_state import SlackContext

logger = logging.getLogger(__name__)


async def on_app_mention(event: dict, say) -> None:
    channel_id: str = event["channel"]
    user_id: str = event.get("user", "")
    raw_text: str = event.get("text", "")
    thread_ts: str = event.get("thread_ts") or event["ts"]

    clean_text = re.sub(r"<@[A-Z0-9]+>", "", raw_text).strip()

    slack_ctx = SlackContext(
        channel_id=channel_id,
        user_id=user_id,
        thread_ts=thread_ts,
        event_ts=event.get("ts"),
    )
    try:
        reply = await run_agent(clean_text, slack_ctx)
        if reply:
            await say(text=reply, thread_ts=thread_ts)
    except Exception:
        logger.exception("Error handling app_mention from %s", user_id)
        await say(
            text="Sorry, I ran into an error processing your request.",
            thread_ts=thread_ts,
        )
