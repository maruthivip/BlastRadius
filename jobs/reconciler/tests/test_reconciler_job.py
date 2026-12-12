from sqlalchemy import create_engine, text

from reconciler import job


def test_missing_invoice_is_a_mismatch(tmp_path, monkeypatch):
    url = f"sqlite:///{tmp_path / 'replica.db'}"
    engine = create_engine(url)
    with engine.begin() as conn:
        conn.execute(text("CREATE TABLE booking (id TEXT, total_minor INT, currency TEXT, status TEXT)"))
        conn.execute(text("CREATE TABLE invoice (id TEXT, booking_id TEXT, amount_minor INT)"))
        conn.execute(text("INSERT INTO booking VALUES ('bk_1', 1000, 'USD', 'CONFIRMED')"))
    monkeypatch.setattr(job, "RECON_DB_URL", url)
    assert [m.booking_id for m in job.find_mismatches()] == ["bk_1"]
