from datetime import datetime, timezone
from typing import Any

from sqlalchemy import Column, DateTime, Integer, String, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from quote_svc.config import QUOTE_DB_URL
from tidekit.ids import new_id

class Base(DeclarativeBase):
    pass


class Quote(Base):
    __tablename__ = "quote"

    id = Column(String(40), primary_key=True)
    lane_id = Column(String(32), nullable=False)
    zone = Column(String(8), nullable=False)
    total_minor = Column(Integer, nullable=False)
    currency = Column(String(3), nullable=False)
    created_at = Column(DateTime, nullable=False)


class QuoteRepository:
    """Persists priced quotes."""

    def __init__(self, db_url: str = QUOTE_DB_URL) -> None:
        engine = create_engine(db_url)
        Base.metadata.create_all(engine)
        self._sessions = sessionmaker(bind=engine)

    def save(self, quote: dict[str, Any]) -> str:
        quote_id = new_id("qt")
        with self._sessions() as session:
            session.add(Quote(id=quote_id, created_at=datetime.now(timezone.utc), **quote))
            session.commit()
        return quote_id

    def get(self, quote_id: str) -> dict[str, Any] | None:
        with self._sessions() as session:
            row = session.get(Quote, quote_id)
            if row is None:
                return None
            return {"quote_id": row.id, "lane_id": row.lane_id, "zone": row.zone,
                    "total_minor": row.total_minor, "currency": row.currency}


class CachedQuoteRepository(QuoteRepository):
    """Adds an in-process read cache that is invalidated when lane rates change."""

    def __init__(self, db_url: str = QUOTE_DB_URL) -> None:
        super().__init__(db_url)
        self._cache: dict[str, dict[str, Any]] = {}

    def get(self, quote_id: str) -> dict[str, Any] | None:
        if quote_id not in self._cache:
            found = super().get(quote_id)
            if found is None:
                return None
            self._cache[quote_id] = found
        return self._cache[quote_id]

    def invalidate_lane(self, lane_id: str) -> None:
        self._cache = {k: v for k, v in self._cache.items() if v["lane_id"] != lane_id}


_repository: CachedQuoteRepository | None = None


def get_repository() -> CachedQuoteRepository:
    global _repository
    if _repository is None:
        _repository = CachedQuoteRepository()
    return _repository
