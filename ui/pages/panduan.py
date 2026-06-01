"""Halaman panduan lengkap dan glosarium."""

import streamlit as st

from ui.components import page_header
from ui.help_content import GLOSSARY, MODULES, ONBOARDING_STEPS, WORKFLOW
def render():
    page_header(
        "Panduan Lengkap",
        "Referensi untuk tugas Teori Pengambilan Keputusan",
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "Mulai Cepat", "Alur Kerja", "Modul per Modul", "Glosarium",
    ])

    with tab1:
        st.markdown("""
### Untuk pemula (5 menit)

1. Buka **Data Input** → klik **Investasi Saham** (contoh).  
2. Klik **Lanjut ke AHP** → isi perbandingan → **Simpan Bobot**.  
3. Buka **TOPSIS** → lihat tab **Ranking Final** → catat alternatif Rank 1.  
4. (Opsional) **PROMETHEE**, **Sensitivitas**, **Export** di sidebar.

**Dua jalur tugas:**

| Jenis tugas | Halaman yang dipakai |
|-------------|---------------------|
| Multi-kriteria (pilih terbaik dari banyak atribut) | Data → AHP → TOPSIS (+ PROMETHEE) |
| Payoff + kondisi alam (tanpa probabilitas) | Ketidakpastian |
| Payoff + probabilitas | Expected Value |
        """)
        if st.button("Tampilkan ulang onboarding", type="secondary"):
            st.session_state.onboarding_done = False
            st.session_state.onboarding_step = 0
            st.session_state.current_page = "Beranda"
            st.rerun()
        st.caption("Onboarding akan muncul otomatis di halaman Beranda.")

    with tab2:
        st.markdown("### Alur kerja 7 langkah")
        for w in WORKFLOW:
            st.markdown(f"- **{w['label']}** → menu `{w['page']}`")
        st.markdown("---")
        st.markdown("### Checklist laporan")
        st.checkbox("Saya menjelaskan sumber data (CSV / contoh)")
        st.checkbox("Saya menyebut tipe kriteria benefit/cost")
        st.checkbox("Saya melaporkan bobot AHP dan nilai CR")
        st.checkbox("Saya membandingkan minimal satu metode ranking")
        st.checkbox("Saya menafsirkan hasil (bukan hanya screenshot)")

    with tab3:
        for mid, mod in MODULES.items():
            if mid == "panduan":
                continue
            with st.expander(f"**{mod['title']}** — {mod.get('subtitle', '')}"):
                st.markdown(mod.get("when_to_use", ""))
                st.markdown(mod.get("concept", ""))
                if mod.get("steps"):
                    st.markdown("**Langkah:**")
                    for i, s in enumerate(mod["steps"], 1):
                        st.markdown(f"{i}. {s}")
                if mod.get("results"):
                    st.markdown(mod.get("results"))
                if mod.get("tips"):
                    for t in mod["tips"]:
                        st.markdown(f"- {t}")

    with tab4:
        st.markdown("### Glosarium istilah")
        for term, definition in GLOSSARY:
            st.markdown(f"**{term}** — {definition}")
        st.markdown("---")
        st.markdown("### Skala AHP (Saaty) — contoh")
        import pandas as pd
        st.dataframe(
            pd.DataFrame({
                "Nilai": [1, 3, 5, 7, 9],
                "Arti": [
                    "Sama penting",
                    "Sedikit lebih penting",
                    "Lebih penting",
                    "Sangat lebih penting",
                    "Mutlak lebih penting",
                ],
            }),
            hide_index=True,
            use_container_width=True,
        )
