import numpy as np
import pandas as pd

from core.promethee import PROMETHEECalculator


def test_promethee_ranking():
    dm = pd.DataFrame(
        {"K1": [10, 20, 15], "K2": [5, 8, 6]},
        index=["A", "B", "C"],
    )
    weights = np.array([0.6, 0.4])
    calc = PROMETHEECalculator(dm, weights, ["benefit", "benefit"])
    result = calc.rank()
    assert "Phi" in result.columns
    assert "Rank_II" in result.columns
    assert len(result) == 3


def test_max_alternatives():
    dm = pd.DataFrame({"K": range(101)}, index=[f"A{i}" for i in range(101)])
    try:
        PROMETHEECalculator(dm, np.array([1.0]), ["benefit"])
        assert False, "Should raise"
    except ValueError:
        pass
