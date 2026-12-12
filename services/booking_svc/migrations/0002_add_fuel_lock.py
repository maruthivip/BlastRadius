"""add booking.fuel_locked_until"""

import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    op.add_column("booking", sa.Column("fuel_locked_until", sa.DateTime, nullable=True))
