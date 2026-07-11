import streamlit as st
import styles

styles.apply_custom_css()

# Custom page-specific styling for the home page layout
st.markdown("""
<style>
.block-container {
    padding-top: 1rem !important;
    padding-bottom: 0.5rem !important;
}
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 20px;
    margin-top: 30px;
    margin-bottom: 20px;
}
@media (max-width: 768px) {
    .hero-desc {
        width: 100% !important;
    }
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h4>Welcome to</h4>
    <div class="hero-title">Car Analytics</div>
    <div class="hero-subtitle">&amp; MPG Prediction</div>
    <div class="hero-desc">
        Explore the performance, efficiency and specifications of cars through insightful visualizations and machine learning.
    </div>
</div>
""", unsafe_allow_html=True)

cards = st.columns(3)
with cards[0]:
    st.markdown("""
    <div class="glass-card blue-glow">
        <div class="card-header">
            <span class="card-icon">📊</span>
            <span class="card-title">Analytics Dashboard</span>
        </div>
        <div class="card-subtitle">Explore KPIs and interactive visualizations.</div>
    </div>
    """, unsafe_allow_html=True)

with cards[1]:
    st.markdown("""
    <div class="glass-card green-glow">
        <div class="card-header">
            <span class="card-icon">📁</span>
            <span class="card-title">Explore Dataset</span>
        </div>
        <div class="card-subtitle">View and search through the cleaned dataset.</div>
    </div>
    """, unsafe_allow_html=True)

with cards[2]:
    st.markdown("""
    <div class="glass-card purple-glow">
        <div class="card-header">
            <span class="card-icon">🤖</span>
            <span class="card-title">Predict MPG</span>
        </div>
        <div class="card-subtitle">Use machine learning to predict MPG.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="hero-quote">
    &quot;Data drives performance. We drive insights.&quot;
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📊 Open Dashboard", use_container_width=True):
        st.switch_page("Dashboard.py")

with col2:
    if st.button("📁 Open Dataset", use_container_width=True):
        st.switch_page("Dataset.py")

with col3:
    if st.button("🤖 Open Prediction", use_container_width=True):
        st.switch_page("Prediction.py")