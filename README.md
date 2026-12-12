# fpl-algo

An algorithm for picking the best Fantasy Premier League (FPL) squad: which players to buy, which to start, and when to transfer.

## Status

Early setup. No model yet.

## Planned approach

1. **Data ingestion**: pull player, team and fixture data from the official FPL API (`bootstrap-static` and `fixtures` endpoints).
2. **Player projections**: estimate expected points per player for the next gameweek(s) from form, minutes, xG/xA, fixture difficulty and price.
3. **Squad optimisation**: choose the 15-man squad (and 11 starters) that maximises expected points under the rules:
   - £100.0m budget
   - max 3 players per club
   - valid formation and position counts (2 GK, 5 DEF, 5 MID, 3 FWD minimum)
4. **Transfers**: suggest transfers given free transfers, hit costs (-4 pts) and upcoming fixtures.

## Layout

```
src/fpl_algo/   package code
tests/          pytest tests
data/           local cached data (gitignored)
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```
