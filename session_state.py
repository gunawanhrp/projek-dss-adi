"""Session state initialization and helpers."""

import pandas as pd
import streamlit as st

DEFAULTS = {
    "raw_df": None,
    "criteria_cols": [],
    "criteria_types": {},
    "alternative_col": None,
    "ahp_matrix": None,
    "ahp_weights": None,
    "ahp_cr": None,
    "ahp_criteria_names": [],
    "topsis_result": None,
    "promethee_result": None,
    "payoff_matrix": None,
    "payoff_alternatives": [],
    "payoff_states": [],
    "uncertainty_results": None,
    "probabilities": None,
    "ev_results": None,
    "sensitivity_results": None,
    "current_page": "Beranda",
    "analysis_complete": False,
    "onboarding_done": False,
    "onboarding_step": 0,
    "show_guidance": True,
}


def init_session_state() -> None:
    for key, default in DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = default


def has_data() -> bool:
    return st.session_state.get("raw_df") is not None


def has_ahp() -> bool:
    return st.session_state.get("ahp_weights") is not None


def has_topsis() -> bool:
    return st.session_state.get("topsis_result") is not None


def get_decision_matrix() -> pd.DataFrame | None:
    df = st.session_state.get("raw_df")
    if df is None:
        return None
    alt_col = st.session_state.get("alternative_col")
    criteria = st.session_state.get("criteria_cols") or []
    if not criteria:
        return None
    if alt_col and alt_col in df.columns:
        out = df.set_index(alt_col)[criteria].copy()
    else:
        out = df[criteria].copy()
        out.index = [f"Alt_{i+1}" for i in range(len(out))]
    try:
        return out.astype(float)
    except (ValueError, TypeError):
        return None
