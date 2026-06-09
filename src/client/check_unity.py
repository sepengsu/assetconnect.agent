from __future__ import annotations

import argparse
import json

from .discovery import discover_unity_port
from .unity_ws import unity_request_sync


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Unity realvirtual MCP connectivity.")
    parser.add_argument("--discover", action="store_true", help="List discovered Unity MCP tools.")
    parser.add_argument("--make-target", metavar="NAME", help="Call make_target with the given name.")
    parser.add_argument("--ws-port", type=int, default=None)
    parser.add_argument("--x", type=float, default=0.0)
    parser.add_argument("--y", type=float, default=0.0)
    parser.add_argument("--z", type=float, default=0.0)
    parser.add_argument("--rx", type=float, default=0.0)
    parser.add_argument("--ry", type=float, default=0.0)
    parser.add_argument("--rz", type=float, default=0.0)
    args = parser.parse_args()

    port = args.ws_port or discover_unity_port()
    print(f"Unity MCP port: {port}")

    if args.discover:
        response = unity_request_sync({"command": "__discover__"}, ws_port=port)
        tools = response.get("tools", [])
        print(f"tools: {len(tools)}")
        for tool in tools:
            print(f"- {tool.get('name')}: {tool.get('description', '')}")

    if args.make_target:
        response = unity_request_sync({
            "command": "__call__",
            "tool": "make_target",
            "arguments": {
                "targetName": args.make_target,
                "x": args.x,
                "y": args.y,
                "z": args.z,
                "rx": args.rx,
                "ry": args.ry,
                "rz": args.rz,
            },
        }, ws_port=port)
        print(json.dumps(response, ensure_ascii=False, indent=2))

    if not args.discover and not args.make_target:
        response = unity_request_sync({"command": "__heartbeat__"}, ws_port=port)
        print(json.dumps(response, ensure_ascii=False, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

