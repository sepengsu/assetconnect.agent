from __future__ import annotations

import runpy
import sys

from .paths import require_official_server


def main() -> None:
    server_path = require_official_server()
    sys.argv = [str(server_path), *sys.argv[1:]]
    runpy.run_path(str(server_path), run_name="__main__")


if __name__ == "__main__":
    main()

