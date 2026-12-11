from order_pricing.rules import score_orders


def test_discount_and_tier():
    scored = score_orders([{"id": "A-100", "qty": 3, "unit_price": 120.0}], discount=0.1)
    assert scored == [{"id": "A-100", "total": 324.0, "tier": "silver"}]
