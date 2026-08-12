# Steam Game Catalog

A live gaming catalog client that searches the public Steam Store and enriches each result with normalized game metadata.

## Data flow

```text
Steam Store search -> app IDs -> app-details lookup -> normalized game records -> JSONL export
```

The output includes app ID, title, game type, free-to-play flag, regional price when available, release date, developers, publishers, genres, and canonical store URL.

## Live run

```bash
make install
make verify
make live
```

The default command searches for `elden ring` and enriches the first five results. Use another title with `make live QUERY="dota 2"`.

The client reads public catalog metadata only. It does not access user accounts, ownership, inventory, purchases, or protected publisher operations.

Source reference: [Steam Web API overview](https://partner.steamgames.com/doc/webapi_overview).
