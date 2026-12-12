"""add booking.notes"""

import sqlalchemy as sa
from alembic import op

revision = "0003"
down_revision = "0002"


def upgrade() -> None:
    op.add_column("booking", sa.Column("notes", sa.Text, nullable=True))
