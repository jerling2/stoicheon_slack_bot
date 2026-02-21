"""Pydantic state models for the LangGraph agent."""

from typing import Annotated, Sequence

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from pydantic import BaseModel, Field


class SlackContext(BaseModel):
    """Metadata about the originating Slack event."""

    channel_id: str
    user_id: str
    thread_ts: str | None = None
    event_ts: str | None = None
    team_id: str | None = None


class InputState(BaseModel):
    """What callers must provide when invoking the graph."""

    messages: Annotated[Sequence[BaseMessage], add_messages] = Field(
        default_factory=list
    )
    slack_context: SlackContext | None = None


class OutputState(BaseModel):
    """What the graph exposes to the caller after completion."""

    messages: Annotated[Sequence[BaseMessage], add_messages] = Field(
        default_factory=list
    )
    error: str | None = None


class AgentState(InputState):
    """
    Full internal graph state — superset of InputState and OutputState.

    Inherits ``messages`` and ``slack_context`` from InputState and adds
    ``error`` so nodes can surface failures without crashing the graph.
    """

    error: str | None = None
