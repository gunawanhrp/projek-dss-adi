"""TOPSIS analysis page."""

import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from core.topsis import TOPSISCalculator
from session_state import get_decision_matrix
from ui.components import page_header
from ui.guidance import render_page_shell, render_prerequisite_alert, render_result_card, render_tab_help_topsis
from ui.styles import CHART_COLORS


def render():
    page_header("TOPSIS", "Technique for Order Preference by Similarity to Ideal Solution")
    render_page_shell("topsis", "TOPSIS")
    render_prerequisite_alert("topsis")

    dm = get_decision_matrix()
    weights = st.session_state.get("ahp_weights")
    if dm is None:
        st.warning("Muat data terlebih dahulu.")
        return
    if weights is None:
        st.warning("Hitung bobot AHP terlebih dahulu, atau gunakan bobot seragam.")
        weights = np.ones(len(dm.columns)) / len(dm.columns)

    criteria_types = [
        st.session_state.criteria_types.get(c, "benefit") for c in dm.columns
    ]

    if st.button("Hitung TOPSIS", type="primary"):
        calc = TOPSISCalculator(dm, weights, criteria_types)
        result = calc.rank()
        st.session_state.topsis_result = result
        st.session_state.topsis_calc_dm = dm.copy()
        st.session_state.topsis_calc_weights = weights.copy()
        st.session_state.topsis_calc_types = criteria_types[:]

    # Use cached result if available
    result = st.session_state.get("topsis_result")
    if result is None:
        st.info("Klik **Hitung TOPSIS** untuk menjalankan analisis.")
        return

    # Rebuild calc from cached inputs for tab display
    cached_dm = st.session_state.get("topsis_calc_dm", dm)
    cached_weights = st.session_state.get("topsis_calc_weights", weights)
    cached_types = st.session_state.get("topsis_calc_types", criteria_types)
    calc = TOPSISCalculator(cached_dm, cached_weights, cached_types)

    tabs = st.tabs([
        "Matriks Awal", "Matriks Berbobot", "Solusi Ideal",
        "Jarak & Skor", "Ranking Final",
    ])

    with tabs[0]:
        render_tab_help_topsis(0)
        st.dataframe(dm, use_container_width=True)
        st.dataframe(calc.normalize_matrix().round(4), use_container_width=True)

    with tabs[1]:
        render_tab_help_topsis(1)
        wn = calc.weighted_normalized_matrix().round(4)
        st.dataframe(wn, use_container_width=True)
        fig = px.imshow(wn, color_continuous_scale="Viridis", aspect="auto")
        fig.update_layout(template="plotly_dark", title="Heatmap Matriks Berbobot")
        st.plotly_chart(fig, use_container_width=True)

    with tabs[2]:
        render_tab_help_topsis(2)
        a_plus, a_minus = calc.ideal_solutions()
        st.write("A+ (ideal positif):", a_plus.round(4))
        st.write("A- (ideal negatif):", a_minus.round(4))

    with tabs[3]:
        render_tab_help_topsis(3)
        d_plus, d_minus = calc.euclidean_distances()
        st.dataframe(result[["Alternatif", "D_plus", "D_minus", "Ci"]], use_container_width=True)

    with tabs[4]:
        render_tab_help_topsis(4)
        best = result.loc[result["Rank"] == 1, "Alternatif"].iloc[0]
        best_ci = result.loc[result["Rank"] == 1, "Ci"].iloc[0]
        render_result_card(
            "Ranking TOPSIS",
            f"""
- **Alternatif terbaik (Rank 1):** {best} dengan **Ci = {best_ci:.4f}**
- **Ci** mendekati 1 = sangat dekat ke solusi ideal; mendekati 0 = jauh dari ideal
- Untuk laporan: sebutkan juga alternatif peringkat 2–3 dan selisih Ci-nya
            """,
        )
        fig = px.bar(
            result.sort_values("Ci", ascending=True),
            x="Ci", y="Alternatif", orientation="h",
            color="Ci", color_continuous_scale=["#334155", "#6366F1"],
            text="Ci",
        )
        fig.update_traces(texttemplate="%{text:.3f}", textposition="outside")
        fig.update_layout(template="plotly_dark", showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(result, use_container_width=True)

        top = result.nsmallest(min(5, len(result)), "Rank")
        if len(dm.columns) >= 2 and len(top) > 0:
            radar_src = dm.loc[top["Alternatif"]].reset_index()
            id_col = radar_src.columns[0]
            radar_df = radar_src.melt(id_vars=id_col, var_name="Kriteria", value_name="Nilai")
            fig2 = px.line_polar(
                radar_df, r="Nilai", theta="Kriteria", color=id_col,
                line_close=True, color_discrete_sequence=CHART_COLORS,
            )
            fig2.update_layout(template="plotly_dark", title="Radar Top 5")
            st.plotly_chart(fig2, use_container_width=True)
