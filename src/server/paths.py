from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OFFICIAL_REPO_URL = "https://github.com/game4automation/realvirtual-MCP.git"
OFFICIAL_DIR = PROJECT_ROOT / "vendor" / "realvirtual-MCP"
OFFICIAL_SERVER = OFFICIAL_DIR / "unity_mcp_server.py"


def require_official_server() -> Path:
    if not OFFICIAL_SERVER.exists():
        raise FileNotFoundError(
            f"Official realvirtual MCP server not found: {OFFICIAL_SERVER}. "
            "Run `uv run assetconnect-sync-official` first."
        )
    return OFFICIAL_SERVER

