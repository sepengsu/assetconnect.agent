from __future__ import annotations

import json
import os
from pathlib import Path


DEFAULT_PORT = 18711


def normalize_path(value: str) -> str:
    return value.replace("\\", "/").rstrip("/").lower()


def discover_unity_port(project_path: str | None = None) -> int:
    env_port = os.environ.get("UNITY_MCP_PORT")
    if env_port:
        return int(env_port)

    project_filter = normalize_path(project_path or os.environ.get("UNITY_MCP_PROJECT_PATH", ""))
    discovery_dir = Path.home() / ".unity-mcp"
    candidates: list[tuple[str, int]] = []
    if discovery_dir.exists():
        for status_file in discovery_dir.glob("unity-mcp-status-*.json"):
            try:
                data = json.loads(status_file.read_text(encoding="utf-8"))
            except Exception:
                continue
            if data.get("reloading"):
                continue
            unity_project = normalize_path(str(data.get("project_path", "")))
            if project_filter and project_filter not in unity_project:
                continue
            candidates.append((str(data.get("last_heartbeat", "")), int(data.get("ws_port", DEFAULT_PORT))))

    if candidates:
        candidates.sort(reverse=True)
        return candidates[0][1]
    return DEFAULT_PORT

