"""CSV upload, parse, validate."""

from __future__ import annotations

import io
from pathlib import Path

import pandas as pd

MAX_SIZE_MB = 50


def parse_csv(file_bytes: bytes, filename: str = "") -> pd.DataFrame:
    size_mb = len(file_bytes) / (1024 * 1024)
    if size_mb > MAX_SIZE_MB:
        raise ValueError(f"File terlalu besar ({size_mb:.1f} MB). Maksimal {MAX_SIZE_MB} MB.")
    try:
        return pd.read_csv(io.BytesIO(file_bytes))
    except Exception as e:
        raise ValueError(f"Format CSV tidak valid: {e}") from e


def load_sample(name: str) -> pd.DataFrame:
    base = Path(__file__).resolve().parent.parent / "data" / "sample_datasets"
    path = base / name
    if not path.exists():
        raise FileNotFoundError(f"Dataset contoh tidak ditemukan: {name}")
    return pd.read_csv(path)


def validate_schema(df: pd.DataFrame) -> tuple[bool, str, list[str]]:
    if df.empty:
        return False, "Dataset kosong", []
    numeric = df.select_dtypes(include="number").columns.tolist()
    if len(numeric) < 2:
        return False, "Minimal 2 kolom numerik (kriteria) diperlukan", []
    return True, "", numeric


def get_stats(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    return df[cols].describe().T[["mean", "min", "max", "std"]].round(4)
