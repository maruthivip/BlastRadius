from sqlalchemy import Column, DateTime, Numeric, String
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass


class LaneRate(Base):
    __tablename__ = "lane_rate"

    lane_id = Column(String(32), primary_key=True)
    origin_port = Column(String(5), nullable=False)
    dest_port = Column(String(5), nullable=False)
    base_rate_per_kg = Column(Numeric(10, 4), nullable=False)
    fuel_pct = Column(Numeric(5, 2), nullable=False)
    currency = Column(String(3), nullable=False)
    valid_from = Column(DateTime, nullable=False)


class FuelIndexSnapshot(Base):
    __tablename__ = "fuel_index_snapshot"

    snapshot_id = Column(String(40), primary_key=True)
    diesel_index = Column(Numeric(8, 3), nullable=False)
    captured_at = Column(DateTime, nullable=False)
