"""Number and table formatting."""

from __future__ import annotations

import pandas as pd


def format_matrix(df: pd.DataFrame, decimals: int = 4) -> pd.DataFrame:
    return df.round(decimals)
