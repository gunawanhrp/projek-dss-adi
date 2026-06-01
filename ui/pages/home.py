"""Home / landing page."""

import streamlit as st

from ui.components import dss_card, page_header
from ui.help_content import WORKFLOW
from ui.guidance import guidance_enabled


def render():
    page_header(
        "DSS Advanced Dashboard",
        "Analisis Keputusan Multikriteria — untuk mahasiswa Statistika",
    )

    st.markdown("""
**Baru pertama kali?** Buka menu **Panduan** di sidebar, atau ikuti alur di bawah.
Setiap halaman analisis memiliki penjelasan modul, langkah klik, dan cara membaca hasil.
    """)

    st.subheader("Alur kerja tugas")
    cols = st.columns(len(WORKFLOW))
    for col, w in zip(cols, WORKFLOW):
        with col:
            st.markdown(f"**{w['label']}**")
            if st.button("Buka →", key=f"go_{w['id']}", use_container_width=True):
                st.session_state.current_page = w["page"]
                st.rerun()

    st.markdown("---")
    features = [
        ("AHP", "Bobot kriteria + Consistency Ratio (CR)"),
        ("TOPSIS", "Ranking jarak ke solusi ideal (Ci)"),
        ("PROMETHEE", "Ranking aliran preferensi (Phi)"),
        ("Ketidakpastian", "Maximax, Wald, Laplace, Hurwicz, Savage"),
        ("Expected Value", "EMV & EVPI dengan probabilitas"),
        ("Sensitivitas", "Kestabilan ranking jika bobot berubah"),
    ]
    st.subheader("Modul analisis")
    cols = st.columns(3)
    for i, (title, desc) in enumerate(features):
        with cols[i % 3]:
            dss_card(f"<strong>{title}</strong><br/><span style='color:#94A3B8'>{desc}</span>")

    st.markdown("---")
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("Mulai Analisis", type="primary", use_container_width=True):
            st.session_state.current_page = "Data Input"
            st.rerun()
    with c2:
        if st.button("Dataset Contoh", use_container_width=True):
            st.session_state.current_page = "Data Input"
            st.session_state.use_sample = True
            st.rerun()
    with c3:
        if st.button("Baca Panduan Lengkap", use_container_width=True):
            st.session_state.current_page = "Panduan"
            st.rerun()

    if guidance_enabled():
        with st.expander("❓ Mana modul yang saya pakai untuk tugas?"):
            st.markdown("""
| Tipe soal di kuliah | Modul |
|---------------------|--------|
| Pilih alternatif terbaik dari banyak kriteria | Data → AHP → TOPSIS |
| Diminta bandingkan 2 metode ranking | + PROMETHEE |
| Matriks payoff, **tanpa** probabilitas | Ketidakpastian |
| Matriks payoff **dengan** probabilitas | Expected Value |
| Diminta uji kestabilan bobot | Sensitivitas |
            """)
