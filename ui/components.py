"""Reusable UI components."""

import streamlit as st


def dss_card(content_html: str) -> None:
    st.markdown(f'<div class="dss-card">{content_html}</div>', unsafe_allow_html=True)


def dss_badge(text: str, variant: str = "info") -> None:
    st.markdown(
        f'<span class="dss-badge dss-badge--{variant}">{text}</span>',
        unsafe_allow_html=True,
    )


def dss_metric(label: str, value: str, delta: str | None = None) -> None:
    delta_html = f'<div style="font-size:0.8rem;color:#10B981">{delta}</div>' if delta else ""
    st.markdown(
        f"""<div class="dss-card">
        <div class="dss-metric-label">{label}</div>
        <div class="dss-metric-value">{value}</div>{delta_html}</div>""",
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str = "") -> None:
    st.markdown(f'<p class="hero-title">{title}</p>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<p class="hero-sub">{subtitle}</p>', unsafe_allow_html=True)
