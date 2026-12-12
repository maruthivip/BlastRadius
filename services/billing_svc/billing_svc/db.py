from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from billing_svc.config import BILLING_DB_URL

engine = create_engine(BILLING_DB_URL)
SessionLocal = sessionmaker(bind=engine)


def get_session() -> Session:
    return SessionLocal()
