from .tiers import tier


def score_orders(orders, discount=0.0):
    scored = []
    for order in orders:
        total = order["qty"] * order["unit_price"] * (1 - discount)
        scored.append({"id": order["id"], "total": round(total, 2), "tier": tier(total)})
    return scored
