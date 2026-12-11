import pandas as pd

from order_pricing.report import summarize


def run(scored, eur_per_usd):
    return summarize(pd.DataFrame(scored), eur_per_usd)
