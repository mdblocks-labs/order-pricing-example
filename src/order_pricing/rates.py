import json
import urllib.request


class RatesClient:
    """Reads exchange rates from the finance team's rates service."""

    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key

    def latest(self, base: str = "USD") -> dict[str, float]:
        request = urllib.request.Request(f"{self.base_url}/rates/{base}")
        request.add_unredirected_header("Authorization", f"Bearer {self.api_key}")
        with urllib.request.urlopen(request, timeout=10) as response:
            return json.loads(response.read())["rates"]
