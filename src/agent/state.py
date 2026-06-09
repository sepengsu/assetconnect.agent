from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class AgentSessionState:
    """Minimal session state.

    The pasted design intentionally keeps only message history in state.
    Context such as image, position, and speech is added to messages.
    """

    messages: list[dict[str, str]] = field(default_factory=list)
    is_processing: bool = False

    def add_user(self, content: str) -> None:
        self.messages.append({"role": "user", "content": content})

    def add_assistant(self, content: str) -> None:
        self.messages.append({"role": "assistant", "content": content})

    def recent(self, limit: int = 20) -> list[dict[str, str]]:
        return self.messages[-limit:]

