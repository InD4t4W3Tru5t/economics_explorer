"""Market interventions: tax, subsidy, price floor, price ceiling."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, TEAL, ORANGE, RED, YELLOW, GREEN


def render():
    st.markdown("""<div class="hero">
        <h1>🏛️ Market Interventions</h1>
        <p>See how taxes, subsidies, and price controls create deadweight loss.</p>
    </div>""", unsafe_allow_html=True)

    # Base parameters
    a, b, c, d = 120, 5, 20, 4
    Q_eq = (a - c) / (b + d)
    P_eq = a - b * Q_eq

    tab1, tab2, tab3 = st.tabs(["💸 Tax & Deadweight Loss", "💰 Subsidy", "🚧 Price Controls"])

    with tab1:
        tax = st.slider("Per-unit tax ($)", 0, 40, 10)
        # Tax shifts supply up by tax amount: new supply P = (c+tax) + d*Q
        Q_tax = (a - (c + tax)) / (b + d)
        P_buyer  = a - b * Q_tax
        P_seller = P_buyer - tax
        DWL = 0.5 * tax * (Q_eq - Q_tax)

        Q = np.linspace(0, a/b * 1.05, 400)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=Q, y=a - b*Q, name="Demand", line=dict(color=TEAL, width=3)))
        fig.add_trace(go.Scatter(x=Q, y=c + d*Q, name="Supply (pre-tax)", line=dict(color=ORANGE, width=2, dash="dash")))
        fig.add_trace(go.Scatter(x=Q, y=(c+tax) + d*Q, name="Supply (post-tax)", line=dict(color=RED, width=3)))
        # DWL triangle
        fig.add_trace(go.Scatter(
            x=[Q_tax, Q_eq, Q_tax], y=[P_buyer, P_eq, P_seller],
            fill="toself", fillcolor="rgba(231,76,60,0.3)",
            line=dict(width=0), name=f"DWL = ${DWL:.1f}",
        ))
        fig.add_hline(y=P_buyer,  line_dash="dot", line_color="#fff",
                      annotation_text=f"P buyer=${P_buyer:.1f}")
        fig.add_hline(y=P_seller, line_dash="dot", line_color="#aaa",
                      annotation_text=f"P seller=${P_seller:.1f}")
        fig.update_xaxes(title_text="Quantity"); fig.update_yaxes(title_text="Price")
        fig.update_layout(title=f"Tax = ${tax} | DWL = ${DWL:.1f} | Q drops {Q_eq:.1f}→{Q_tax:.1f}",
                          legend=dict(orientation="h", y=-0.25, x=0.5, xanchor="center"),
                          height=420, **DARK)
        st.plotly_chart(fig, use_container_width=True)
        m1,m2,m3 = st.columns(3)
        m1.metric("Qty Before Tax", f"{Q_eq:.2f}")
        m2.metric("Qty After Tax",  f"{Q_tax:.2f}", delta=f"{Q_tax-Q_eq:.2f}")
        m3.metric("Deadweight Loss", f"${DWL:.2f}")

    with tab2:
        sub = st.slider("Per-unit subsidy ($)", 0, 40, 10)
        Q_sub   = (a - (c - sub)) / (b + d)
        P_buyer_s = a - b * Q_sub
        P_seller_s = P_buyer_s + sub
        gov_cost = sub * Q_sub
        Q2 = np.linspace(0, a/b*1.1, 400)
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=Q2, y=a - b*Q2, name="Demand", line=dict(color=TEAL, width=3)))
        fig2.add_trace(go.Scatter(x=Q2, y=c + d*Q2, name="Supply (no subsidy)", line=dict(color=ORANGE, width=2, dash="dash")))
        fig2.add_trace(go.Scatter(x=Q2, y=(c-sub) + d*Q2, name="Supply (with subsidy)", line=dict(color=GREEN, width=3)))
        fig2.add_trace(go.Scatter(x=[Q_sub], y=[P_buyer_s], mode="markers",
                                  marker=dict(size=12, color=GREEN, symbol="star"), name="New Eq."))
        fig2.update_xaxes(title_text="Quantity"); fig2.update_yaxes(title_text="Price")
        fig2.update_layout(title=f"Subsidy=${sub} | Govt Cost=${gov_cost:.1f} | Q rises {Q_eq:.1f}→{Q_sub:.1f}",
                           height=400, **DARK)
        st.plotly_chart(fig2, use_container_width=True)
        st.info(f"Subsidy lowers buyer price to ${P_buyer_s:.1f} and raises seller price to ${P_seller_s:.1f}. "
                f"Government spends ${gov_cost:.1f} total.")

    with tab3:
        ctrl_type = st.radio("Control type", ["Price Floor (min price)", "Price Ceiling (max price)"], horizontal=True)
        if ctrl_type == "Price Floor (min price)":
            price_ctrl = st.slider("Floor Price", float(c), float(a), float(P_eq * 1.2))
            Qd_ctrl = max(0, (a - price_ctrl) / b)
            Qs_ctrl = max(0, (price_ctrl - c) / d)
            surplus_shortage = Qs_ctrl - Qd_ctrl
            effect = f"**Surplus** of {surplus_shortage:.1f} units (Qs > Qd)" if surplus_shortage > 0 else "Below equilibrium — no effect."
            color_ctrl = YELLOW
        else:
            price_ctrl = st.slider("Ceiling Price", float(c), float(a), float(P_eq * 0.8))
            Qd_ctrl = max(0, (a - price_ctrl) / b)
            Qs_ctrl = max(0, (price_ctrl - c) / d)
            surplus_shortage = Qd_ctrl - Qs_ctrl
            effect = f"**Shortage** of {surplus_shortage:.1f} units (Qd > Qs)" if surplus_shortage > 0 else "Above equilibrium — no effect."
            color_ctrl = RED
        Q3 = np.linspace(0, a/b*1.1, 400)
        fig3 = go.Figure()
        fig3.add_trace(go.Scatter(x=Q3, y=a - b*Q3, name="Demand", line=dict(color=TEAL, width=3)))
        fig3.add_trace(go.Scatter(x=Q3, y=c + d*Q3, name="Supply", line=dict(color=ORANGE, width=3)))
        fig3.add_hline(y=price_ctrl, line_color=color_ctrl, line_width=2.5,
                       annotation_text=f"Control = ${price_ctrl:.1f}")
        fig3.update_xaxes(title_text="Quantity"); fig3.update_yaxes(title_text="Price")
        fig3.update_layout(title=ctrl_type, height=400, **DARK)
        st.plotly_chart(fig3, use_container_width=True)
        st.warning(effect)
