from __future__ import annotations

import subprocess
from pathlib import Path

from .paths import OFFICIAL_DIR, OFFICIAL_REPO_URL


def run(command: list[str], cwd: Path) -> None:
    print(f"+ {' '.join(command)}")
    subprocess.run(command, cwd=str(cwd), check=True)


def main() -> None:
    OFFICIAL_DIR.parent.mkdir(parents=True, exist_ok=True)
    if (OFFICIAL_DIR / ".git").exists():
        run(["git", "pull", "--ff-only"], OFFICIAL_DIR)
    elif OFFICIAL_DIR.exists() and any(OFFICIAL_DIR.iterdir()):
        print(f"Official repo already exists without .git: {OFFICIAL_DIR}")
        print("Leaving it untouched. Delete it manually if you want a fresh clone.")
    else:
        run(["git", "clone", OFFICIAL_REPO_URL, str(OFFICIAL_DIR)], OFFICIAL_DIR.parent)


if __name__ == "__main__":
    main()

