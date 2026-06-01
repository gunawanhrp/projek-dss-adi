"""Decision under uncertainty — five criteria."""

from __future__ import annotations

import numpy as np
import pandas as pd

from core.expected_value import get_optimal_indices


def _col_regret(payoff: np.ndarray) -> np.ndarray:
    return payoff.max(axis=0) - payoff


class UncertaintyAnalysis:
    """Maximax, Maximin, Laplace, Hurwicz, Minimax Regret."""

    def __init__(self, payoff_matrix: pd.DataFrame):
        self.payoff_matrix = payoff_matrix.astype(float)
        self._payoff = self.payoff_matrix.values
        self._alts = list(self.payoff_matrix.index)

    def maximax(self) -> dict:
        row_max = self._payoff.max(axis=1)
        val = float(row_max.max())
        idx = get_optimal_indices(row_max, "max")
        return {"value": val, "indices": idx, "alternatives": [self._alts[i] for i in idx]}

    def maximin(self) -> dict:
        row_min = self._payoff.min(axis=1)
        val = float(row_min.max())
        idx = get_optimal_indices(row_min, "max")
        return {"value": val, "indices": idx, "alternatives": [self._alts[i] for i in idx]}

    def laplace(self) -> dict:
        scores = self._payoff.mean(axis=1)
        idx = get_optimal_indices(scores, "max")
        return {"scores": scores, "indices": idx, "alternatives": [self._alts[i] for i in idx]}

    def hurwicz(self, alpha: float) -> dict:
        alpha = float(np.clip(alpha, 0.0, 1.0))
        row_max = self._payoff.max(axis=1)
        row_min = self._payoff.min(axis=1)
        scores = alpha * row_max + (1 - alpha) * row_min
        idx = get_optimal_indices(scores, "max")
        return {"alpha": alpha, "scores": scores, "indices": idx, "alternatives": [self._alts[i] for i in idx]}

    def minimax_regret(self) -> dict:
        regret = _col_regret(self._payoff)
        row_max_regret = regret.max(axis=1)
        val = float(row_max_regret.min())
        idx = get_optimal_indices(row_max_regret, "min")
        return {"value": val, "indices": idx, "alternatives": [self._alts[i] for i in idx], "regret": regret}

    def summary(self, alpha: float = 0.5) -> pd.DataFrame:
        rows = []
        methods = [
            ("Maximax", self.maximax()),
            ("Maximin (Wald)", self.maximin()),
            ("Laplace", self.laplace()),
            ("Hurwicz", self.hurwicz(alpha)),
            ("Minimax Regret", self.minimax_regret()),
        ]
        for name, res in methods:
            alts = ", ".join(res["alternatives"])
            val = res.get("value")
            if val is None and "scores" in res:
                val = float(res["scores"][res["indices"][0]])
            rows.append({"Metode": name, "Nilai": val, "Rekomendasi": alts})
        return pd.DataFrame(rows)
