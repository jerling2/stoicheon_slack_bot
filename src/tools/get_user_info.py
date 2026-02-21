import logging
from typing import Annotated

from langchain_core.tools import InjectedToolArg, tool
from slack_sdk.web.async_client import AsyncWebClient

logger = logging.getLogger(__name__)


@tool
async def get_user_info(
    user_id: str,
    client: Annotated[AsyncWebClient, InjectedToolArg],
) -> str:
    """Look up a Slack user's display name and email."""
    try:
        result = await client.users_info(user=user_id)
        user = result["user"]
        name = user.get("real_name") or user.get("name", "Unknown")
        email = user.get("profile", {}).get("email", "N/A")
        return f"Name: {name}, Email: {email}"
    except Exception as exc:
        logger.warning("get_user_info failed: %s", exc)
        return f"Error: {exc}"
