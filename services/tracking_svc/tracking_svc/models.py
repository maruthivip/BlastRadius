from sqlalchemy import Column, DateTime, String
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass


class Shipment(Base):
    __tablename__ = "shipment"

    id = Column(String(40), primary_key=True)
    booking_id = Column(String(40), nullable=False)
    status = Column(String(16), nullable=False)
    eta = Column(DateTime, nullable=True)


class ShipmentEvent(Base):
    __tablename__ = "shipment_event"

    id = Column(String(40), primary_key=True)
    shipment_id = Column(String(40), nullable=False)
    location = Column(String(5), nullable=False)
    scanned_at = Column(DateTime, nullable=False)
