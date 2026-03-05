"""Solow Growth Model — steady-state and convergence dynamics."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, TEAL, ORANGE, RED, YELLOW, GREEN


def render():
    st.markdown("""<div class="hero">
        <h1>🌱 Solow Growth Model</h1>
        <p>Long-run capital accumulation, steady state, and convergence.</p>
    </div>""", unsafe_allow_html=True)

    st.markdown("""
    The **Solow model** describes how an economy's capital-per-worker (k) evolves:
    """)
    st.latex(r"\dot{k} = s \cdot f(k) - (\delta + n + g) \cdot k")
    st.markdown("At **steady state** k*, investment = depreciation + dilution: "
                "s·f(k*) = (δ+n+g)·k*")

    col_ctrl, col_chart = st.columns([1, 1.6], gap="large")

    with col_ctrl:
        st.subheader("🎚️ Parameters")
        s     = st.slider("Savings rate (s)",          0.05, 0.60, 0.30, 0.01)
        delta = st.slider("Depreciation rate (δ)",    0.01, 0.20, 0.10, 0.01)
        n     = st.slider("Population growth (n)",    0.00, 0.05, 0.01, 0.005)
        g     = st.slider("Tech. progress (g)",       0.00, 0.05, 0.02, 0.005)
        alpha = st.slider("Capital share (α, Cobb-Douglas)", 0.1, 0.9, 0.33, 0.01)

        # Steady state: s * k^alpha = (delta+n+g)*k  =>  k* = (s/(delta+n+g))^(1/(1-alpha))
        total_dep = delta + n + g
        k_star = (s / total_dep) ** (1 / (1 - alpha))
        y_star = k_star ** alpha
        c_star = (1 - s) * y_star

        st.markdown("---")
        st.subheader("🏁 Steady State")
        st.metric("k* (capital/worker)",  f"{k_star:.3f}")
        st.metric("y* (output/worker)",   f"{y_star:.3f}")
        st.metric("c* (consumption/wkr)", f"{c_star:.3f}")

        # Golden rule
        k_gold = (alpha / total_dep) ** (1 / (1 - alpha))
        st.markdown("---")
        st.metric("Golden Rule k**", f"{k_gold:.3f}",
                  delta=f"{'Save more' if k_star < k_gold else 'Save less'} to maximise c*")

    with col_chart:
        k_range = np.linspace(0.01, k_star * 2.5, 400)
        f_k  = k_range ** alpha
        s_fk = s * f_k
        dep  = total_dep * k_range

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=k_range, y=f_k, name="f(k) = k^α (Production)",
                                 line=dict(color=GREEN, width=2.5)))
        fig.add_trace(go.Scatter(x=k_range, y=s_fk, name="s·f(k) (Investment)",
                                 line=dict(color=TEAL, width=3)))
        fig.add_trace(go.Scatter(x=k_range, y=dep, name="(δ+n+g)·k (Depreciation)",
                                 line=dict(color=RED, width=3)))
        # Steady-state vertical
        fig.add_vline(x=k_star, line_dash="dash", line_color=YELLOW,
                      annotation_text=f"k*={k_star:.2f}")
        fig.add_trace(go.Scatter(x=[k_star], y=[s * k_star**alpha],
                                 mode="markers", marker=dict(size=14, color=YELLOW, symbol="star"),
                                 name="Steady State"))
        fig.update_xaxes(title_text="Capital per Worker (k)")
        fig.update_yaxes(title_text="Output / Investment / Depreciation")
        fig.update_layout(title="Solow Diagram — Steady State",
                          legend=dict(orientation="h", y=-0.25, x=0.5, xanchor="center"),
                          height=420, **DARK)
        st.plotly_chart(fig, use_container_width=True)

        # ── Convergence dynamics ──────────────────────────────────────────────
        st.subheader("📈 Convergence Path (starting from k₀)")
        k0 = st.slider("Initial capital k₀", 0.05, k_star * 2, k_star * 0.2, 0.05)
        T  = 80
        k_path = [k0]
        for _ in range(T):
            k_t = k_path[-1]
            dk  = s * k_t**alpha - total_dep * k_t
            k_path.append(k_t + dk * 0.5)   # Euler step

        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=list(range(T+1)), y=k_path,
                                  line=dict(color=TEAL, width=3), name="k(t)"))
        fig2.add_hline(y=k_star, line_dash="dash", line_color=YELLOW,
                       annotation_text=f"k*={k_star:.2f}")
        fig2.update_xaxes(title_text="Time Period")
        fig2.update_yaxes(title_text="Capital per Worker")
        fig2.update_layout(title="Capital Convergence to Steady State",
                           height=320, **DARK)
        st.plotly_chart(fig2, use_container_width=True)
