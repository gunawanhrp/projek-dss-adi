"""DSS Advanced Dashboard — Streamlit entry point."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st

from session_state import init_session_state
from ui import styles
from ui.pages import (
    ahp_page,
    data_input,
    ev_page,
    home,
    panduan,
    promethee_page,
    sensitivity_page,
    topsis_page,
    uncertainty_page,
)
from ui.guidance import render_onboarding
from ui.sidebar import render_sidebar

PAGES = {
    "Beranda": home.render,
    "Panduan": panduan.render,
    "Data Input": data_input.render,
    "AHP": ahp_page.render,
    "TOPSIS": topsis_page.render,
    "PROMETHEE": promethee_page.render,
    "Ketidakpastian": uncertainty_page.render,
    "Expected Value": ev_page.render,
    "Sensitivitas": sensitivity_page.render,
}


def main():
    st.set_page_config(
        page_title="DSS Advanced Dashboard",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    init_session_state()
    styles.inject_styles()
    if not st.session_state.get("onboarding_done") and st.session_state.get("current_page") == "Beranda":
        render_onboarding()
    page = render_sidebar()
    renderer = PAGES.get(page, home.render)
    renderer()


if __name__ == "__main__":
    main()
