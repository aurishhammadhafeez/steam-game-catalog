PYTHON ?= .venv/bin/python
QUERY ?= elden ring

.PHONY: install verify live

install:
	python3 -m venv .venv
	$(PYTHON) -m pip install -e '.[dev]'

verify:
	$(PYTHON) -m compileall -q steam_game_catalog tests
	$(PYTHON) -m pytest

live:
	$(PYTHON) -m steam_game_catalog "$(QUERY)" --limit 5 --output /tmp/steam-games.jsonl
