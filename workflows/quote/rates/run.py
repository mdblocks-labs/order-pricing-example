import json
import os

from order_pricing.rates import RatesClient


def run():
    finance = json.loads(os.environ["MDB_CONNECTION_FINANCE"])
    client = RatesClient(finance["base_url"], os.environ[finance["secret"]])
    return {"rates": client.latest("USD")}
