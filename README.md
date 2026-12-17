<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
<p align="center"><img src=".github/brand-mark.svg" width="72" alt="Thompson Axiomata"></p>

# Data Governance Scorecard

<p align="center"><b>by <a href="https://thompsonaxiomata.com/about?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard">Brent Alexander Thompson</a> · <a href="https://thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard">Thompson Axiomata LLC</a></b><br><a href="https://thompsonaxiomata.com/services?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard">Services</a> · <a href="https://thompsonaxiomata.com/offerings/?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard">Offerings</a> · <a href="https://learn.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard">Learn</a> · <a href="https://demo.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard">Demos</a> · <a href="https://thompsonaxiomata.com/contact?service=Bespoke+Data+Governance&utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard">Book a call</a></p>

**Score any dataset on the four questions a data steward asks first, and hand leadership a number they can track.**

<p align="center"><img src="docs/html-report.png" width="720" alt="HTML scorecard report: 81/100 with per-dimension bars and findings"></p>

## Why it matters

Most governance programmes stall because nobody can say how governed a dataset actually is. This tool turns a short policy file into four repeatable checks and a 0–100 score, so owners see exactly what to fix and the score can gate a pipeline in CI.

| Dimension | Question it answers |
|---|---|
| **Ownership** | Does the dataset, and every column, have a named owner? |
| **PII tagging** | Do any untagged columns hold emails, phone numbers or SSNs? |
| **Completeness** | Are required columns filled within the allowed empty rate? |
| **Freshness** | Is the newest record within the allowed age? |

## How it works

<p align="center"><img src="docs/how-it-works.png" width="860" alt="Dataset and policy feed four checks, which produce a score and a report"></p>

Standard library only: no dependencies beyond Python 3.11+. Pipeline, CI-gate and data-model diagrams: **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)**.

> **Thompson Axiomata LLC** builds this kind of system for clients. Want this scorecard run across your whole estate, wired into your catalog, with owners and remediation tracked? [Talk to Brent Alexander Thompson](https://thompsonaxiomata.com/contact?service=Bespoke+Data+Governance&utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard).

## Quickstart (60 seconds)

```bash
uv sync
uv run dg-scorecard samples/customers.csv --policy samples/policy.json --html report.html
uv run pytest
```

<p align="center"><img src="docs/demo-output.png" width="820" alt="Terminal output of the scorecard"></p>

## Policy file

```json
{
  "dataset_owner": "Customer Data Steward",
  "max_null_rate": 0.1,
  "freshness_column": "updated_at",
  "max_age_days": 30,
  "columns": {
    "full_name": {"owner": "CRM Team", "pii": true, "required": true}
  }
}
```

## Options

| Flag | Purpose |
|---|---|
| `--table NAME` | Table to read when the input is a `.db` / `.sqlite` file |
| `--html PATH` | Write a self-contained HTML report (shown above) |
| `--json` | Print machine-readable JSON |
| `--min-score N` | Exit 1 when the overall score is below `N` (use it as a CI gate) |

## Project layout

| Path | Purpose |
|---|---|
| `src/dg_scorecard/scorecard.py` | Load data, run the four checks |
| `src/dg_scorecard/report.py` | Self-contained HTML report |
| `src/dg_scorecard/__main__.py` | Command-line interface |
| `samples/` | Example dataset and policy |
| `tests/` | pytest suite (CSV, SQLite, HTML, CI gate) |
| `docs/ARCHITECTURE.md` | Mermaid diagrams of the pipeline, CI gate and data model |

## Scope and next steps

This is the smallest useful version of a governance programme: policy as code, checks anyone can rerun, and a score leadership can track. Client engagements add a catalog (owners and tags pulled from your systems), lineage, scheduled runs and remediation workflows.

## Work with Thompson Axiomata

Want this scorecard run across your whole estate, wired into your catalog, with owners and remediation tracked?

- [Bespoke Data Governance](https://thompsonaxiomata.com/offerings/data-governance/?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard)
- [Data protection offering](https://thompsonaxiomata.com/offerings/data-protection/?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard)
- [Technical Decision Assessment](https://thompsonaxiomata.com/services/technical-assessment?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard)
- [All offerings](https://thompsonaxiomata.com/offerings/?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard)
- [Pricing](https://thompsonaxiomata.com/pricing?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard)
- [Learn hub (free lessons)](https://learn.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard)
- **[Start a conversation with Brent →](https://thompsonaxiomata.com/contact?service=Bespoke+Data+Governance&utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard)**

---

Created and maintained by **Brent Alexander Thompson**, expert ontologist and founder of **[Thompson Axiomata LLC](https://thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard)**: data governance, ontology and AI consulting. [Contact](https://thompsonaxiomata.com/contact?service=Bespoke+Data+Governance&utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard) · [About](https://thompsonaxiomata.com/about?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard) · [Newsroom](https://thompsonaxiomata.com/newsroom/?utm_source=github&utm_medium=readme&utm_campaign=data-governance-scorecard)

MIT licensed. © 2026 Thompson Axiomata LLC — Brent Alexander Thompson.
<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
