"""add source_file to book

Revision ID: d31bf4e8c2ab
Revises: f798c0ccd92f
Create Date: 2026-12-10 13:47:00.000000

"""
import sqlmodel
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "d31bf4e8c2ab"
down_revision = "f798c0ccd92f"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "book",
        sa.Column("source_file", sqlmodel.sql.sqltypes.AutoString(), nullable=True),
    )


def downgrade() -> None:
    op.drop_column("book", "source_file")