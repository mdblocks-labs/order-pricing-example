---
mdblocks: 1
kind: leaf
ports:
  in:
    scored: Json
    rates: Json
  out:
    summary: Table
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
