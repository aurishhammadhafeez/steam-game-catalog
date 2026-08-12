from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class GameRecord:
    app_id: int
    name: str
    game_type: str
    is_free: bool
    price_currency: str | None
    price_minor_units: int | None
    release_date: str | None
    developers: tuple[str, ...]
    publishers: tuple[str, ...]
    genres: tuple[str, ...]
    store_url: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
