"""PROMETHEE analysis page."""

import numpy as np
import plotly.express as px
import streamlit as st

from core.promethee import PREF_TYPES, PROMETHEECalculator
from session_state import get_decision_matrix
from ui.components import page_header
from ui.guidance import render_page_shell, render_prerequisite_alert, render_result_card


def render():
    page_header("PROMETHEE", "Preference ranking — flows & net Phi")
    render_page_shell("promethee", "PROMETHEE")
    render_prerequisite_alert("promethee")

    dm = get_decision_matrix()
    if dm is None:
        st.warning("Muat data terlebih dahulu.")
        return
    if len(dm) > 100:
        st.error("Maksimal 100 alternatif untuk PROMETHEE.")
        return

    weights = st.session_state.get("ahp_weights")
    if weights is None:
        weights = np.ones(len(dm.columns)) / len(dm.columns)

    criteria_types = [
        st.session_state.criteria_types.get(c, "benefit") for c in dm.columns
    ]

    st.subheader("Preference Function per Kriteria")
    pref_types, q_params, p_params = [], [], []
    for c in dm.columns:
        c1, c2, c3 = st.columns(3)
        with c1:
            pt = st.selectbox(f"{c} — tipe", PREF_TYPES, key=f"pref_{c}")
        with c2:
            q = st.number_input(f"{c} — q", 0.0, key=f"q_{c}")
        with c3:
            p = st.number_input(f"{c} — p", 0.1, key=f"p_{c}")
        pref_types.append(pt)
        q_params.append(q)
        p_params.append(p)

    if st.button("Hitung PROMETHEE", type="primary"):
        with st.spinner("Menghitung PROMETHEE..."):
            try:
                calc = PROMETHEECalculator(
                    dm, weights, criteria_types, pref_types, q_params, p_params
                )
                result = calc.rank()
                st.session_state.promethee_result = result
            except ValueError as e:
                st.error(str(e))
                return

    result = st.session_state.get("promethee_result")
    if result is None:
        st.info("Klik **Hitung PROMETHEE** untuk menjalankan analisis.")
        return

    fig = px.bar(
        result, x="Alternatif", y=["Phi_plus", "Phi_minus", "Phi"],
        barmode="group", color_discrete_sequence=["#6366F1", "#38BDF8", "#34D399"],
    )
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(result, use_container_width=True)

    best = result.loc[result["Rank_II"] == 1, "Alternatif"].iloc[0]
    best_phi = result.loc[result["Rank_II"] == 1, "Phi"].iloc[0]
    render_result_card(
        "Ranking PROMETHEE II",
        f"""
- **Alternatif terbaik:** {best} (Phi = {best_phi:.4f})
- **Phi** besar = sering mengalahkan alternatif lain dalam perbandingan berpasangan
- Jika berbeda dengan TOPSIS, jelaskan di laporan: metode mengukur hal yang berbeda
        """,
    )

    topsis = st.session_state.get("topsis_result")
    if topsis is not None:
        st.subheader("Perbandingan TOPSIS vs PROMETHEE")
        comp = topsis[["Alternatif", "Rank"]].merge(
            result[["Alternatif", "Rank_II"]],
            on="Alternatif",
        )
        comp.columns = ["Alternatif", "Rank_TOPSIS", "Rank_PROMETHEE"]
        st.dataframe(comp, use_container_width=True)
