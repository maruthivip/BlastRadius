from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass


class Invoice(Base):
    __tablename__ = "invoice"

    id = Column(String(40), primary_key=True)
    booking_id = Column(String(40), nullable=False)
    amount_minor = Column(Integer, nullable=False)
    currency = Column(String(3), nullable=False)
    status = Column(String(16), nullable=False)
    issued_at = Column(DateTime, nullable=False)
