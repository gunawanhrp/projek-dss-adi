"""Analytic Hierarchy Process (AHP) calculator."""

from __future__ import annotations

import numpy as np

# Saaty Random Index
RANDOM_INDEX = {
    1: 0.0,
    2: 0.0,
    3: 0.58,
    4: 0.90,
    5: 1.12,
    6: 1.24,
    7: 1.32,
    8: 1.41,
    9: 1.45,
    10: 1.49,
    11: 1.51,
    12: 1.48,
    13: 1.56,
    14: 1.57,
    15: 1.59,
}


class AHPCalculator:
    """AHP with geometric mean priority vector and consistency ratio."""

    def __init__(self, criteria_names: list[str], pairwise_matrix: np.ndarray):
        self.criteria_names = list(criteria_names)
        m = np.asarray(pairwise_matrix, dtype=float)
        if m.shape[0] != m.shape[1]:
            raise ValueError("Pairwise matrix must be square")
        if m.shape[0] != len(criteria_names):
            raise ValueError("Matrix size must match number of criteria")
        self.pairwise_matrix = m

    def compute_priority_vector(self) -> np.ndarray:
        """Geometric mean method priority vector."""
        n = self.pairwise_matrix.shape[0]
        gm = np.prod(self.pairwise_matrix, axis=1) ** (1.0 / n)
        weights = gm / gm.sum()
        return weights

    def compute_consistency_ratio(self) -> dict:
        n = self.pairwise_matrix.shape[0]
        weights = self.compute_priority_vector()
        aw = self.pairwise_matrix @ weights
        lambda_max = float(np.mean(aw / np.where(weights > 0, weights, 1e-12)))
        ci = (lambda_max - n) / (n - 1) if n > 1 else 0.0
        ri = RANDOM_INDEX.get(n, 1.59)
        cr = ci / ri if ri > 0 else 0.0
        return {
            "lambda_max": lambda_max,
            "CI": ci,
            "CR": cr,
            "is_consistent": cr < 0.1,
        }

    def get_weights(self) -> np.ndarray:
        return self.compute_priority_vector()

    @staticmethod
    def build_matrix_from_upper(values: dict[tuple[int, int], float], n: int) -> np.ndarray:
        """Build reciprocal matrix from upper-triangle inputs (i < j)."""
        m = np.ones((n, n))
        for (i, j), v in values.items():
            if i < j:
                m[i, j] = v
                m[j, i] = 1.0 / v
        return m
