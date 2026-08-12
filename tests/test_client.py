import json

import pytest

from steam_game_catalog.client import SteamCatalogClient


def test_client_searches_then_enriches_each_app():
    requests: list[str] = []

    def fetcher(url: str) -> bytes:
        requests.append(url)
        if "storesearch" in url:
            return json.dumps({"items": [{"id": 570, "name": "Dota 2"}]}).encode()
        return json.dumps(
            {
                "570": {
                    "success": True,
                    "data": {
                        "steam_appid": 570,
                        "name": " Dota 2 ",
                        "type": "game",
                        "is_free": True,
                        "release_date": {"date": "9 Jul, 2013"},
                        "developers": ["Valve"],
                        "publishers": ["Valve"],
                        "genres": [{"description": "Free to Play"}],
                    },
                }
            }
        ).encode()

    games = SteamCatalogClient(fetcher).search("dota", limit=1)

    assert "term=dota" in requests[0]
    assert "appids=570" in requests[1]
    assert games[0].name == "Dota 2"
    assert games[0].is_free is True
    assert games[0].store_url.endswith("/app/570/")


def test_client_rejects_invalid_search_inputs():
    client = SteamCatalogClient(lambda _: b"{}")
    with pytest.raises(ValueError, match="must not be empty"):
        client.search("  ")
    with pytest.raises(ValueError, match="between 1 and 50"):
        client.search("game", limit=51)
