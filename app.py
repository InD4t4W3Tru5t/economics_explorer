"""
Economics Explorer — app.py
============================
Entry point. Sidebar navigation to all concept pages.
"""
import streamlit as st

st.set_page_config(
    page_title="Economics Explorer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.hero {
    background: linear-gradient(135deg, #001a14, #003d2e, #005c44);
    border-radius:16px; padding:2.5rem 2rem;
    margin-bottom:1.5rem; text-align:center;
}
.hero h1 { color:#00c9a7; font-size:2.6rem; margin:0; }
.hero p  { color:#a0ffe8; font-size:1.1rem; margin-top:.5rem; }
.concept-card {
    background:#1a1f2e; border:1px solid #00c9a733;
    border-radius:12px; padding:1rem 1.2rem; margin-bottom:.6rem;
}
div[data-testid="metric-container"] {
    background:#1a1f2e; border:1px solid #00c9a733;
    border-radius:12px; padding:.8rem;
}
[data-testid="stSidebar"] { background:#0d1117; }
</style>
""", unsafe_allow_html=True)

PAGES = {
    "🏠 Overview":                   "src.page_overview",
    "⚖️ Supply & Demand":            "src.page_supply_demand",
    "📐 Elasticity":                 "src.page_elasticity",
    "🟩 Surplus & Welfare":          "src.page_surplus",
    "🏛️ Market Interventions":       "src.page_interventions",
    "🌱 Solow Growth Model":         "src.page_solow",
    "🔄 Production Possibility":     "src.page_ppf",
    "📉 Phillips Curve":             "src.page_phillips",
    "📊 Lorenz & Gini":              "src.page_lorenz",
}

st.sidebar.markdown("## 📊 Economics Explorer")
st.sidebar.markdown("---")
selection = st.sidebar.radio("Navigate", list(PAGES.keys()))
st.sidebar.markdown("---")
st.sidebar.info("Covers Micro & Macro concepts:\nSupply/Demand · Elasticity · Solow · PPF · Phillips · Gini")

import importlib
importlib.import_module(PAGES[selection]).render()
