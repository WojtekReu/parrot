"""add status to book

Revision ID: dce82a461b7f
Revises: d31bf4e8c2ab
Create Date: 2026-12-18 15:34:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "dce82a461b7f"
down_revision = "d31bf4e8c2ab"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "book",
        sa.Column("status", sa.String(length=16), nullable=False, server_default="unknown"),
    )


def downgrade() -> None:
    op.drop_column("book", "status")