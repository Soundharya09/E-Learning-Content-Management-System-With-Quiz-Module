"""Add started_at to quiz attempts.

Revision ID: quiz_attempt_started_at
Revises:
Create Date: 2026-08-28
"""

from alembic import op
import sqlalchemy as sa


revision = "quiz_attempt_started_at"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "quiz_attempt",
        sa.Column("started_at", sa.DateTime(), nullable=True),
    )


def downgrade():
    op.drop_column("quiz_attempt", "started_at")
