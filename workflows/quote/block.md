---
mdblocks: 1
kind: composite
ports:
  in:
    orders: Json
  out:
    summary: Table
---

# quote

Prices the day's orders and totals them per tier.

```mdb-wire
import report
import score

@in.orders -> score.orders
score.scored -> report.scored
report.summary -> @out.summary
```
