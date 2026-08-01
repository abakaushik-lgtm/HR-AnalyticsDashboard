import streamlit as st

def render_glassmorphic_kpi_card(title, value, delta_text="", delta_type="positive"):
    """
    Renders a glassmorphic styled KPI card in Streamlit.
    """
    delta_class = "delta-positive" if delta_type == "positive" else "delta-negative"
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">{title}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-delta {delta_class}">{delta_text}</div>
    </div>
    """, unsafe_allow_html=True)
