import pandas as pd

from order_pricing.report import summarize


def run(scored, rates):
    return summarize(pd.DataFrame(scored), rates["EUR"])
