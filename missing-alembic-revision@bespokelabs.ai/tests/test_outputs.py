from __future__ import annotations

import os
import sqlite3
import subprocess
from pathlib import Path

import pytest
from fastapi.testclient import TestClient


def _reset_db() -> None:
    db_path = Path("/app/data/app.db")
    if db_path.exists():
        db_path.unlink()
    db_path.parent.mkdir(parents=True, exist_ok=True)


def _run(cmd: list[str]) -> None:
    res = subprocess.run(cmd, text=True, capture_output=True)
    if res.returncode != 0:
        raise AssertionError(
            f"command failed: {' '.join(cmd)}\n\nstdout:\n{res.stdout}\n\nstderr:\n{res.stderr}"
        )


@pytest.fixture(autouse=True)
def fresh_db() -> None:
    _reset_db()
    yield


def test_migrations_upgrade_head_succeeds() -> None:
    _run(["python", "-m", "app.cli", "migrate"])


def test_schema_contains_priority_column() -> None:
    _run(["python", "-m", "app.cli", "migrate"])

    con = sqlite3.connect("/app/data/app.db")
    try:
        cols = [row[1] for row in con.execute("PRAGMA table_info(jobs)").fetchall()]
    finally:
        con.close()

    assert "priority" in cols, f"expected priority column, got columns: {cols}"


def test_api_create_and_get_job_success() -> None:
    _run(["python", "-m", "app.cli", "migrate"])

    from app.main import app  # import after migrations to mimic production startup

    client = TestClient(app)

    create = client.post("/jobs", json={"name": "demo", "payload": "{}", "priority": 3})
    assert create.status_code == 201, create.text
    job = create.json()
    assert job["name"] == "demo"
    assert job["priority"] == 3
    assert job["status"] == "queued"

    get_ = client.get(f"/jobs/{job['id']}")
    assert get_.status_code == 200, get_.text
    got = get_.json()
    assert got["id"] == job["id"]
    assert got["priority"] == 3


def test_api_rejects_invalid_priority() -> None:
    _run(["python", "-m", "app.cli", "migrate"])

    from app.main import app

    client = TestClient(app)

    bad = client.post("/jobs", json={"name": "bad", "payload": "{}", "priority": 999})
    # Pydantic validation error
    assert 400 <= bad.status_code < 500

