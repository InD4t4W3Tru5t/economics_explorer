"""Supply & Demand — interactive equilibrium with shift controls."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, TEAL, ORANGE, RED, GREEN, fig_base


def render():
    st.markdown("""<div class="hero">
        <h1>⚖️ Supply & Demand</h1>
        <p>Shift curves and watch equilibrium price & quantity adjust in real time.</p>
    </div>""", unsafe_allow_html=True)

    col_ctrl, col_chart = st.columns([1, 1.6], gap="large")

    with col_ctrl:
        st.subheader("📐 Demand Curve  (P = a − b·Q)")
        d_intercept = st.slider("Demand intercept (a)", 50, 200, 120,
                                help="Max willingness to pay (y-intercept)")
        d_slope     = st.slider("Demand slope (b) — steeper = more inelastic", 1, 20, 5)

        st.subheader("📐 Supply Curve  (P = c + d·Q)")
        s_intercept = st.slider("Supply intercept (c)", 0, 80, 20,
                                help="Min price producers accept")
        s_slope     = st.slider("Supply slope (d)", 1, 20, 4)

        # Equilibrium: a - b*Q = c + d*Q  →  Q* = (a-c)/(b+d)
        Q_eq = (d_intercept - s_intercept) / (d_slope + s_slope)
        P_eq = d_intercept - d_slope * Q_eq

        st.markdown("---")
        st.subheader("🏁 Equilibrium")
        st.metric("Equilibrium Price (P*)",    f"${P_eq:.2f}")
        st.metric("Equilibrium Quantity (Q*)", f"{Q_eq:.2f} units")
        st.metric("Market Clearing", "✅ Yes" if Q_eq > 0 else "❌ No market")

        st.markdown("---")
        st.subheader("📖 Interpretation")
        st.info(
            f"At P*=${P_eq:.1f}, quantity demanded equals quantity supplied "
            f"({Q_eq:.1f} units). The market clears with no surplus or shortage."
        )

    with col_chart:
        Q = np.linspace(0, max(d_intercept / d_slope, 1) * 1.1, 400)
        P_demand = d_intercept - d_slope * Q
        P_supply = s_intercept + s_slope * Q

        fig = fig_base("Supply & Demand — Market Equilibrium", height=480)
        fig.add_trace(go.Scatter(x=Q, y=P_demand, name="Demand (D)",
                                 line=dict(color=TEAL, width=3)))
        fig.add_trace(go.Scatter(x=Q, y=P_supply, name="Supply (S)",
                                 line=dict(color=ORANGE, width=3)))

        if Q_eq > 0:
            # Equilibrium point
            fig.add_trace(go.Scatter(
                x=[Q_eq], y=[P_eq], mode="markers+text",
                marker=dict(size=14, color=RED, symbol="star"),
                text=[f" E(Q={Q_eq:.1f}, P=${P_eq:.1f})"],
                textposition="top right", name="Equilibrium",
            ))
            # Dashed lines to axes
            fig.add_shape(type="line", x0=Q_eq, y0=0, x1=Q_eq, y1=P_eq,
                          line=dict(dash="dot", color="#ffffff44"))
            fig.add_shape(type="line", x0=0, y0=P_eq, x1=Q_eq, y1=P_eq,
                          line=dict(dash="dot", color="#ffffff44"))

        fig.update_xaxes(title_text="Quantity (Q)", range=[0, None])
        fig.update_yaxes(title_text="Price (P)", range=[0, d_intercept * 1.1])
        fig.update_layout(legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"))
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### 🔄 Shift Scenarios")
        tabs = st.tabs(["📈 Demand Shock", "📦 Supply Shock", "📚 Theory"])
        with tabs[0]:
            st.markdown("""
**Rightward demand shift** (↑ income, ↑ preferences, ↓ substitute prices):
- New equilibrium → **higher P*, higher Q***
- Shown as demand curve shifting right (intercept increases)
            """)
        with tabs[1]:
            st.markdown("""
**Rightward supply shift** (↓ input costs, new technology, ↑ producers):
- New equilibrium → **lower P*, higher Q***
- Shown as supply curve shifting right (intercept decreases)
            """)
        with tabs[2]:
            st.markdown("""
**Law of Demand:** As price ↑, quantity demanded ↓ (negative slope).  
**Law of Supply:** As price ↑, quantity supplied ↑ (positive slope).  
**Equilibrium:** The price at which Qd = Qs. Markets self-correct via price signals.
            """)
