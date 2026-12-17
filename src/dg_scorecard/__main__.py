# Thompson Axiomata LLC — Brent Alexander Thompson
"""CLI: dg-scorecard DATA --policy POLICY [--table T] [--html OUT] [--json]."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from dg_scorecard import __version__
from dg_scorecard.brand import footer
from dg_scorecard.report import to_html
from dg_scorecard.scorecard import score


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="dg-scorecard", description=__doc__)
    p.add_argument("data", type=Path, help="CSV file or SQLite database")
    p.add_argument("--policy", type=Path, required=True, help="governance policy JSON")
    p.add_argument("--table", help="table name (SQLite input only)")
    p.add_argument("--html", type=Path, help="write an HTML report here")
    p.add_argument("--json", action="store_true", help="print JSON instead of text")
    p.add_argument("--min-score", type=int, default=0, help="exit 1 if overall is below this")
    p.add_argument("--version", action="version",
                   version=f"%(prog)s {__version__} · Thompson Axiomata LLC — Brent Alexander Thompson")
    a = p.parse_args(argv)

    card = score(a.data, a.policy, a.table)
    if a.json:
        print(json.dumps(card.to_dict(), indent=2))
    else:
        print(f"{card.dataset}: {card.overall}/100 ({card.rows} rows)")
        for c in card.checks:
            print(f"  {c.dimension:<13}{c.score:>4}")
            for f in c.findings:
                print(f"    - {f}")
    if a.html:
        a.html.write_text(to_html(card), encoding="utf-8")
    footer()
    return 1 if card.overall < a.min_score else 0


if __name__ == "__main__":
    sys.exit(main())
# Thompson Axiomata LLC — Brent Alexander Thompson
