"""Lorenz Curve & Gini Coefficient — income inequality visualiser."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, TEAL, ORANGE, RED, YELLOW


def _gini(incomes):
    n   = len(incomes)
    inc = np.sort(incomes)
    idx = np.arange(1, n + 1)
    return (2 * np.sum(idx * inc) / (n * np.sum(inc))) - (n + 1) / n


def _lorenz(incomes):
    inc = np.sort(incomes)
    cum = np.cumsum(inc) / np.sum(inc)
    pop = np.linspace(0, 1, len(inc) + 1)
    return pop, np.concatenate([[0], cum])


def render():
    st.markdown("""<div class="hero">
        <h1>📊 Lorenz Curve & Gini Coefficient</h1>
        <p>Measure and visualise income inequality in a population.</p>
    </div>""", unsafe_allow_html=True)

    st.markdown("""
    The **Lorenz Curve** plots the cumulative share of income earned by the
    cumulative share of the population. The **Gini coefficient** measures the
    area between the curve and perfect equality line.
    """)
    st.latex(r"G = \frac{\text{Area between curve and equality line}}{\text{Total area under equality line}}")

    col_ctrl, col_chart = st.columns([1, 1.6], gap="large")
    with col_ctrl:
        st.subheader("🎚️ Distribution Settings")
        dist_type = st.selectbox("Income distribution", ["Lognormal", "Uniform", "Pareto", "Custom"])
        n = 1000

        if dist_type == "Lognormal":
            sigma = st.slider("Inequality σ (higher = more unequal)", 0.1, 2.0, 0.8, 0.05)
            incomes = np.random.lognormal(mean=3, sigma=sigma, size=n)
        elif dist_type == "Uniform":
            incomes = np.random.uniform(1, 100, n)
        elif dist_type == "Pareto":
            alpha_p = st.slider("Pareto α (lower = more unequal)", 0.5, 5.0, 1.5, 0.1)
            incomes = np.random.pareto(alpha_p, n) * 10 + 1
        else:
            top_pct = st.slider("Income share of top 10%", 10, 90, 50)
            low = np.random.exponential(1, int(n * 0.9))
            high = low.mean() * top_pct / 10 * np.random.exponential(1, int(n * 0.1))
            incomes = np.concatenate([low, high])

        gini = _gini(incomes)
        pop, lorenz_y = _lorenz(incomes)

        st.markdown("---")
        st.metric("Gini Coefficient", f"{gini:.4f}")
        gini_pct = gini * 100
        if gini_pct < 25:    interp = "🟢 Very equal (Nordic countries ~25-30)"
        elif gini_pct < 40:  interp = "🟡 Moderate inequality (Canada ~33, France ~32)"
        elif gini_pct < 55:  interp = "🟠 High inequality (USA ~41, China ~38)"
        else:                interp = "🔴 Very high inequality (South Africa ~63)"
        st.info(interp)

        # Quintile shares
        quintiles = np.array_split(np.sort(incomes), 5)
        total = np.sum(incomes)
        st.markdown("**Income by quintile:**")
        for i, q in enumerate(quintiles):
            share = np.sum(q) / total * 100
            st.progress(int(share), text=f"Q{i+1} (bottom→top): {share:.1f}%")

    with col_chart:
        fig = go.Figure()
        # Perfect equality line
        fig.add_trace(go.Scatter(x=[0,1], y=[0,1], mode="lines",
                                 name="Perfect Equality",
                                 line=dict(color="#ffffff44", width=2, dash="dash")))
        # Lorenz curve
        fig.add_trace(go.Scatter(x=pop, y=lorenz_y, mode="lines",
                                 name=f"Lorenz Curve (G={gini:.3f})",
                                 line=dict(color=TEAL, width=3),
                                 fill="tonexty", fillcolor="rgba(231,76,60,0.15)"))
        # Gini annotation
        fig.add_annotation(x=0.5, y=0.25,
                           text=f"Gini = {gini:.3f}<br>({gini*100:.1f}% inequality)",
                           showarrow=False, font=dict(color=YELLOW, size=14),
                           bgcolor="#0d1117aa")
        fig.update_xaxes(title_text="Cumulative Population Share", range=[0,1])
        fig.update_yaxes(title_text="Cumulative Income Share",    range=[0,1])
        fig.update_layout(title="Lorenz Curve — Income Inequality",
                          legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
                          height=480, **DARK)
        st.plotly_chart(fig, use_container_width=True)

        # Real-world comparison
        st.subheader("🌍 Real-World Gini Comparisons")
        countries = ["Denmark","Canada","France","Germany","USA","China","Brazil","S. Africa"]
        ginis_rw  = [0.28, 0.33, 0.32, 0.31, 0.41, 0.38, 0.53, 0.63]
        colors_rw = [TEAL if g < 0.35 else ORANGE if g < 0.50 else RED for g in ginis_rw]
        fig2 = go.Figure(go.Bar(x=countries, y=ginis_rw, marker_color=colors_rw,
                                text=[f"{g:.2f}" for g in ginis_rw], textposition="outside"))
        fig2.add_hline(y=gini, line_dash="dash", line_color=YELLOW,
                       annotation_text=f"Your simulation: {gini:.2f}")
        fig2.update_layout(title="Gini Coefficient — Country Comparison",
                           xaxis_title="Country", yaxis_title="Gini Coefficient",
                           height=320, **DARK, margin=dict(l=20,r=20,t=50,b=40))
        st.plotly_chart(fig2, use_container_width=True)
