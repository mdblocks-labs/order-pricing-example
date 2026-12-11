---
mdblocks: 1
kind: leaf
ports:
  in:
    scored: Json
  out:
    summary: Table
params:
  eur_per_usd:
    dtype: float
    default: 0.9
env:
  python:
    - "pandas>=2.2"
code:
  lang: python
  entry: run.py
  include:
    - "../../../src"
---

# report

Totals the scored orders per tier with the team's `summarize`.
