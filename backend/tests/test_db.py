import pytest

from roombooker import db


def test_default_opens_sqlite_file_and_answers_query(monkeypatch, tmp_path):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.chdir(tmp_path)
    conn = db.connect()
    try:
        assert conn.execute("SELECT 1").fetchone()[0] == 1
    finally:
        conn.close()


def test_database_url_selects_the_sqlite_file(monkeypatch, tmp_path):
    target = tmp_path / "chosen.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{target}")
    conn = db.connect()
    try:
        assert conn.execute("SELECT 1").fetchone()[0] == 1
    finally:
        conn.close()
    assert target.exists()


def test_unsupported_scheme_raises_error_naming_the_scheme(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://user@host/db")
    with pytest.raises(ValueError, match="postgresql"):
        db.connect()
