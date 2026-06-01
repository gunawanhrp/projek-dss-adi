import numpy as np
import pytest

from core.ahp import AHPCalculator


def test_ahp_three_criteria_consistent():
    names = ["A", "B", "C"]
    # A > B > C moderately
    m = np.array([
        [1, 3, 5],
        [1 / 3, 1, 3],
        [1 / 5, 1 / 3, 1],
    ])
    calc = AHPCalculator(names, m)
    w = calc.get_weights()
    assert abs(w.sum() - 1.0) < 1e-6
    cr = calc.compute_consistency_ratio()
    assert cr["CR"] < 0.15
    assert w[0] > w[1] > w[2]


def test_build_matrix_reciprocal():
    values = {(0, 1): 3.0, (0, 2): 5.0, (1, 2): 2.0}
    m = AHPCalculator.build_matrix_from_upper(values, 3)
    assert m[0, 1] == 3.0
    assert m[1, 0] == pytest.approx(1 / 3)
