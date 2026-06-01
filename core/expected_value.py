"""Expected Monetary Value and EVPI."""

from __future__ import annotations

import numpy as np
import pandas as pd


def get_optimal_indices(values: np.ndarray, mode: str = "max") -> list[int]:
    if mode == "max":
        best = values.max()
        return [i for i, v in enumerate(values) if np.isclose(v, best)]
    best = values.min()
    return [i for i, v in enumerate(values) if np.isclose(v, best)]


class ExpectedValueAnalysis:
    """EMV and EVPI calculator."""

    def __init__(self, payoff_matrix: pd.DataFrame, probabilities: np.ndarray):
        self.payoff_matrix = payoff_matrix.astype(float)
        p = np.asarray(probabilities, dtype=float)
        if abs(p.sum() - 1.0) > 1e-4:
            raise ValueError("Total probabilitas harus = 1.0")
        self.probabilities = p
        self._payoff = self.payoff_matrix.values

    def emv(self) -> pd.Series:
        ev = self._payoff @ self.probabilities
        return pd.Series(ev, index=self.payoff_matrix.index, name="EMV")

    def evwpi(self) -> float:
        return float(self.probabilities @ self._payoff.max(axis=0))

    def evpi(self) -> float:
        return max(0.0, self.evwpi() - float(self.emv().max()))

    def best_alternative(self) -> str:
        emv = self.emv()
        idx = get_optimal_indices(emv.values, "max")[0]
        return str(emv.index[idx])
