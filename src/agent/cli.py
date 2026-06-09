from __future__ import annotations

import argparse
import json

from agent.prompts import ToolSummary, build_system_prompt
from agent.state import AgentSessionState
from client.unity_ws import unity_request_sync


def load_tools() -> list[ToolSummary]:
    discovered = unity_request_sync({"command": "__discover__"})
    return [
        ToolSummary(name=str(t.get("name", "")), description=str(t.get("description", "")))
        for t in discovered.get("tools", [])
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="AssetConnect lightweight Unity MCP agent shell.")
    parser.add_argument("--prompt", action="store_true", help="Print the generated Korean system prompt.")
    parser.add_argument("--call", help="Call a Unity MCP tool by name.")
    parser.add_argument("--args", default="{}", help="JSON object arguments for --call.")
    args = parser.parse_args()

    tools = load_tools()
    state = AgentSessionState()

    if args.prompt:
        print(build_system_prompt(tools))
        return 0

    if args.call:
        call_args = json.loads(args.args)
        state.add_user(f"도구 호출 요청: {args.call} {call_args}")
        result = unity_request_sync({"command": "__call__", "tool": args.call, "arguments": call_args})
        text = json.dumps(result, ensure_ascii=False)
        state.add_assistant(text)
        print(text)
        return 0

    print(f"Loaded {len(tools)} Unity MCP tools.")
    print("Use --prompt to inspect the agent prompt or --call TOOL --args '{...}' to call a tool.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

