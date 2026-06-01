"""Komponen panduan, onboarding, dan penjelasan kontekstual."""

from __future__ import annotations

import streamlit as st

from session_state import has_ahp, has_data, has_topsis
from ui.help_content import GLOSSARY, MODULES, ONBOARDING_STEPS, WORKFLOW, TAB_HELP_TOPSIS


def guidance_enabled() -> bool:
    return st.session_state.get("show_guidance", True)


def render_workflow_stepper(current_page: str) -> None:
    """Stepper 7 langkah di atas konten halaman."""
    if not guidance_enabled():
        return
    labels = []
    for w in WORKFLOW:
        done = False
        if w["page"] == "Data Input":
            done = has_data()
        elif w["page"] == "AHP":
            done = has_ahp()
        elif w["page"] == "TOPSIS":
            done = has_topsis()
        active = w["page"] == current_page
        icon = "✅" if done else ("📍" if active else "○")
        labels.append(f"{icon} {w['label']}")
    st.caption(" **→** ".join(labels))


def _prereq_ok(requires: list[str]) -> tuple[bool, str]:
    checks = {
        "data": (has_data(), "Muat data di **Data Input** terlebih dahulu."),
        "ahp": (has_ahp(), "Hitung dan **Simpan Bobot** di halaman AHP (opsional tapi disarankan)."),
        "topsis": (has_topsis(), "Jalankan **TOPSIS** sekali agar ada baseline ranking."),
    }
    for req in requires:
        if req in checks and not checks[req][0]:
            return False, checks[req][1]
    return True, ""


def render_prerequisite_alert(module_id: str) -> bool:
    """Tampilkan peringatan jika prasyarat belum terpenuhi. Return False jika blokir."""
    mod = MODULES.get(module_id, {})
    requires = mod.get("requires", [])
    ok, msg = _prereq_ok(requires)
    if not ok and guidance_enabled():
        st.warning(f"**Prasyarat:** {msg}")
    return ok


def render_module_guide(module_id: str, *, show_steps: bool = True, show_results: bool = True) -> None:
    """Panel panduan modul (expander)."""
    if not guidance_enabled():
        return
    mod = MODULES.get(module_id)
    if not mod:
        return
    with st.expander(f"📘 Panduan: {mod['title']} — klik untuk membuka", expanded=False):
        st.markdown(f"**Kapan dipakai?** {mod.get('when_to_use', '')}")
        st.markdown(mod.get("concept", ""))
        if show_steps and mod.get("steps"):
            st.markdown("#### Langkah di halaman ini")
            for i, step in enumerate(mod["steps"], 1):
                st.markdown(f"{i}. {step}")
        if show_results and mod.get("results"):
            st.markdown("#### Cara membaca hasil")
            st.markdown(mod["results"])
        if mod.get("tips"):
            st.markdown("#### Tips untuk laporan")
            for tip in mod["tips"]:
                st.markdown(f"- {tip}")


def render_quick_tip(text: str) -> None:
    if guidance_enabled():
        st.info(f"💡 **Tip:** {text}")


def render_result_card(title: str, body: str) -> None:
    """Kartu interpretasi hasil setelah perhitungan."""
    if guidance_enabled():
        with st.expander(f"💡 Cara membaca: {title}", expanded=True):
            st.markdown(body)


def render_tab_help_topsis(tab_index: int) -> None:
    if not guidance_enabled():
        return
    info = TAB_HELP_TOPSIS.get(tab_index)
    if info:
        title, desc = info
        st.caption(f"**{title}** — {desc}")


# Module-level dialog definition (avoids redefining on every render)
try:
    if hasattr(st, "dialog"):
        @st.dialog("🎓 Panduan Memulai — DSS Dashboard")
        def _onboarding_dialog():
            step = st.session_state.get("onboarding_step", 0)
            data = ONBOARDING_STEPS[step]
            st.markdown(f"### {data['title']}")
            st.markdown(data["body"])
            c1, c2, c3 = st.columns(3)
            with c1:
                if step > 0 and st.button("← Sebelumnya"):
                    st.session_state.onboarding_step = step - 1
                    st.rerun()
            with c2:
                if st.button("Lewati"):
                    st.session_state.onboarding_done = True
                    st.session_state.onboarding_step = 0
                    st.rerun()
            with c3:
                if step < len(ONBOARDING_STEPS) - 1:
                    if st.button("Lanjut →", type="primary"):
                        st.session_state.onboarding_step = step + 1
                        st.rerun()
                elif st.button("Selesai ✓", type="primary"):
                    st.session_state.onboarding_done = True
                    st.session_state.onboarding_step = 0
                    st.rerun()
            st.caption(f"Langkah {step + 1} dari {len(ONBOARDING_STEPS)}")
    else:
        _onboarding_dialog = None
except Exception:
    _onboarding_dialog = None


def render_onboarding() -> None:
    """Onboarding multi-step (dialog Streamlit 1.33+ atau fallback di Beranda)."""
    if st.session_state.get("onboarding_done"):
        return

    if _onboarding_dialog is not None:
        try:
            _onboarding_dialog()
            return
        except Exception:
            pass

    # Fallback: banner di halaman
    with st.container():
        st.markdown("### 🎓 Selamat datang — baca ini dulu (±2 menit)")
        step = st.session_state.get("onboarding_step", 0)
        data = ONBOARDING_STEPS[step]
        st.markdown(data["body"])
        b1, b2, b3 = st.columns(3)
        with b1:
            if step > 0 and st.button("← Sebelumnya", key="onb_prev"):
                st.session_state.onboarding_step = step - 1
                st.rerun()
        with b2:
            if st.button("Lewati panduan", key="onb_skip"):
                st.session_state.onboarding_done = True
                st.rerun()
        with b3:
            label = "Selesai ✓" if step >= len(ONBOARDING_STEPS) - 1 else "Lanjut →"
            if st.button(label, type="primary", key="onb_next"):
                if step >= len(ONBOARDING_STEPS) - 1:
                    st.session_state.onboarding_done = True
                    st.session_state.onboarding_step = 0
                else:
                    st.session_state.onboarding_step = step + 1
                st.rerun()


def render_page_shell(module_id: str, current_page: str) -> None:
    """Stepper + panduan modul — panggil di awal setiap halaman."""
    render_workflow_stepper(current_page)
    render_module_guide(module_id)
