"""Sensitivity analysis page."""

import numpy as np
import plotly.express as px
import streamlit as st

from core.sensitivity import SensitivityEngine
from session_state import get_decision_matrix
from ui.components import dss_card, page_header
from ui.guidance import render_page_shell, render_prerequisite_alert, render_result_card


def render():
    page_header("Analisis Sensitivitas", "Variasi bobot kriteria → stabilitas ranking TOPSIS")
    render_page_shell("sensitivity", "Sensitivitas")
    render_prerequisite_alert("sensitivity")

    dm = get_decision_matrix()
    weights = st.session_state.get("ahp_weights")
    if dm is None:
        st.warning("Muat data terlebih dahulu.")
        return
    if weights is None:
        weights = np.ones(len(dm.columns)) / len(dm.columns)
        st.info("Menggunakan bobot seragam (AHP belum dihitung).")

    criteria = list(dm.columns)
    criteria_types = [
        st.session_state.criteria_types.get(c, "benefit") for c in criteria
    ]

    crit_idx = st.selectbox("Kriteria divariasikan", range(len(criteria)), format_func=lambda i: criteria[i])
    range_choice = st.multiselect(
        "Rentang variasi (%)",
        [-30, -20, -10, 0, 10, 20, 30],
        default=[-20, -10, 0, 10, 20],
    )

    if st.button("Jalankan Simulasi", type="primary") and range_choice:
        with st.spinner("Menjalankan simulasi sensitivitas..."):
            engine = SensitivityEngine(dm, weights, criteria_types, criteria)
            sim = engine.run(crit_idx, range_choice)
            st.session_state.sensitivity_results = sim

            fig = px.line(
                sim, x="pct_change", y="Ci", color="Alternatif",
                markers=True, title=f"Stabilitas skor — variasi {criteria[crit_idx]}",
            )
            fig.update_layout(
                template="plotly_dark",
                xaxis_title="% perubahan bobot",
                yaxis_title="Skor Ci (TOPSIS)",
            )
            st.plotly_chart(fig, use_container_width=True)

            changes = engine.rank_change_points(sim)
            if not changes.empty:
                st.subheader("Titik Perubahan Ranking")
                st.dataframe(changes, use_container_width=True)

            sensitive = engine.most_sensitive_criterion([-20, 0, 20])
            dss_card(f"<strong>Insight</strong>: Kriteria paling sensitif (ujian cepat): {sensitive}")
            render_result_card(
                "Grafik stabilitas",
                f"""
- Sumbu X = % perubahan bobot kriteria **{criteria[crit_idx]}**
- Jika garis alternatif **bersilangan**, ranking bisa berubah → keputusan sensitif
- Kriteria **{sensitive}** paling sering memengaruhi peringkat dalam uji cepat
- Untuk laporan: simpulkan apakah rekomendasi TOPSIS **robust** atau **bergantung bobot**
                """,
            )

            st.dataframe(sim, use_container_width=True)
