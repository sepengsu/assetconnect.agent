#!/usr/bin/env python3
"""Compatibility wrapper.

Prefer:
    uv run assetconnect-check-unity
"""

from client.check_unity import main


if __name__ == "__main__":
    raise SystemExit(main())

