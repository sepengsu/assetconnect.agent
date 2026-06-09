#!/usr/bin/env python3
"""Compatibility wrapper.

Prefer:
    uv run assetconnect-server
"""

from server.run_official import main


if __name__ == "__main__":
    main()

