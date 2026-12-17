# Thompson Axiomata LLC — Brent Alexander Thompson
"""Scorecard checks against the bundled sample dataset and a SQLite copy."""
import csv
import sqlite3
from datetime import date
from pathlib import Path

from dg_scorecard.__main__ import main
from dg_scorecard.report import to_html
from dg_scorecard.scorecard import score

SAMPLES = Path(__file__).resolve().parent.parent / "samples"
CSV, POLICY = SAMPLES / "customers.csv", SAMPLES / "policy.json"
TODAY = date(2026, 12, 7)


def by_dim(card):
    return {c.dimension: c for c in card.checks}


def test_sample_findings():
    d = by_dim(score(CSV, POLICY, today=TODAY))
    assert "column 'region' has no owner" in d["ownership"].findings
    assert any("'contact' looks like email" in f for f in d["pii_tagging"].findings)
    assert len(d["completeness"].findings) == 2
    assert d["freshness"].score == 100


def test_stale_data_loses_freshness():
    d = by_dim(score(CSV, POLICY, today=date(2027, 2, 1)))
    assert d["freshness"].score < 100


def test_sqlite_input_matches_csv(tmp_path):
    db = tmp_path / "c.db"
    with CSV.open(newline="") as f, sqlite3.connect(db) as con:
        rows = list(csv.reader(f))
        con.execute(f"CREATE TABLE customers ({','.join(rows[0])})")
        con.executemany(f"INSERT INTO customers VALUES ({','.join('?' * len(rows[0]))})", rows[1:])
    assert score(db, POLICY, "customers", TODAY).overall == score(CSV, POLICY, today=TODAY).overall


def test_html_and_cli_gate(tmp_path):
    out = tmp_path / "r.html"
    assert main([str(CSV), "--policy", str(POLICY), "--html", str(out)]) == 0
    assert "Data governance scorecard" in out.read_text()
    assert main([str(CSV), "--policy", str(POLICY), "--min-score", "101"]) == 1
    assert "<script" not in to_html(score(CSV, POLICY, today=TODAY))
# Thompson Axiomata LLC — Brent Alexander Thompson
