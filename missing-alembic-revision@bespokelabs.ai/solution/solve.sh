#!/usr/bin/env bash
set -euo pipefail

# Golden solution:
# Reconstruct the missing Alembic revision referenced by later migrations.

cat > /app/alembic/versions/7c7d7e7f8081_add_priority_and_validate.py <<'EOF'
"""add priority + validate priority range

Revision ID: 7c7d7e7f8081
Revises: 1a2b3c4d5e6f
Create Date: 2026-04-01 00:00:01.000000

"""
from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "7c7d7e7f8081"
down_revision = "1a2b3c4d5e6f"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("jobs", sa.Column("priority", sa.Integer(), nullable=False, server_default="3"))
    # SQLite supports CHECK constraints, but Alembic can't easily alter constraints in-place across
    # all dialects. For this task we implement the constraint at the application (Pydantic) layer
    # and keep the schema compatible with SQLite by removing the server_default after backfill.
    op.execute("UPDATE jobs SET priority = 3 WHERE priority IS NULL")
    with op.batch_alter_table("jobs") as batch:
        batch.alter_column("priority", server_default=None)


def downgrade() -> None:
    with op.batch_alter_table("jobs") as batch:
        batch.drop_column("priority")
EOF

python -m app.cli migrate
