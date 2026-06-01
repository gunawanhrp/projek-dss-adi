"""Export results to CSV ZIP and simple PDF."""

from __future__ import annotations

import io
import zipfile
from datetime import datetime

import pandas as pd
import streamlit as st


def export_csv_zip() -> bytes | None:
    """Bundle available results into a ZIP of CSV files."""
    # Only build if there's something to export
    has_results = any([
        st.session_state.get("topsis_result") is not None,
        st.session_state.get("promethee_result") is not None,
        st.session_state.get("uncertainty_results") is not None,
        st.session_state.get("ev_results") is not None,
        st.session_state.get("sensitivity_results") is not None,
        st.session_state.get("ahp_weights") is not None,
    ])
    if not has_results:
        return None

    buf = io.BytesIO()
    files_added = 0
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        if st.session_state.get("topsis_result") is not None:
            csv = st.session_state.topsis_result.to_csv(index=False)
            zf.writestr("topsis_ranking.csv", csv)
            files_added += 1
        if st.session_state.get("promethee_result") is not None:
            csv = st.session_state.promethee_result.to_csv(index=False)
            zf.writestr("promethee_ranking.csv", csv)
            files_added += 1
        if st.session_state.get("uncertainty_results") is not None:
            ur = st.session_state.uncertainty_results
            if isinstance(ur, pd.DataFrame):
                zf.writestr("uncertainty_summary.csv", ur.to_csv(index=False))
                files_added += 1
        if st.session_state.get("ev_results") is not None:
            ev = st.session_state.ev_results
            if isinstance(ev, dict) and "emv" in ev:
                zf.writestr("emv.csv", pd.Series(ev["emv"]).to_csv())
                files_added += 1
        if st.session_state.get("sensitivity_results") is not None:
            sr = st.session_state.sensitivity_results
            if isinstance(sr, pd.DataFrame):
                zf.writestr("sensitivity_simulation.csv", sr.to_csv(index=False))
                files_added += 1
        if st.session_state.get("ahp_weights") is not None:
            names = st.session_state.get("ahp_criteria_names") or []
            w = st.session_state.ahp_weights
            df = pd.DataFrame({"Kriteria": names, "Bobot": w})
            zf.writestr("ahp_weights.csv", df.to_csv(index=False))
            files_added += 1
    if files_added == 0:
        return None
    buf.seek(0)
    return bytes(buf.getvalue())


def _as_bytes(data: bytes | bytearray | None) -> bytes | None:
    """Streamlit download_button requires bytes, not bytearray."""
    if data is None:
        return None
    return bytes(data)


def export_pdf_simple(title: str = "DSS Report") -> bytes | None:
    try:
        from fpdf import FPDF
    except ImportError:
        return None
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, title, ln=True)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 8, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", ln=True)
    if st.session_state.get("topsis_result") is not None:
        pdf.ln(4)
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 8, "TOPSIS Ranking", ln=True)
        pdf.set_font("Helvetica", "", 9)
        for _, row in st.session_state.topsis_result.head(15).iterrows():
            pdf.cell(0, 6, f"Rank {int(row['Rank'])}: {row['Alternatif']} (Ci={row['Ci']:.4f})", ln=True)
    return _as_bytes(pdf.output())
