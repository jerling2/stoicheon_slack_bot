"""Socket Mode connection helper."""

import logging

from slack_bolt.adapter.socket_mode.async_handler import AsyncSocketModeHandler
from slack_bolt.async_app import AsyncApp

logger = logging.getLogger(__name__)


async def start_socket_mode(app: AsyncApp, token: str) -> None:
    """Connect to Slack via Socket Mode and start listening for events."""
    logger.info("Starting Slack bot in Socket Mode…")
    handler = AsyncSocketModeHandler(app, token)
    await handler.start_async()
