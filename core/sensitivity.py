"""TOPSIS weight sensitivity analysis."""

from __future__ import annotations

import numpy as np
import pandas as pd

from core.topsis import TOPSISCalculator


class SensitivityEngine:
    """Vary one criterion weight and re-run TOPSIS."""

    def __init__(
        self,
        decision_matrix: pd.DataFrame,
        base_weights: np.ndarray,
        criteria_types: list[str],
        criteria_names: list[str],
    ):
        self.decision_matrix = decision_matrix
        self.base_weights = np.asarray(base_weights, dtype=float)
        self.criteria_types = criteria_types
        self.criteria_names = list(criteria_names)

    def _vary_weights(self, crit_idx: int, pct: float) -> np.ndarray:
        w = self.base_weights.copy()
        w[crit_idx] = w[crit_idx] * (1 + pct / 100.0)
        w = np.maximum(w, 1e-9)
        return w / w.sum()

    def run(
        self,
        crit_idx: int,
        pct_range: list[float] | None = None,
    ) -> pd.DataFrame:
        if pct_range is None:
            pct_range = [-30, -20, -10, 0, 10, 20, 30]
        records = []
        for pct in pct_range:
            w = self._vary_weights(crit_idx, pct)
            calc = TOPSISCalculator(self.decision_matrix, w, self.criteria_types)
            ranked = calc.rank()
            for _, row in ranked.iterrows():
                records.append({
                    "pct_change": pct,
                    "Alternatif": row["Alternatif"],
                    "Ci": row["Ci"],
                    "Rank": int(row["Rank"]),
                })
        return pd.DataFrame(records)

    def rank_change_points(self, sim_df: pd.DataFrame) -> pd.DataFrame:
        changes = []
        alts = sim_df["Alternatif"].unique()
        for alt in alts:
            sub = sim_df[sim_df["Alternatif"] == alt].sort_values("pct_change")
            prev_rank = None
            for _, row in sub.iterrows():
                if prev_rank is not None and row["Rank"] != prev_rank:
                    changes.append({
                        "Alternatif": alt,
                        "pct_change": row["pct_change"],
                        "old_rank": prev_rank,
                        "new_rank": int(row["Rank"]),
                    })
                prev_rank = int(row["Rank"])
        return pd.DataFrame(changes) if changes else pd.DataFrame(
            columns=["Alternatif", "pct_change", "old_rank", "new_rank"]
        )

    def most_sensitive_criterion(self, pct_range: list[float] | None = None) -> str:
        if pct_range is None:
            pct_range = [-20, 0, 20]
        max_swings = 0
        best_crit = self.criteria_names[0]
        for i, name in enumerate(self.criteria_names):
            sim = self.run(i, pct_range)
            swings = 0
            for alt in sim["Alternatif"].unique():
                ranks = sim[sim["Alternatif"] == alt]["Rank"].unique()
                swings += len(ranks) - 1
            if swings > max_swings:
                max_swings = swings
                best_crit = name
        return best_crit
