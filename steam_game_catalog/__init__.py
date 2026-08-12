"""Steam game catalog client."""

from .client import SteamCatalogClient
from .models import GameRecord

__all__ = ["GameRecord", "SteamCatalogClient"]
