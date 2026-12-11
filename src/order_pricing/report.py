import pandas as pd


def summarize(scored: pd.DataFrame, eur_per_usd: float) -> pd.DataFrame:
    """Orders and revenue per tier, in dollars and in euros."""
    summary = scored.groupby("tier", as_index=False).agg(
        orders=("id", "count"), total_usd=("total", "sum")
    )
    summary["total_eur"] = (summary["total_usd"] * eur_per_usd).round(2)
    return summary
