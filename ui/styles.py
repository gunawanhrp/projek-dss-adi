"""Global CSS injection."""

import streamlit as st

CHART_COLORS = [
    "#6366F1", "#38BDF8", "#34D399", "#FBBF24",
    "#F472B6", "#A78BFA", "#FB923C", "#22D3EE",
]

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
  --color-primary-900: #0F172A;
  --color-primary-800: #1E293B;
  --color-primary-700: #334155;
  --color-accent-500: #6366F1;
  --color-accent-400: #818CF8;
  --color-success: #10B981;
  --color-warning: #F59E0B;
  --color-error: #EF4444;
  --text-primary: #F1F5F9;
  --text-secondary: #94A3B8;
  --surface-card: rgba(30, 41, 59, 0.8);
  --border-subtle: rgba(148, 163, 184, 0.12);
}

html, body, [class*="css"] {
  font-family: 'Plus Jakarta Sans', sans-serif !important;
}

.main .block-container { padding-top: 1.5rem; max-width: 1200px; }

.dss-card {
  background: var(--surface-card);
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 16px;
}

.dss-badge {
  display: inline-flex;
  align-items: center;
  padding: 4px 10px;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 600;
}
.dss-badge--success { background: rgba(16,185,129,0.15); color: #10B981; }
.dss-badge--warning { background: rgba(245,158,11,0.15); color: #F59E0B; }
.dss-badge--error { background: rgba(239,68,68,0.15); color: #EF4444; }
.dss-badge--info { background: rgba(56,189,248,0.15); color: #38BDF8; }

.dss-metric-label { font-size: 0.875rem; color: var(--text-secondary); }
.dss-metric-value { font-size: 1.75rem; font-weight: 700; color: var(--text-primary); }

.hero-title {
  font-size: 2rem;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 0.5rem;
}
.hero-sub { color: var(--text-secondary); font-size: 1.1rem; }

section[data-testid="stSidebar"] {
  background-color: #1E293B !important;
}

.stButton > button[kind="primary"] {
  background: linear-gradient(135deg, #6366F1, #818CF8) !important;
  border: none !important;
  border-radius: 8px !important;
}

[data-testid="stFileUploader"] section {
  border: 2px dashed rgba(99, 102, 241, 0.4) !important;
  border-radius: 12px !important;
  padding: 2rem !important;
}

.stTabs [data-baseweb="tab-list"] { gap: 8px; }
.stTabs [data-baseweb="tab"] {
  border-radius: 8px;
  padding: 8px 16px;
}

.dss-help-banner {
  background: rgba(99, 102, 241, 0.12);
  border-left: 4px solid #6366F1;
  padding: 12px 16px;
  border-radius: 0 8px 8px 0;
  margin-bottom: 1rem;
  font-size: 0.9rem;
  color: #94A3B8;
}
</style>
"""


def inject_styles() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
