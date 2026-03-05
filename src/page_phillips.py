"""Phillips Curve — short-run inflation/unemployment trade-off."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, TEAL, ORANGE, RED, YELLOW


def render():
    st.markdown("""<div class="hero">
        <h1>📉 Phillips Curve</h1>
        <p>The short-run trade-off between inflation and unemployment.</p>
    </div>""", unsafe_allow_html=True)

    st.latex(r"\pi = \pi^e - \beta (u - u^*)")
    st.markdown("Where π = inflation, πᵉ = expected inflation, u = unemployment, u* = natural rate, β = sensitivity.")

    col_ctrl, col_chart = st.columns([1, 1.6], gap="large")
    with col_ctrl:
        st.subheader("🎚️ Parameters")
        pi_e   = st.slider("Expected inflation πᵉ (%)", 0.0, 10.0, 2.0, 0.1)
        u_star = st.slider("Natural unemployment u* (%)", 2.0, 8.0, 5.0, 0.1)
        beta   = st.slider("Sensitivity β", 0.2, 2.0, 0.8, 0.1)
        u_now  = st.slider("Current unemployment u (%)", 1.0, 15.0, 6.0, 0.1)

        pi_now = pi_e - beta * (u_now - u_star)
        st.markdown("---")
        st.metric("Current Inflation π", f"{pi_now:.2f}%")
        st.metric("Unemployment Gap", f"{u_now - u_star:+.1f}%",
                  delta="Above NAIRU" if u_now > u_star else "Below NAIRU")
        st.info("**Above NAIRU** (u>u*): unemployment gap pushes inflation down.\n\n"
                "**Below NAIRU** (u<u*): tight labour market pushes inflation up.")

    with col_chart:
        u_range = np.linspace(1, 15, 300)
        # Short-run curves for different expected inflation
        fig = go.Figure()
        colors = [TEAL, ORANGE, RED, YELLOW, "#9b59b6"]
        for i, pie_val in enumerate([0, 2, 4, 6, 8]):
            pi_curve = pie_val - beta * (u_range - u_star)
            fig.add_trace(go.Scatter(x=u_range, y=pi_curve, mode="lines",
                                     name=f"πᵉ={pie_val}%",
                                     line=dict(color=colors[i], width=2.5)))

        # Current position
        fig.add_trace(go.Scatter(x=[u_now], y=[pi_now], mode="markers",
                                 marker=dict(size=14, color="#ffffff", symbol="star"),
                                 name=f"Now (u={u_now}%, π={pi_now:.1f}%)"))
        # NAIRU vertical
        fig.add_vline(x=u_star, line_dash="dash", line_color="#ffffff66",
                      annotation_text=f"NAIRU={u_star}%")
        fig.add_hline(y=0, line_color="#ffffff33")

        fig.update_xaxes(title_text="Unemployment Rate (%)")
        fig.update_yaxes(title_text="Inflation Rate (%)")
        fig.update_layout(title="Short-Run Phillips Curves (family, by πᵉ)",
                          legend=dict(orientation="h", y=-0.25, x=0.5, xanchor="center"),
                          height=460, **DARK)
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Each curve = one level of expected inflation. "
                   "In the LONG run, the Phillips Curve is vertical at NAIRU — no trade-off exists.")
