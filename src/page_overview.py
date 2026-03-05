"""Landing page — concept map and quick-reference formulas."""
import streamlit as st

CONCEPTS = [
    ("⚖️ Supply & Demand",       "Core market mechanism. Price adjusts until Qd = Qs (equilibrium)."),
    ("📐 Price Elasticity",       "How sensitive quantity is to price. |PED| > 1 elastic, < 1 inelastic."),
    ("🟩 Consumer/Producer Surplus","Area of welfare gain. CS = area under demand above price."),
    ("🏛️ Market Interventions",   "Taxes, subsidies, price floors/ceilings distort equilibrium."),
    ("🌱 Solow Growth Model",     "Long-run growth via capital accumulation, depreciation, savings rate."),
    ("🔄 PPF",                    "Trade-offs between two goods under scarce resources."),
    ("📉 Phillips Curve",         "Short-run inverse relationship: inflation ↑ ↔ unemployment ↓."),
    ("📊 Lorenz & Gini",          "Measures income inequality. Gini = 0 (perfect equality) → 1."),
]

def render():
    st.markdown("""
    <div class="hero">
        <h1>📊 Economics Explorer</h1>
        <p>Interactive micro & macro economics — sliders, live charts, instant intuition.</p>
    </div>""", unsafe_allow_html=True)

    st.subheader("🗺️ Concept Map")
    cols = st.columns(2)
    for i, (title, desc) in enumerate(CONCEPTS):
        cols[i % 2].markdown(
            f'<div class="concept-card"><b>{title}</b><br><span style="color:#a0ffe8;font-size:.9rem">{desc}</span></div>',
            unsafe_allow_html=True
        )

    st.markdown("---")
    st.subheader("📐 Key Formulas at a Glance")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**Price Elasticity of Demand**")
        st.latex(r"PED = \frac{\%\Delta Q_d}{\%\Delta P}")
        st.markdown("**Consumer Surplus**")
        st.latex(r"CS = \frac{1}{2}(P_{max} - P^*) \cdot Q^*")
    with col2:
        st.markdown("**Solow Steady State**")
        st.latex(r"s \cdot f(k^*) = (\delta + n + g)k^*")
        st.markdown("**Gini Coefficient**")
        st.latex(r"G = 1 - 2\int_0^1 L(x)\,dx")
    with col3:
        st.markdown("**Phillips Curve**")
        st.latex(r"\pi = \pi^e - \beta(u - u^*)")
        st.markdown("**PPF Opportunity Cost**")
        st.latex(r"OC = \left|\frac{\Delta Y}{\Delta X}\right|")
