from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from booking_svc.config import BOOKING_DB_URL

engine = create_engine(BOOKING_DB_URL)
SessionLocal = sessionmaker(bind=engine)


def get_session() -> Session:
    return SessionLocal()
