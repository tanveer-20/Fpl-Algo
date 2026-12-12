"""Rules of the FPL game that the optimiser must respect."""

BUDGET = 100.0          # £m, including all 15 squad players
SQUAD_SIZE = 15
MAX_PER_CLUB = 3
POSITION_LIMITS = {     # (min, max) players per position in the 15-man squad
    "GK": (2, 2),
    "DEF": (5, 5),
    "MID": (5, 5),
    "FWD": (3, 3),
}
STARTERS_MIN = {"GK": 1, "DEF": 3, "MID": 2, "FWD": 1}
STARTERS = 11
TRANSFER_HIT_POINTS = 4
