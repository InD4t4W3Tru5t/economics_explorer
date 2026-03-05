"""Production Possibility Frontier — trade-offs and opportunity cost."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, TEAL, ORANGE, RED, YELLOW, GREEN


def render():
    st.markdown("""<div class="hero">
        <h1>🔄 Production Possibility Frontier</h1>
        <p>Visualise trade-offs, opportunity cost, and economic efficiency.</p>
    </div>""", unsafe_allow_html=True)

    col_ctrl, col_chart = st.columns([1, 1.6], gap="large")
    with col_ctrl:
        st.subheader("⚙️ Parameters")
        max_x  = st.slider("Max production of Good X", 10, 200, 100)
        max_y  = st.slider("Max production of Good Y", 10, 200, 80)
        concavity = st.slider("Concavity (1=linear, >1=bowed out)", 1.0, 3.0, 2.0, 0.1)
        point_x = st.slider("Current production of X", 0, max_x, max_x // 2)

        # PPF: (X/max_x)^c + (Y/max_y)^c = 1  =>  Y = max_y*(1-(X/max_x)^c)^(1/c)
        c = concavity
        Y_at_X = max_y * max(0, 1 - (point_x / max_x) ** c) ** (1 / c)
        # Opportunity cost = slope of PPF at point_x
        dx = 0.01
        Y2 = max_y * max(0, 1 - ((point_x + dx) / max_x) ** c) ** (1 / c)
        oc = abs((Y2 - Y_at_X) / dx)

        st.markdown("---")
        st.metric("Good Y produced",       f"{Y_at_X:.1f} units")
        st.metric("Opportunity Cost of X", f"{oc:.2f} units of Y foregone per X")
        st.info("**Points inside PPF** = inefficient (unused resources).\n\n"
                "**Points on PPF** = productively efficient.\n\n"
                "**Points outside PPF** = currently unattainable.")

    with col_chart:
        X = np.linspace(0, max_x, 400)
        Y = max_y * np.maximum(0, 1 - (X / max_x) ** c) ** (1 / c)

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=X, y=Y, mode="lines", name="PPF",
                                 line=dict(color=TEAL, width=3),
                                 fill="tozeroy", fillcolor="rgba(0,201,167,0.07)"))
        # Current point
        fig.add_trace(go.Scatter(x=[point_x], y=[Y_at_X], mode="markers+text",
                                 marker=dict(size=14, color=YELLOW, symbol="star"),
                                 text=[f" ({point_x:.0f}, {Y_at_X:.0f})"],
                                 textposition="top right", name="Current Point"))
        # Unattainable region label
        fig.add_annotation(x=max_x * 0.7, y=max_y * 0.7,
                           text="❌ Unattainable", showarrow=False,
                           font=dict(color=RED, size=14))
        fig.add_annotation(x=max_x * 0.3, y=max_y * 0.15,
                           text="⚠️ Inefficient", showarrow=False,
                           font=dict(color=ORANGE, size=14))

        fig.update_xaxes(title_text="Good X", range=[0, max_x * 1.1])
        fig.update_yaxes(title_text="Good Y", range=[0, max_y * 1.2])
        fig.update_layout(title="Production Possibility Frontier",
                          height=460, **DARK)
        st.plotly_chart(fig, use_container_width=True)
        st.caption("The PPF bows outward because resources are not perfectly substitutable between goods.")
