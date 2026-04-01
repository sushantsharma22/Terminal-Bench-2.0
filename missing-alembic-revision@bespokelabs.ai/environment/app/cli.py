from __future__ import annotations

import subprocess
import sys


def migrate() -> None:
    # Run migrations as a separate process so Alembic's logging is visible.
    cmd = ["alembic", "-c", "/app/alembic.ini", "upgrade", "head"]
    result = subprocess.run(cmd, text=True)
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("usage: python -m app.cli migrate")
    if sys.argv[1] == "migrate":
        migrate()
        return
    raise SystemExit(f"unknown command: {sys.argv[1]}")


if __name__ == "__main__":
    main()
