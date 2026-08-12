from __future__ import annotations

import json
from collections.abc import Callable
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from .models import GameRecord
from .normalize import normalize_game

Fetcher = Callable[[str], bytes]
SEARCH_URL = "https://store.steampowered.com/api/storesearch/"
DETAILS_URL = "https://store.steampowered.com/api/appdetails"


def fetch_url(url: str) -> bytes:
    request = Request(url, headers={"User-Agent": "steam-game-catalog/0.1 (+repository)"})
    with urlopen(request, timeout=30) as response:
        return response.read()


class SteamCatalogClient:
    """Search the public Steam Store and enrich results with game details."""

    def __init__(self, fetcher: Fetcher = fetch_url) -> None:
        self.fetcher = fetcher

    def search(self, term: str, limit: int = 10, country: str = "us") -> list[GameRecord]:
        if not term.strip():
            raise ValueError("term must not be empty")
        if not 1 <= limit <= 50:
            raise ValueError("limit must be between 1 and 50")
        search_url = f"{SEARCH_URL}?{urlencode({'term': term, 'cc': country, 'l': 'en'})}"
        results = json.loads(self.fetcher(search_url).decode("utf-8")).get("items", [])[:limit]
        games: list[GameRecord] = []
        for result in results:
            app_id = int(result["id"])
            details_url = f"{DETAILS_URL}?{urlencode({'appids': app_id, 'cc': country, 'l': 'en'})}"
            payload = json.loads(self.fetcher(details_url).decode("utf-8"))
            detail = payload.get(str(app_id), {})
            if detail.get("success") and isinstance(detail.get("data"), dict):
                games.append(normalize_game(detail["data"]))
        return games
