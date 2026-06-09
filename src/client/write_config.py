from __future__ import annotations

import argparse
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def build_config(project_path: str) -> dict:
    return {
        "mcpServers": {
            "assetconnect-unity": {
                "command": str(PROJECT_ROOT / ".venv" / "Scripts" / "python.exe").replace("\\", "/"),
                "args": ["-m", "server.run_official", "--project-path", project_path.replace("\\", "/")],
                "env": {
                    "UNITY_MCP_PROJECT_PATH": project_path.replace("\\", "/"),
                },
            }
        }
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Write MCP client config for AssetConnect.")
    parser.add_argument("--project-path", default="D:/Jaewon/26_alch/Agent/game4automation22.mcp")
    parser.add_argument("--out", type=Path, default=PROJECT_ROOT / "config" / "mcp-client-config.json")
    args = parser.parse_args()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(build_config(args.project_path), ensure_ascii=False, indent=2), encoding="utf-8")
    print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
