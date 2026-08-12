from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .models import GameRecord


def _text(value: Any) -> str:
    return " ".join(str(value or "").split())


def _names(values: Any) -> tuple[str, ...]:
    if not isinstance(values, list):
        return ()
    return tuple(_text(value.get("description")) for value in values if isinstance(value, Mapping) and _text(value.get("description")))


def normalize_game(raw: Mapping[str, Any]) -> GameRecord:
    price = raw.get("price_overview") if isinstance(raw.get("price_overview"), Mapping) else {}
    release = raw.get("release_date") if isinstance(raw.get("release_date"), Mapping) else {}
    app_id = int(raw["steam_appid"])
    return GameRecord(
        app_id=app_id,
        name=_text(raw.get("name")),
        game_type=_text(raw.get("type")),
        is_free=bool(raw.get("is_free", False)),
        price_currency=_text(price.get("currency")) or None,
        price_minor_units=int(price["final"]) if price.get("final") is not None else None,
        release_date=_text(release.get("date")) or None,
        developers=tuple(_text(value) for value in raw.get("developers", []) if _text(value)),
        publishers=tuple(_text(value) for value in raw.get("publishers", []) if _text(value)),
        genres=_names(raw.get("genres")),
        store_url=f"https://store.steampowered.com/app/{app_id}/",
    )
