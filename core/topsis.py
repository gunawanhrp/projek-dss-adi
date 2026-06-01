"""TOPSIS calculator."""

from __future__ import annotations

import numpy as np
import pandas as pd


class TOPSISCalculator:
    """TOPSIS ranking with benefit/cost criteria."""

    def __init__(
        self,
        decision_matrix: pd.DataFrame,
        weights: np.ndarray,
        criteria_types: list[str],
    ):
        self.decision_matrix = decision_matrix.astype(float)
        self.weights = np.asarray(weights, dtype=float)
        self.criteria_types = list(criteria_types)
        if len(self.weights) != len(self.criteria_types):
            raise ValueError("Weights length must match criteria")
        if abs(self.weights.sum() - 1.0) > 1e-6:
            self.weights = self.weights / self.weights.sum()

    def normalize_matrix(self) -> pd.DataFrame:
        X = self.decision_matrix.values
        denom = np.sqrt((X ** 2).sum(axis=0))
        denom = np.where(denom == 0, 1, denom)
        norm = X / denom
        return pd.DataFrame(norm, index=self.decision_matrix.index, columns=self.decision_matrix.columns)

    def weighted_normalized_matrix(self) -> pd.DataFrame:
        norm = self.normalize_matrix()
        weighted = norm.values * self.weights
        return pd.DataFrame(weighted, index=norm.index, columns=norm.columns)

    def ideal_solutions(self) -> tuple[np.ndarray, np.ndarray]:
        w = self.weighted_normalized_matrix().values
        a_plus = np.zeros(w.shape[1])
        a_minus = np.zeros(w.shape[1])
        for j, t in enumerate(self.criteria_types):
            if t == "benefit":
                a_plus[j] = w[:, j].max()
                a_minus[j] = w[:, j].min()
            else:
                a_plus[j] = w[:, j].min()
                a_minus[j] = w[:, j].max()
        return a_plus, a_minus

    def euclidean_distances(self) -> tuple[np.ndarray, np.ndarray]:
        w = self.weighted_normalized_matrix().values
        a_plus, a_minus = self.ideal_solutions()
        d_plus = np.sqrt(((w - a_plus) ** 2).sum(axis=1))
        d_minus = np.sqrt(((w - a_minus) ** 2).sum(axis=1))
        return d_plus, d_minus

    def preference_scores(self) -> pd.Series:
        d_plus, d_minus = self.euclidean_distances()
        denom = d_plus + d_minus
        denom = np.where(denom == 0, 1e-12, denom)
        ci = d_minus / denom
        return pd.Series(ci, index=self.decision_matrix.index, name="Ci")

    def rank(self) -> pd.DataFrame:
        scores = self.preference_scores()
        d_plus, d_minus = self.euclidean_distances()
        result = pd.DataFrame({
            "Alternatif": scores.index,
            "D_plus": d_plus,
            "D_minus": d_minus,
            "Ci": scores.values,
        })
        result["Rank"] = result["Ci"].rank(ascending=False, method="min").astype(int)
        return result.sort_values("Rank")
