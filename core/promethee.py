"""PROMETHEE I & II calculator."""

from __future__ import annotations

import numpy as np
import pandas as pd

PREF_TYPES = ("Usual", "U-Shape", "V-Shape", "Level", "Linear", "Gaussian")
MAX_ALTERNATIVES = 100


def _preference_usual(d: float, q: float = 0.0, p: float = 0.0) -> float:
    return 1.0 if d > 0 else 0.0


def _preference_u_shape(d: float, q: float, p: float = 0.0) -> float:
    return 1.0 if d > q else 0.0


def _preference_v_shape(d: float, q: float, p: float) -> float:
    if d <= 0:
        return 0.0
    if d <= q:
        return 0.0
    if d >= p:
        return 1.0
    return (d - q) / (p - q) if p > q else 1.0


def _preference_linear(d: float, q: float, p: float) -> float:
    if d <= q:
        return 0.0
    if d >= p:
        return 1.0
    return (d - q) / (p - q) if p > q else 1.0


def _preference_gaussian(d: float, sigma: float = 0.1) -> float:
    if d <= 0:
        return 0.0
    return 1.0 - np.exp(-(d ** 2) / (2 * sigma ** 2))


class PROMETHEECalculator:
    """PROMETHEE II complete ranking with configurable preference functions."""

    def __init__(
        self,
        decision_matrix: pd.DataFrame,
        weights: np.ndarray,
        criteria_types: list[str],
        pref_types: list[str] | None = None,
        q_params: list[float] | None = None,
        p_params: list[float] | None = None,
    ):
        if len(decision_matrix) > MAX_ALTERNATIVES:
            raise ValueError(f"Maksimal {MAX_ALTERNATIVES} alternatif untuk PROMETHEE")
        self.decision_matrix = decision_matrix.astype(float)
        self.weights = np.asarray(weights, dtype=float)
        if abs(self.weights.sum() - 1.0) > 1e-6:
            self.weights = self.weights / self.weights.sum()
        self.criteria_types = list(criteria_types)
        n = len(criteria_types)
        self.pref_types = list(pref_types or ["Usual"] * n)
        self.q_params = list(q_params or [0.0] * n)
        self.p_params = list(p_params or [0.0] * n)

    def _diff(self, a_val: float, b_val: float, crit_type: str) -> float:
        return a_val - b_val if crit_type == "benefit" else b_val - a_val

    def _pref(self, d: float, j: int) -> float:
        t = self.pref_types[j]
        q, p = self.q_params[j], self.p_params[j]
        if t == "Usual":
            return _preference_usual(d, q, p)
        if t == "U-Shape":
            return _preference_u_shape(d, q, p)
        if t == "V-Shape":
            return _preference_v_shape(d, q, p or 1.0)
        if t == "Level":
            return _preference_u_shape(d, q, p)
        if t == "Linear":
            return _preference_linear(d, q, p or 1.0)
        if t == "Gaussian":
            sigma = p if p > 0 else 0.1
            return _preference_gaussian(d, sigma)
        return _preference_usual(d, q, p)

    def pairwise_preference_matrix(self) -> np.ndarray:
        alts = list(self.decision_matrix.index)
        n = len(alts)
        pi = np.zeros((n, n))
        X = self.decision_matrix.values
        for i in range(n):
            for k in range(n):
                if i == k:
                    continue
                agg = 0.0
                for j in range(X.shape[1]):
                    d = self._diff(X[i, j], X[k, j], self.criteria_types[j])
                    agg += self.weights[j] * self._pref(d, j)
                pi[i, k] = agg / self.weights.sum()
        return pi

    def flows(self) -> pd.DataFrame:
        pi = self.pairwise_preference_matrix()
        n = pi.shape[0]
        phi_plus = pi.sum(axis=1) / (n - 1)
        phi_minus = pi.sum(axis=0) / (n - 1)
        phi = phi_plus - phi_minus
        alts = list(self.decision_matrix.index)
        df = pd.DataFrame({
            "Alternatif": alts,
            "Phi_plus": phi_plus,
            "Phi_minus": phi_minus,
            "Phi": phi,
        })
        df["Rank_II"] = df["Phi"].rank(ascending=False, method="min").astype(int)
        return df.sort_values("Rank_II")

    def partial_ranking_pairs(self) -> list[tuple[str, str, str]]:
        """PROMETHEE I: preferred, incomparable, indifferent hints."""
        flows = self.flows()
        alts = flows["Alternatif"].tolist()
        phi_p = dict(zip(alts, flows["Phi_plus"]))
        phi_m = dict(zip(alts, flows["Phi_minus"]))
        pairs = []
        for a in alts:
            for b in alts:
                if a == b:
                    continue
                if phi_p[a] >= phi_p[b] and phi_m[a] <= phi_m[b]:
                    if phi_p[a] > phi_p[b] or phi_m[a] < phi_m[b]:
                        pairs.append((a, b, "preferred"))
                    else:
                        pairs.append((a, b, "indifferent"))
                elif not (phi_p[b] >= phi_p[a] and phi_m[b] <= phi_m[a]):
                    pairs.append((a, b, "incomparable"))
        return pairs

    def rank(self) -> pd.DataFrame:
        return self.flows()
