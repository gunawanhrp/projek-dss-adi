"""Input validation helpers."""

from __future__ import annotations

import pandas as pd


def validate_numeric_cols(df: pd.DataFrame, cols: list[str]) -> tuple[bool, str]:
    for c in cols:
        if c not in df.columns:
            return False, f"Kolom '{c}' tidak ditemukan"
        if not pd.api.types.is_numeric_dtype(df[c]):
            try:
                pd.to_numeric(df[c], errors="raise")
            except (ValueError, TypeError):
                return False, f"Kolom '{c}' bukan numerik"
    return True, ""


def check_missing_values(df: pd.DataFrame, cols: list[str]) -> int:
    return int(df[cols].isna().sum().sum())


def validate_probabilities(probs: list[float], tol: float = 1e-3) -> tuple[bool, str]:
    s = sum(probs)
    if abs(s - 1.0) > tol:
        return False, f"Total probabilitas = {s:.4f}, harus 1.0"
    if any(p < 0 for p in probs):
        return False, "Probabilitas tidak boleh negatif"
    return True, ""


def validate_payoff_matrix(df: pd.DataFrame) -> tuple[bool, str]:
    if df.empty:
        return False, "Matriks payoff kosong"
    if not df.select_dtypes(include="number").shape[1] == df.shape[1]:
        return False, "Semua sel payoff harus numerik"
    return True, ""
