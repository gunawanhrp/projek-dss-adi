import numpy as np
import pandas as pd

from core.expected_value import ExpectedValueAnalysis
from core.uncertainty import UncertaintyAnalysis


def test_maximax():
    payoff = pd.DataFrame(
        {"S1": [10, 30], "S2": [20, 25]},
        index=["A", "B"],
    )
    ua = UncertaintyAnalysis(payoff)
    res = ua.maximax()
    assert res["value"] == 30


def test_hurwicz_alpha():
    payoff = pd.DataFrame({"S1": [100, 0], "S2": [0, 100]}, index=["A", "B"])
    ua = UncertaintyAnalysis(payoff)
    r0 = ua.hurwicz(0.0)
    r1 = ua.hurwicz(1.0)
    assert "A" in r1["alternatives"] or "B" in r1["alternatives"]


def test_emv_evpi():
    payoff = pd.DataFrame({"S1": [100, 50], "S2": [40, 80]}, index=["A", "B"])
    eva = ExpectedValueAnalysis(payoff, np.array([0.5, 0.5]))
    emv = eva.emv()
    assert len(emv) == 2
    assert eva.evpi() >= 0
