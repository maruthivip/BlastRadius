from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from rates_svc.config import RATES_DB_URL

engine = create_engine(RATES_DB_URL)
SessionLocal = sessionmaker(bind=engine)


def get_session() -> Session:
    return SessionLocal()
