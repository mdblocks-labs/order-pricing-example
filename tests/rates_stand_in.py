"""A stand-in for the rates service, for tests and local runs.

python3 tests/rates_stand_in.py serves on 127.0.0.1:8781, or on $PORT
(0 picks a free port), and prints the address it serves on.
"""

import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

API_KEY = "local-key"
RATES = {"USD": {"EUR": 0.92, "GBP": 0.79}}


class RatesService(BaseHTTPRequestHandler):
    def do_GET(self):
        base = self.path.rsplit("/", 1)[-1]
        if self.headers.get("Authorization") != f"Bearer {API_KEY}":
            self.send_error(401)
            return
        if base not in RATES:
            self.send_error(404)
            return
        body = json.dumps({"base": base, "rates": RATES[base]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def serve(port: int) -> HTTPServer:
    return HTTPServer(("127.0.0.1", port), RatesService)


if __name__ == "__main__":
    server = serve(int(os.environ.get("PORT", "8781")))
    print(f"serving on 127.0.0.1:{server.server_port}", flush=True)
    server.serve_forever()
