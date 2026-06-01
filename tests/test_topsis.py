import numpy as np
import pandas as pd

from core.topsis import TOPSISCalculator


def test_topsis_ranking_order():
    dm = pd.DataFrame(
        {"C1": [250, 200, 300], "C2": [16, 20, 12]},
        index=["A1", "A2", "A3"],
    )
    weights = np.array([0.5, 0.5])
    types = ["benefit", "cost"]
    calc = TOPSISCalculator(dm, weights, types)
    result = calc.rank()
    assert "Rank" in result.columns
    assert "Ci" in result.columns
    assert len(result) == 3
    assert result["Ci"].between(0, 1).all()


def test_weights_normalized():
    dm = pd.DataFrame({"K": [1, 2]}, index=["a", "b"])
    calc = TOPSISCalculator(dm, np.array([1.0]), ["benefit"])
    w = calc.weighted_normalized_matrix()
    assert not w.isna().any().any()
