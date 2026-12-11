---
mdblocks: 1
name: Order pricing
description: An invented Python repository with mdBlocks added step by step. Blocks call the team's pricing code where it is, read an internal rates service and total the orders in a pandas report.
tags:
  - existing-code
  - python
  - pandas
license: MIT
field: Data processing / Reports / Documents
---

# Order pricing

A small Python repository a team already has, `order_pricing`, with one
mdBlocks workflow added beside it. The team's package, tests and
`pyproject.toml` are as they were before mdBlocks.

| Workflow | What it does |
|---|---|
| [Quote](workflows/quote/) | Prices the day's orders with the team's `score_orders`, reads today's exchange rates from the rates service, and totals the orders per tier in dollars and euros. |

[Add mdBlocks to a Python repository](https://mdblocks.com/docs/examples/add-mdblocks-to-a-python-repository)
builds it one commit at a time from the tag `start`.

## Run it

You need [mdBlocks](https://mdblocks.com) and Python. The rates service is
internal, so start the repository's stand-in for it first:

```sh
python3 tests/rates_stand_in.py &
export RATES_API_KEY=local-key
mdb run workflows/quote --preset workflows/quote/presets/local.yaml
```
