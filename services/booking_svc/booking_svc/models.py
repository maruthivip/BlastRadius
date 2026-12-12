from sqlalchemy import Column, DateTime, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass


class Booking(Base):
    __tablename__ = "booking"

    id = Column(String(40), primary_key=True)
    quote_id = Column(String(40), nullable=False)
    customer_ref = Column(String(32), nullable=False)
    total_minor = Column(Integer, nullable=False)
    currency = Column(String(3), nullable=False)
    status = Column(String(16), nullable=False)
    fuel_locked_until = Column(DateTime, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False)
