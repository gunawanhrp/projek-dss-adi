"""Uncertainty analysis page."""

import numpy as np
import pandas as pd
import streamlit as st

from core.uncertainty import UncertaintyAnalysis
from ui.components import dss_card, page_header
from ui.guidance import render_page_shell, render_result_card


def _default_payoff() -> pd.DataFrame:
    if st.session_state.get("payoff_matrix") is not None:
        return st.session_state.payoff_matrix.copy()
    return pd.DataFrame(
        {
            "Baik": [100, 80, 60],
            "Sedang": [50, 70, 90],
            "Buruk": [-20, 10, 40],
        },
        index=["Alt_A", "Alt_B", "Alt_C"],
    )


def render():
    page_header("Ketidakpastian", "Keputusan tanpa probabilitas — 5 kriteria")
    render_page_shell("uncertainty", "Ketidakpastian")
    st.markdown("Edit matriks payoff (baris = alternatif, kolom = state of nature)")

    default = _default_payoff()
    edited = st.data_editor(default, use_container_width=True, num_rows="dynamic")
    st.session_state.payoff_matrix = edited
    st.session_state.payoff_alternatives = list(edited.index)
    st.session_state.payoff_states = list(edited.columns)

    alpha = st.slider("Parameter Hurwicz (α)", 0.0, 1.0, 0.5, 0.05)

    if st.button("Hitung Semua Kriteria", type="primary"):
        try:
            ua = UncertaintyAnalysis(edited.astype(float))
            summary = ua.summary(alpha=alpha)
            st.session_state.uncertainty_results = summary

            st.dataframe(summary, use_container_width=True)
            for method_name, fn in [
                ("Maximax", ua.maximax),
                ("Maximin", ua.maximin),
                ("Laplace", ua.laplace),
                ("Hurwicz", lambda: ua.hurwicz(alpha)),
                ("Minimax Regret", ua.minimax_regret),
            ]:
                res = fn()
                alts = ", ".join(res["alternatives"])
                dss_card(f"<strong>{method_name}</strong><br/>Rekomendasi: {alts}")
            render_result_card(
                "Membaca 5 kriteria ketidakpastian",
                """
- **Boleh menghasilkan alternatif berbeda** — pilih satu kriteria sesuai profil risiko (mis. Maximin untuk penghindar risiko)
- **Hurwicz:** α mendekati 1 = optimis; mendekati 0 = pesimis
- **Minimax Regret:** fokus pada penyesalan maksimum, bukan payoff mentah
- Di laporan: jelaskan **mengapa** Anda memilih rekomendasi salah satu kriteria
                """,
            )
        except Exception as e:
            st.error(str(e))

    if st.session_state.get("uncertainty_results") is not None:
        st.subheader("Hasil Terakhir")
        st.dataframe(st.session_state.uncertainty_results, use_container_width=True)
