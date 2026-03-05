"""Elasticity page — PED, PES, cross-price, income elasticity."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, TEAL, ORANGE, RED, GREEN, YELLOW, BLUE, fig_base


def _ped_label(ped):
    a = abs(ped)
    if a > 1:   return "🔓 Elastic",      "Consumer is price-sensitive. Small price change → large Q change."
    if a < 1:   return "🔒 Inelastic",    "Consumer is price-insensitive. Large price change → small Q change."
    return          "⚖️ Unit Elastic",  "1% price change → exactly 1% quantity change. Total revenue unchanged."


def render():
    st.markdown("""<div class="hero">
        <h1>📐 Price Elasticity</h1>
        <p>Understand how sensitive demand is to price — and why it matters for revenue.</p>
    </div>""", unsafe_allow_html=True)

    st.latex(r"PED = \frac{\% \Delta Q_d}{\% \Delta P} = \frac{dQ}{dP} \cdot \frac{P}{Q}")

    tab1, tab2, tab3 = st.tabs(["📐 PED Calculator", "📊 Elasticity Curves", "💰 Total Revenue Test"])

    # ── TAB 1: PED Calculator ─────────────────────────────────────────────────
    with tab1:
        col_a, col_b = st.columns(2, gap="large")
        with col_a:
            st.subheader("Price Change")
            p1 = st.number_input("Original Price (P1)", 1.0, 1000.0, 10.0)
            p2 = st.number_input("New Price (P2)",      1.0, 1000.0, 12.0)
        with col_b:
            st.subheader("Quantity Change")
            q1 = st.number_input("Original Quantity (Q1)", 1.0, 10000.0, 100.0)
            q2 = st.number_input("New Quantity (Q2)",      1.0, 10000.0, 85.0)

        pct_p = (p2 - p1) / p1 * 100
        pct_q = (q2 - q1) / q1 * 100
        ped   = pct_q / pct_p if pct_p != 0 else float("inf")
        label, desc = _ped_label(ped)

        st.markdown("---")
        m1, m2, m3 = st.columns(3)
        m1.metric("% ΔPrice",    f"{pct_p:+.2f}%")
        m2.metric("% ΔQuantity", f"{pct_q:+.2f}%")
        m3.metric("PED",         f"{ped:.3f}")
        st.success(f"**{label}** — {desc}")

        rev1 = p1 * q1; rev2 = p2 * q2
        col_r1, col_r2, col_r3 = st.columns(3)
        col_r1.metric("Revenue Before", f"${rev1:,.0f}")
        col_r2.metric("Revenue After",  f"${rev2:,.0f}", delta=f"${rev2-rev1:+,.0f}")
        col_r3.metric("Revenue Rule",   "↑ price → ↑ revenue" if abs(ped)<1 else
                                         "↑ price → ↓ revenue" if abs(ped)>1 else
                                         "No revenue change")

    # ── TAB 2: Elasticity Curves ──────────────────────────────────────────────
    with tab2:
        st.subheader("Elastic vs Inelastic Demand Curves")
        Q = np.linspace(1, 100, 300)
        fig = fig_base("Elastic vs Inelastic Demand Curves", height=420)
        curves = [
            ("Perfectly Inelastic (PED=0)",  40*np.ones_like(Q), "#e74c3c",   "vertical line: Q fixed regardless of P"),
            ("Inelastic (|PED|<1)",          150 - 0.8*Q,        ORANGE,      "steep slope"),
            ("Unit Elastic (|PED|=1)",       200 / Q,            YELLOW,      "rectangular hyperbola"),
            ("Elastic (|PED|>1)",            120 - 2.5*Q,        TEAL,        "flat slope"),
            ("Perfectly Elastic (PED=∞)",    60*np.ones_like(Q), BLUE,        "horizontal line: P fixed"),
        ]
        for name, P, color, note in curves:
            mask = (P > 0) & (P < 200)
            x = Q[mask] if name != "Perfectly Inelastic (PED=0)" else [40]*2
            y = P[mask] if name != "Perfectly Inelastic (PED=0)" else [0, 150]
            if name == "Perfectly Inelastic (PED=0)":
                x, y = [40, 40], [0, 150]
            fig.add_trace(go.Scatter(x=x, y=y, name=name,
                                     line=dict(color=color, width=2.5)))
        fig.update_xaxes(title_text="Quantity", range=[0, 100])
        fig.update_yaxes(title_text="Price",    range=[0, 160])
        fig.update_layout(legend=dict(orientation="h", y=-0.25, x=0.5, xanchor="center"))
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Steep = inelastic (necessities: insulin, fuel). Flat = elastic (luxuries, substitutes).")

    # ── TAB 3: Total Revenue Test ─────────────────────────────────────────────
    with tab3:
        st.subheader("Total Revenue = P × Q along a demand curve")
        b = st.slider("Demand slope steepness", 0.5, 5.0, 2.0, 0.1)
        a = 100.0
        Q2 = np.linspace(0.5, a/b - 0.5, 300)
        P2 = a - b * Q2
        TR = P2 * Q2
        PED_curve = -P2 / (b * Q2)

        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=Q2, y=TR, mode="lines",
                                  line=dict(color=TEAL, width=3),
                                  fill="tozeroy", fillcolor="rgba(0,201,167,0.1)",
                                  name="Total Revenue"))
        q_max_tr = a / (2 * b)
        fig2.add_vline(x=q_max_tr, line_dash="dash", line_color=YELLOW,
                       annotation_text="Max TR (PED=−1)")
        fig2.update_layout(title="Total Revenue Curve",
                           xaxis_title="Quantity", yaxis_title="Total Revenue",
                           height=340, **DARK)
        st.plotly_chart(fig2, use_container_width=True)
        st.info(f"Revenue is maximised at Q={q_max_tr:.1f} where PED = −1 (unit elastic). "
                "Left of peak: inelastic zone (raise price → more revenue). "
                "Right of peak: elastic zone (lower price → more revenue).")
