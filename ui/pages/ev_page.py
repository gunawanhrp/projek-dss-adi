"""Expected Value analysis page."""

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from core.expected_value import ExpectedValueAnalysis
from ui.components import dss_card, page_header
from ui.guidance import render_page_shell, render_result_card
from utils.validators import validate_probabilities


def render():
    page_header("Expected Value", "EMV & Expected Value of Perfect Information")
    render_page_shell("ev", "Expected Value")
    payoff = st.session_state.get("payoff_matrix")
    if payoff is None:
        payoff = pd.DataFrame(
            {"Baik": [100, 80], "Buruk": [20, 50]},
            index=["Alt_A", "Alt_B"],
        )
    st.markdown("Edit matriks payoff jika perlu (baris = alternatif, kolom = state of nature):")
    payoff = st.data_editor(payoff, use_container_width=True, num_rows="dynamic")
    st.session_state.payoff_matrix = payoff

    states = list(payoff.columns)
    st.subheader("Probabilitas State of Nature")
    probs = []
    cols = st.columns(len(states))
    for i, s in enumerate(states):
        with cols[i]:
            p = st.slider(s, 0.0, 1.0, 1.0 / len(states), 0.01, key=f"prob_{s}")
            probs.append(p)

    total = sum(probs)
    st.caption(f"Total probabilitas: **{total:.4f}**")
    ok, msg = validate_probabilities(probs)
    if not ok:
        st.warning(msg)

    if st.button("Hitung EMV & EVPI", type="primary") and ok:
        try:
            eva = ExpectedValueAnalysis(payoff.astype(float), np.array(probs))
            emv = eva.emv()
            evpi = eva.evpi()
            best = eva.best_alternative()

            st.session_state.probabilities = np.array(probs)
            st.session_state.ev_results = {
                "emv": emv.to_dict(),
                "evpi": evpi,
                "best": best,
            }

            fig = px.bar(
                x=emv.index, y=emv.values, labels={"x": "Alternatif", "y": "EMV"},
                color_discrete_sequence=["#6366F1"],
            )
            fig.update_layout(template="plotly_dark", title="Expected Monetary Value")
            st.plotly_chart(fig, use_container_width=True)

            dss_card(
                f"<strong>EVPI</strong>: {evpi:.2f}<br/>"
                "<span style='color:#94A3B8'>Nilai maksimum yang layak dibayar untuk informasi sempurna</span>"
            )
            dss_card(
                f"<strong>Rekomendasi</strong>: {best}<br/>"
                f"Alternatif dengan EMV tertinggi ({emv.max():.2f})"
            )
            render_result_card(
                "EMV & EVPI",
                f"""
- **EMV** = nilai harapan jika Anda risk-neutral — pilih alternatif terbesar ({best})
- **EVPI = {evpi:.2f}** — batas teoritis nilai informasi sempurna; EVPI > 0 berarti ketidakpastian berpengaruh
- Pastikan payoff dan probabilitas sesuai satuan soal (rupiah, unit, dll.)
                """,
            )
        except Exception as e:
            st.error(str(e))
