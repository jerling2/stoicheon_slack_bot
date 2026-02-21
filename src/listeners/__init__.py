from slack_bolt.async_app import AsyncApp

from src.listeners.app_mention import on_app_mention
from src.listeners.direct_message import on_direct_message

__all__ = ["register_listeners"]


def register_listeners(app: AsyncApp) -> None:
    """Register all Slack event listeners on *app*."""
    app.event("app_mention")(on_app_mention)
    app.event("message")(on_direct_message)
