---
mdblocks: 1
kind: leaf
ports:
  in:
    orders: Json
  out:
    scored: Json
params:
  discount:
    dtype: float
    default: 0.1
code:
  lang: python
  entry: order_pricing.rules:score_orders
  include:
    - "../../../src"
---

# score

Prices each order and gives it a tier, with the team's `score_orders`.
