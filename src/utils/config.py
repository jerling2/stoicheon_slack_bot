"""Application configuration dataclass."""

import dataclasses
import os

from langchain_anthropic import ChatAnthropic
from langgraph.graph.state import CompiledStateGraph
from slack_bolt.async_app import AsyncApp

from src.graphs.agent_graph import compile_graph
from src.tools.add_reaction import add_reaction
from src.tools.get_channel_history import get_channel_history
from src.tools.get_user_info import get_user_info
from src.tools.send_message import send_message

_TOOLS = [send_message, add_reaction, get_user_info, get_channel_history]

# Module-level singleton; set by AppConfig.from_env() so that
# `from src.utils.config import config` works in lazy imports (e.g. agent.py).
config: "AppConfig | None" = None


@dataclasses.dataclass(frozen=True)
class AppConfig:
    app: AsyncApp
    agent_graph: CompiledStateGraph
    system_prompt: str

    @classmethod
    def from_env(cls) -> "AppConfig":
        global config
        app = AsyncApp(token=os.environ["SLACK_BOT_TOKEN"])
        llm = ChatAnthropic(
            model=os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6"),
            temperature=0,
        )
        config = cls(
            app=app,
            agent_graph=compile_graph(llm.bind_tools(_TOOLS)),
            system_prompt=os.getenv(
                "SYSTEM_PROMPT",
                "You are a helpful Slack assistant. Be concise and friendly in your responses.",
            ),
        )
        return config
