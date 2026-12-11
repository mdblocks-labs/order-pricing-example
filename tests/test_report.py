import pandas as pd

from order_pricing.report import summarize


def test_totals_per_tier():
    scored = pd.DataFrame(
        [
            {"id": "A-100", "total": 324.0, "tier": "silver"},
            {"id": "A-101", "total": 1080.0, "tier": "gold"},
            {"id": "A-103", "total": 486.0, "tier": "silver"},
        ]
    )
    summary = summarize(scored, eur_per_usd=0.5)
    assert summary.to_dict("records") == [
        {"tier": "gold", "orders": 1, "total_usd": 1080.0, "total_eur": 540.0},
        {"tier": "silver", "orders": 2, "total_usd": 810.0, "total_eur": 405.0},
    ]
