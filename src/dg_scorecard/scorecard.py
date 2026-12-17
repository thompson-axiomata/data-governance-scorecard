# Thompson Axiomata LLC — Brent Alexander Thompson
"""Load a table, apply a governance policy, and score four dimensions (0-100)."""
from __future__ import annotations

import csv
import json
import re
import sqlite3
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

PII_PATTERNS = {
    "email": re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.I),
    "phone": re.compile(r"^\+?(?:\d[\s().-]?){10,14}$"),
    "ssn": re.compile(r"^\d{3}-\d{2}-\d{4}$"),
}


@dataclass
class Check:
    dimension: str
    score: int
    findings: list[str] = field(default_factory=list)


@dataclass
class Scorecard:
    dataset: str
    rows: int
    checks: list[Check]

    @property
    def overall(self) -> int:
        return round(sum(c.score for c in self.checks) / len(self.checks))

    def to_dict(self) -> dict:
        return {
            "dataset": self.dataset,
            "rows": self.rows,
            "overall": self.overall,
            "checks": [c.__dict__ for c in self.checks],
        }


def load_rows(path: Path, table: str | None = None) -> list[dict[str, str]]:
    """Read every row of a CSV file, or of one table in a SQLite database."""
    if path.suffix.lower() in {".db", ".sqlite", ".sqlite3"}:
        if not table or not table.isidentifier():
            raise ValueError("SQLite input needs --table with a valid table name")
        with sqlite3.connect(path) as con:
            con.row_factory = sqlite3.Row
            return [
                {k: "" if r[k] is None else str(r[k]) for k in r.keys()}
                for r in con.execute(f"SELECT * FROM {table}")
            ]
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _pct(ok: int, total: int) -> int:
    return 100 if total == 0 else round(100 * ok / total)


def check_ownership(columns: list[str], policy: dict) -> Check:
    spec = policy.get("columns", {})
    missing = [c for c in columns if not spec.get(c, {}).get("owner")]
    owner = bool(policy.get("dataset_owner"))
    score = _pct(len(columns) - len(missing) + owner, len(columns) + 1)
    findings = [f"column '{c}' has no owner" for c in missing]
    if not owner:
        findings.insert(0, "dataset has no dataset_owner")
    return Check("ownership", score, findings)


def check_pii(rows: list[dict[str, str]], columns: list[str], policy: dict) -> Check:
    spec = policy.get("columns", {})
    untagged = []
    for c in columns:
        values = [r[c] for r in rows if r.get(c)]
        hits = {k for v in values for k, rx in PII_PATTERNS.items() if rx.match(v)}
        if hits and not spec.get(c, {}).get("pii"):
            untagged.append(f"column '{c}' looks like {'/'.join(sorted(hits))} but is not tagged pii")
    return Check("pii_tagging", _pct(len(columns) - len(untagged), len(columns)), untagged)


def check_completeness(rows: list[dict[str, str]], policy: dict) -> Check:
    required = [c for c, s in policy.get("columns", {}).items() if s.get("required")]
    max_null = policy.get("max_null_rate", 0.0)
    findings, ok = [], 0
    for c in required:
        nulls = sum(1 for r in rows if not (r.get(c) or "").strip())
        rate = nulls / len(rows) if rows else 0.0
        if rate > max_null:
            findings.append(f"required column '{c}' is {rate:.0%} empty (limit {max_null:.0%})")
        else:
            ok += 1
    return Check("completeness", _pct(ok, len(required)), findings)


def check_freshness(rows: list[dict[str, str]], policy: dict, today: date) -> Check:
    col, max_age = policy.get("freshness_column"), policy.get("max_age_days")
    if not col or max_age is None:
        return Check("freshness", 0, ["policy sets no freshness_column / max_age_days"])
    dates = []
    for r in rows:
        try:
            dates.append(datetime.fromisoformat(r.get(col, "")).date())
        except ValueError:
            continue
    if not dates:
        return Check("freshness", 0, [f"no ISO dates found in '{col}'"])
    age = (today - max(dates)).days
    if age <= max_age:
        return Check("freshness", 100)
    return Check("freshness", max(0, 100 - round(100 * (age - max_age) / max_age)),
                 [f"newest record is {age} days old (limit {max_age})"])


def score(path: Path, policy_path: Path, table: str | None = None,
          today: date | None = None) -> Scorecard:
    """Run all four checks and return a Scorecard."""
    rows = load_rows(path, table)
    policy = json.loads(policy_path.read_text(encoding="utf-8"))
    columns = list(rows[0].keys()) if rows else list(policy.get("columns", {}))
    return Scorecard(path.name, len(rows), [
        check_ownership(columns, policy),
        check_pii(rows, columns, policy),
        check_completeness(rows, policy),
        check_freshness(rows, policy, today or date.today()),
    ])
# Thompson Axiomata LLC — Brent Alexander Thompson
