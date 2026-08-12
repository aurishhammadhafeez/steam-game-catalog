from __future__ import annotations

import argparse
import json
import sys

from .client import SteamCatalogClient


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Search Steam and export normalized game records")
    parser.add_argument("term", nargs="?", default="elden ring")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--country", default="us")
    parser.add_argument("--output", required=True)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    games = SteamCatalogClient().search(args.term, args.limit, args.country)
    with open(args.output, "w", encoding="utf-8") as output:
        for game in games:
            output.write(json.dumps(game.to_dict(), sort_keys=True) + "\n")
    print(f"term={args.term} games={len(games)} output={args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
