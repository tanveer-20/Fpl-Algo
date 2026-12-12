from fpl_algo.constants import BUDGET, POSITION_LIMITS, SQUAD_SIZE


def test_squad_size_matches_position_limits():
    total = sum(hi for _, hi in POSITION_LIMITS.values())
    assert total == SQUAD_SIZE


def test_budget_is_positive():
    assert BUDGET > 0
