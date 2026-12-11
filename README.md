# order-pricing

Pricing rules, a revenue report and a client for the rates service, used by
the order desk.

- `src/order_pricing/rules.py`: `score_orders` prices each order and gives it a tier.
- `src/order_pricing/report.py`: `summarize` totals revenue per tier, in dollars and euros.
- `src/order_pricing/rates.py`: `RatesClient` reads exchange rates from the rates service.

Run the tests with `uv run pytest -q`.

This repository is invented. It is the example in
[Add mdBlocks to a Python repository](https://mdblocks.com/docs/examples/add-mdblocks-to-a-python-repository):
the tag `start` is the repository before mdBlocks, and each commit after it is
one step of that page.
