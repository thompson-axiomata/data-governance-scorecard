<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
# Architecture

How the scorecard turns a policy file and a dataset into a tracked 0–100 governance score. Designed by **Brent Alexander Thompson**, expert ontologist and founder of **Thompson Axiomata LLC**.

## Pipeline

```mermaid
flowchart LR
    D[(CSV or SQLite<br/>--table)] --> L[load_rows]
    P[policy.json] --> S[score]
    L --> S
    S --> O[check_ownership]
    S --> I[check_pii]
    S --> C[check_completeness]
    S --> F[check_freshness]
    O & I & C & F --> SC[Scorecard<br/>overall = mean of 4]
    SC --> T[Text output]
    SC --> J[--json]
    SC --> H[--html report]
    SC --> G{--min-score}
    G -->|below| E[exit 1: CI fails]
```

## CI gate

```mermaid
sequenceDiagram
    participant CI as CI pipeline
    participant CLI as dg-scorecard
    participant Core as scorecard.score()
    CI->>CLI: data --policy policy.json --min-score 80
    CLI->>Core: path, policy, table
    Core-->>CLI: Scorecard(checks[4])
    alt overall >= 80
        CLI-->>CI: exit 0
    else overall < 80
        CLI-->>CI: exit 1 + findings
    end
```

## Data model

```mermaid
classDiagram
    class Scorecard {
      dataset : str
      rows : int
      overall() int
      to_dict() dict
    }
    class Check {
      dimension : str
      score : int 0-100
      findings : list~str~
    }
    Scorecard "1" *-- "4" Check
```

## Scoring rules

| Dimension | Score |
|---|---|
| Ownership | share of columns (plus the dataset) with a named owner |
| PII tagging | share of columns not matching email/phone/SSN patterns while untagged |
| Completeness | share of `required` columns within `max_null_rate` |
| Freshness | 100 within `max_age_days`, then falls linearly to 0 at twice the limit |

---

© 2026 Thompson Axiomata LLC — Brent Alexander Thompson, expert ontologist. [Work with us](https://thompsonaxiomata.com/contact?service=Bespoke+Data+Governance&utm_source=github&utm_medium=architecture&utm_campaign=data-governance-scorecard).
<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
