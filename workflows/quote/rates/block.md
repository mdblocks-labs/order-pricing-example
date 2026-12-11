---
mdblocks: 1
kind: leaf
execution: io
ports:
  out:
    rates: Json
connections:
  finance:
    kind: http
    base_url: https://rates.internal.example.com/v1
    auth: bearer
    secret: RATES_API_KEY
code:
  lang: python
  entry: run.py
  include:
    - "../../../src"
---

# rates

Reads today's exchange rates from the finance team's rates service, with the
team's `RatesClient`.
