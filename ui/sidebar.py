"""Sidebar navigation and export."""

import streamlit as st

from session_state import has_ahp, has_data, has_topsis
from utils.export import export_csv_zip, export_pdf_simple

PAGES = [
    "Beranda",
    "Panduan",
    "Data Input",
    "AHP",
    "TOPSIS",
    "PROMETHEE",
    "Ketidakpastian",
    "Expected Value",
    "Sensitivitas",
]


def render_sidebar() -> str:
    st.sidebar.markdown("### DSS Dashboard")
    st.sidebar.caption("Teori Pengambilan Keputusan")

    st.sidebar.markdown("---")
    current = st.session_state.get("current_page", "Beranda")
    idx = PAGES.index(current) if current in PAGES else 0
    page = st.sidebar.radio("Navigasi", PAGES, index=idx)
    st.session_state.current_page = page

    st.sidebar.markdown("---")
    st.session_state.show_guidance = st.sidebar.checkbox(
        "Tampilkan panduan kontekstual",
        value=st.session_state.get("show_guidance", True),
        help="Stepper, penjelasan modul, dan interpretasi hasil di setiap halaman.",
    )
    if st.sidebar.button("🎓 Ulangi onboarding", use_container_width=True):
        st.session_state.onboarding_done = False
        st.session_state.onboarding_step = 0
        st.session_state.current_page = "Beranda"
        st.rerun()

    st.sidebar.markdown("---")
    st.sidebar.markdown("**Progress tugas**")
    st.sidebar.markdown("✅ Data" if has_data() else "⏳ Data")
    st.sidebar.markdown("✅ AHP" if has_ahp() else "⏳ AHP")
    st.sidebar.markdown("✅ TOPSIS" if has_topsis() else "⏳ TOPSIS")
    if not has_data():
        st.sidebar.info("Mulai dari **Data Input** atau baca **Panduan**.")

    st.sidebar.markdown("---")
    st.sidebar.markdown("**Export**")
    zip_bytes = export_csv_zip()
    pdf_bytes = export_pdf_simple()
    if zip_bytes:
        st.sidebar.download_button(
            "Download ZIP (CSV)",
            data=zip_bytes,
            file_name="dss_results.zip",
            mime="application/zip",
            use_container_width=True,
        )
    if pdf_bytes:
        st.sidebar.download_button(
            "Download PDF",
            data=pdf_bytes,
            file_name="dss_report.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
    if not zip_bytes and not pdf_bytes:
        st.sidebar.caption("Jalankan analisis dulu (minimal TOPSIS atau AHP) untuk export.")

    return page
