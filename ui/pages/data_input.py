"""Data upload and criteria configuration."""

import streamlit as st

from ui.components import page_header
from ui.guidance import render_page_shell, render_quick_tip
from utils import csv_handler
from utils.validators import check_missing_values, validate_numeric_cols


def _apply_sample(name: str):
    df = csv_handler.load_sample(name)
    st.session_state.raw_df = df
    numeric = df.select_dtypes(include="number").columns.tolist()
    text_cols = [c for c in df.columns if c not in numeric]
    st.session_state.alternative_col = text_cols[0] if text_cols else None
    st.session_state.criteria_cols = numeric
    # Default sensible benefit/cost types per dataset
    default_cost_cols = {"Risiko", "risiko", "Biaya", "biaya", "Harga", "harga"}
    st.session_state.criteria_types = {
        c: ("cost" if c in default_cost_cols else "benefit") for c in numeric
    }
    st.success(f"Dataset contoh dimuat: {name}")


def render():
    page_header("Data Input", "Upload CSV atau gunakan dataset contoh")
    render_page_shell("data", "Data Input")

    if st.session_state.get("use_sample", False):
        st.session_state.use_sample = False
        _apply_sample("investasi_saham.csv")

    render_quick_tip(
        "Untuk latihan pertama, klik **Investasi Saham** di bawah — tidak perlu upload file."
    )

    uploaded = st.file_uploader("Upload CSV (maks. 50 MB)", type=["csv"])
    if uploaded:
        try:
            df = csv_handler.parse_csv(uploaded.getvalue(), uploaded.name)
            ok, msg, numeric = csv_handler.validate_schema(df)
            if ok:
                st.session_state.raw_df = df
                st.toast("Data berhasil dimuat")
            else:
                st.error(msg)
        except ValueError as e:
            st.error(str(e))

    st.markdown("**Dataset Contoh**")
    s1, s2, s3 = st.columns(3)
    samples = [
        ("investasi_saham.csv", s1),
        ("seleksi_vendor.csv", s2),
        ("penilaian_karyawan.csv", s3),
    ]
    for fname, col in samples:
        with col:
            if st.button(fname.replace(".csv", "").replace("_", " ").title(), key=f"sample_{fname}"):
                _apply_sample(fname)

    df = st.session_state.get("raw_df")
    if df is None:
        st.info("Upload CSV atau pilih dataset contoh untuk memulai.")
        return

    st.subheader("Preview (10 baris)")
    st.dataframe(df.head(10), use_container_width=True)

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    text_cols = [c for c in df.columns if c not in numeric_cols]

    alt_options = [None] + text_cols
    default_alt_idx = 1 if text_cols else 0
    alt_col = st.selectbox(
        "Kolom alternatif (nama kandidat)",
        options=alt_options,
        index=default_alt_idx,
        format_func=lambda x: "(indeks baris)" if x is None else x,
    )
    st.session_state.alternative_col = alt_col

    selected = st.multiselect("Kolom kriteria", numeric_cols, default=numeric_cols)
    st.session_state.criteria_cols = selected

    missing = check_missing_values(df, selected) if selected else 0
    if missing > 0:
        strategy = st.radio("Penanganan missing values", ["Isi dengan mean", "Hapus baris"])
        if strategy == "Isi dengan mean":
            for c in selected:
                df[c] = df[c].fillna(df[c].mean())
        else:
            df = df.dropna(subset=selected)
        st.session_state.raw_df = df

    if selected:
        st.subheader("Tipe Kriteria")
        types = {}
        cols = st.columns(min(len(selected), 4))
        for i, c in enumerate(selected):
            with cols[i % len(cols)]:
                types[c] = st.selectbox(c, ["benefit", "cost"], key=f"type_{c}")
        st.session_state.criteria_types = types
        ok, err = validate_numeric_cols(df, selected)
        if not ok:
            st.error(err)
        else:
            st.subheader("Statistik Deskriptif")
            st.dataframe(csv_handler.get_stats(df, selected), use_container_width=True)

    if st.button("Lanjut ke AHP", type="primary") and selected:
        st.session_state.current_page = "AHP"
        st.rerun()
