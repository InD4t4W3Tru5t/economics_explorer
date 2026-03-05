"""Consumer & Producer Surplus visualiser."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, TEAL, ORANGE, RED


def render():
    st.markdown("""<div class="hero">
        <h1>🟩 Consumer & Producer Surplus</h1>
        <p>Visualise the welfare gains from voluntary market exchange.</p>
    </div>""", unsafe_allow_html=True)

    col_ctrl, col_chart = st.columns([1, 1.6], gap="large")
    with col_ctrl:
        st.subheader("⚙️ Parameters")
        a = st.slider("Demand intercept", 50, 200, 120)
        b = st.slider("Demand slope",      1,  20,   5)
        c = st.slider("Supply intercept",  0,  80,  20)
        d = st.slider("Supply slope",      1,  20,   4)

        Q_eq = (a - c) / (b + d)
        P_eq = a - b * Q_eq
        CS   = 0.5 * (a - P_eq) * Q_eq
        PS   = 0.5 * (P_eq - c) * Q_eq
        TS   = CS + PS

        st.markdown("---")
        st.metric("Consumer Surplus (CS)", f"${CS:.1f}")
        st.metric("Producer Surplus (PS)", f"${PS:.1f}")
        st.metric("Total Welfare (CS+PS)", f"${TS:.1f}")
        st.info("**Consumer Surplus** = willingness to pay minus actual price paid.\n\n"
                "**Producer Surplus** = price received minus minimum acceptable price.")

    with col_chart:
        Q = np.linspace(0, a / b * 1.05, 400)
        P_d = a - b * Q
        P_s = c + d * Q

        fig = go.Figure()
        # CS shading
        q_cs = np.linspace(0, Q_eq, 200)
        fig.add_trace(go.Scatter(
            x=np.concatenate([q_cs, q_cs[::-1]]),
            y=np.concatenate([(a - b*q_cs), np.full_like(q_cs, P_eq)]),
            fill="toself", fillcolor="rgba(0,201,167,0.25)",
            line=dict(width=0), name="Consumer Surplus",
        ))
        # PS shading
        fig.add_trace(go.Scatter(
            x=np.concatenate([q_cs, q_cs[::-1]]),
            y=np.concatenate([np.full_like(q_cs, P_eq), (c + d*q_cs)[::-1]]),
            fill="toself", fillcolor="rgba(255,107,53,0.25)",
            line=dict(width=0), name="Producer Surplus",
        ))
        fig.add_trace(go.Scatter(x=Q, y=P_d, name="Demand",
                                 line=dict(color=TEAL, width=3)))
        fig.add_trace(go.Scatter(x=Q, y=P_s, name="Supply",
                                 line=dict(color=ORANGE, width=3)))
        fig.add_trace(go.Scatter(x=[Q_eq], y=[P_eq], mode="markers",
                                 marker=dict(size=14, color=RED, symbol="star"),
                                 name=f"E (P*={P_eq:.1f})"))
        fig.update_xaxes(title_text="Quantity", range=[0, a/b*1.05])
        fig.update_yaxes(title_text="Price",    range=[0, a * 1.1])
        fig.update_layout(title="Consumer & Producer Surplus",
                          legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
                          height=480, **DARK)
        st.plotly_chart(fig, use_container_width=True)
