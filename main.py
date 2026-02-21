"""
Slack bot entry-point.

Usage:
    uv run python main.py

Optionally set DEBUG_PORT in your .env to enable debugpy remote debugging.
"""

import asyncio
import logging
import os

from dotenv import load_dotenv

from src.listeners import register_listeners
from src.utils import AppConfig, setup_debugpy, start_socket_mode

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

config = AppConfig.from_env()


async def main() -> None:
    setup_debugpy()
    register_listeners(config.app)
    await start_socket_mode(config.app, os.environ["SLACK_APP_TOKEN"])


if __name__ == "__main__":
    asyncio.run(main())
