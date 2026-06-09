from __future__ import annotations

import asyncio
import json
from typing import Any

import websockets

from .discovery import discover_unity_port


async def unity_request(payload: dict[str, Any], *, ws_host: str = "127.0.0.1", ws_port: int | None = None) -> dict[str, Any]:
    port = ws_port or discover_unity_port()
    uri = f"ws://{ws_host}:{port}/mcp"
    async with websockets.connect(uri, ping_interval=None) as ws:
        await ws.send(json.dumps(payload, separators=(",", ":")))
        response = await ws.recv()
        return json.loads(response)


def unity_request_sync(payload: dict[str, Any], *, ws_host: str = "127.0.0.1", ws_port: int | None = None) -> dict[str, Any]:
    return asyncio.run(unity_request(payload, ws_host=ws_host, ws_port=ws_port))

