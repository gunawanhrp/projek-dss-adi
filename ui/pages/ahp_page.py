"""AHP weights page."""

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from core.ahp import AHPCalculator
from session_state import get_decision_matrix
from ui.components import dss_badge, page_header
from ui.guidance import render_page_shell, render_prerequisite_alert, render_result_card


def render():
    page_header("AHP Weights", "Matriks perbandingan berpasangan & Consistency Ratio")
    render_page_shell("ahp", "AHP")
    if not render_prerequisite_alert("ahp"):
        return

    dm = get_decision_matrix()
    if dm is None:
        st.warning("Muat data di halaman Data Input terlebih dahulu.")
        return

    criteria = list(dm.columns)
    n = len(criteria)
    st.session_state.ahp_criteria_names = criteria

    if "ahp_inputs" not in st.session_state or len(st.session_state.ahp_inputs) != n:
        st.session_state.ahp_inputs = {(i, j): 1.0 for i in range(n) for j in range(i + 1, n)}

    col_l, col_r = st.columns(2)
    with col_l:
        st.subheader("Input Matriks")
        for i in range(n):
            for j in range(i + 1, n):
                key = (i, j)
                val = st.number_input(
                    f"{criteria[i]} vs {criteria[j]}",
                    min_value=1 / 9,
                    max_value=9.0,
                    value=float(st.session_state.ahp_inputs.get(key, 1.0)),
                    step=0.1,
                    key=f"ahp_{i}_{j}",
                )
                st.session_state.ahp_inputs[key] = val

        if st.button("Reset Matrix"):
            st.session_state.ahp_inputs = {(i, j): 1.0 for i in range(n) for j in range(i + 1, n)}
            st.rerun()

    matrix = AHPCalculator.build_matrix_from_upper(st.session_state.ahp_inputs, n)
    calc = AHPCalculator(criteria, matrix)
    weights = calc.get_weights()
    cr_info = calc.compute_consistency_ratio()

    with col_r:
        st.subheader("Hasil")
        if cr_info["CR"] < 0.05:
            dss_badge(f"CR = {cr_info['CR']:.4f} — Konsisten", "success")
        elif cr_info["CR"] < 0.1:
            dss_badge(f"CR = {cr_info['CR']:.4f} — Perhatian", "warning")
        else:
            dss_badge(f"CR = {cr_info['CR']:.4f} — Inkonsisten", "error")
            st.warning("CR > 0.1 — revisi perbandingan disarankan.")

        st.metric("CI", f"{cr_info['CI']:.4f}")
        st.metric("λ max", f"{cr_info['lambda_max']:.4f}")

        w_df = pd.DataFrame({"Kriteria": criteria, "Bobot": weights})
        st.dataframe(w_df, use_container_width=True)

        fig = px.bar(
            w_df, x="Bobot", y="Kriteria", orientation="h",
            color_discrete_sequence=["#6366F1"],
        )
        fig.update_layout(template="plotly_dark", height=300)
        st.plotly_chart(fig, use_container_width=True)

    if st.button("Simpan Bobot", type="primary"):
        st.session_state.ahp_matrix = matrix
        st.session_state.ahp_weights = weights
        st.session_state.ahp_cr = cr_info["CR"]
        st.success("Bobot AHP tersimpan untuk TOPSIS & PROMETHEE.")
        top_idx = int(weights.argmax())
        render_result_card(
            "Bobot & CR setelah disimpan",
            f"""
- **Kriteria terpenting:** {criteria[top_idx]} (bobot {weights[top_idx]:.3f})
- **CR = {cr_info['CR']:.4f}** — {'konsisten untuk laporan' if cr_info['CR'] < 0.1 else 'perbaiki perbandingan sebelum laporan final'}
- Langkah berikutnya: buka **TOPSIS** untuk melihat ranking alternatif.
            """,
        )
