"""add status index

Revision ID: 9f8e7d6c5b4a
Revises: 7c7d7e7f8081
Create Date: 2026-04-01 00:00:02.000000

"""
from __future__ import annotations

from alembic import op


revision = "9f8e7d6c5b4a"
down_revision = "7c7d7e7f8081"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_index("ix_jobs_status", "jobs", ["status"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_jobs_status", table_name="jobs")
