"""create booking table"""

import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None


def upgrade() -> None:
    op.create_table(
        "booking",
        sa.Column("id", sa.String(40), primary_key=True),
        sa.Column("quote_id", sa.String(40), nullable=False),
        sa.Column("customer_ref", sa.String(32), nullable=False),
        sa.Column("total_minor", sa.Integer, nullable=False),
        sa.Column("currency", sa.String(3), nullable=False),
        sa.Column("status", sa.String(16), nullable=False),
        sa.Column("created_at", sa.DateTime, nullable=False),
    )
