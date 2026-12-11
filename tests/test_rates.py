import threading

from order_pricing.rates import RatesClient

from rates_stand_in import API_KEY, serve


def test_latest_rates():
    server = serve(0)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        client = RatesClient(f"http://127.0.0.1:{server.server_port}", API_KEY)
        assert client.latest("USD")["EUR"] == 0.92
    finally:
        server.shutdown()
