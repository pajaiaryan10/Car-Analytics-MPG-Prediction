import streamlit as st
import plotly.express as px

# -----------------------------
# Color Palette Variables
# -----------------------------
ORIGIN_COLORS = {
    "USA": "#3b82f6",      # Cyber Blue
    "Europe": "#a855f7",   # Neon Purple
    "Japan": "#10b981"     # Emerald Green
}

# -----------------------------
# Custom CSS Definition
# -----------------------------
CSS_STYLE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

/* Main Background and App Style */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #070913 !important;
    background-image: 
        radial-gradient(at 0% 0%, rgba(59, 130, 246, 0.08) 0, transparent 45%),
        radial-gradient(at 50% 0%, rgba(139, 92, 246, 0.06) 0, transparent 40%),
        radial-gradient(at 100% 0%, rgba(6, 182, 212, 0.08) 0, transparent 45%),
        radial-gradient(at 50% 100%, rgba(59, 130, 246, 0.03) 0, transparent 50%) !important;
    background-attachment: fixed !important;
    font-family: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif !important;
    color: #f1f5f9 !important;
}

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background-color: rgba(9, 11, 22, 0.85) !important;
    backdrop-filter: blur(16px) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.06) !important;
}

[data-testid="stSidebar"] .stMarkdown h2, 
[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h3 {
    font-family: 'Outfit', sans-serif !important;
    font-weight: 700 !important;
    color: #ffffff !important;
    letter-spacing: -0.02em;
}

[data-testid="stSidebarNav"] [data-testid="stSidebarNavLink"] [data-testid="stIconEmoji"] {
    color: #38bdf8 !important;
    fill: #38bdf8 !important;
    opacity: 1 !important;
    text-shadow: 0 0 8px rgba(56, 189, 248, 0.25) !important;
}

[data-testid="stSidebarNav"] [data-testid="stSidebarNavLink"] p,
[data-testid="stSidebarNav"] [data-testid="stSidebarNavLink"] div {
    color: #f8fafc !important;
}

[data-testid="stSidebarNav"] [data-testid="stSidebarNavLink"]:hover [data-testid="stIconEmoji"] {
    color: #fbbf24 !important;
    fill: #fbbf24 !important;
}

[data-testid="stSidebarNav"] a[aria-current="page"] [data-testid="stIconEmoji"],
[data-testid="stSidebarNav"] a[aria-current="page"] p,
[data-testid="stSidebarNav"] a[aria-current="page"] div {
    color: #fbbf24 !important;
    fill: #fbbf24 !important;
    font-weight: 700 !important;
}

/* Override Headers styling */
h1, h2, h3, h4, h5, h6 {
    font-family: 'Outfit', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em !important;
    color: #ffffff !important;
}

/* Custom Text Gradient for Main Title */
.main-title {
    background: linear-gradient(135deg, #ffffff 40%, #a5b4fc 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800 !important;
    margin-bottom: 5px !important;
}

/* Glassmorphic Cards Styling */
.glass-card {
    background: rgba(15, 23, 42, 0.45) !important;
    backdrop-filter: blur(12px) !important;
    border: 1px solid rgba(255, 255, 255, 0.07) !important;
    border-radius: 16px !important;
    padding: 24px !important;
    color: #e2e8f0 !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3) !important;
    height: 100%;
    margin-bottom: 16px;
}

.glass-card:hover {
    transform: translateY(-4px) !important;
    box-shadow: 0 16px 40px 0 rgba(0, 0, 0, 0.4) !important;
}

.glass-card.blue-glow {
    border-left: 4px solid #3b82f6 !important;
}
.glass-card.blue-glow:hover {
    border-color: rgba(59, 130, 246, 0.4) !important;
    box-shadow: 0 12px 35px 0 rgba(59, 130, 246, 0.15) !important;
}

.glass-card.purple-glow {
    border-left: 4px solid #a855f7 !important;
}
.glass-card.purple-glow:hover {
    border-color: rgba(168, 85, 247, 0.4) !important;
    box-shadow: 0 12px 35px 0 rgba(168, 85, 247, 0.15) !important;
}

.glass-card.green-glow {
    border-left: 4px solid #10b981 !important;
}
.glass-card.green-glow:hover {
    border-color: rgba(16, 185, 129, 0.4) !important;
    box-shadow: 0 12px 35px 0 rgba(16, 185, 129, 0.15) !important;
}

.glass-card.pink-glow {
    border-left: 4px solid #ec4899 !important;
}
.glass-card.pink-glow:hover {
    border-color: rgba(236, 72, 153, 0.4) !important;
    box-shadow: 0 12px 35px 0 rgba(236, 72, 153, 0.15) !important;
}

.card-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 8px;
}
.card-icon {
    font-size: 24px;
}
.card-title {
    font-size: 13px;
    color: #94a3b8;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
.card-value {
    font-size: 32px;
    font-weight: 800;
    color: #ffffff;
    margin-top: 4px;
    letter-spacing: -0.02em;
    background: linear-gradient(135deg, #ffffff 70%, #94a3b8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.card-subtitle {
    font-size: 14px;
    color: #cbd5e1;
    margin-top: 10px;
    line-height: 1.5;
}

/* Hero Section Styles */
.hero {
    background-image: linear-gradient(rgba(11, 15, 30, 0.8), rgba(7, 9, 19, 0.95)), 
                      url("https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=1600");
    background-size: cover;
    background-position: center;
    border-radius: 20px;
    padding: 60px 45px;
    color: white;
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 10px 40px rgba(0,0,0,0.5);
    margin-bottom: 30px;
}

.hero h4 {
    color: #3b82f6 !important;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    font-weight: 700 !important;
    margin-bottom: 10px !important;
}

.hero-title {
    font-size: 64px;
    font-weight: 800;
    margin-bottom: 5px;
    line-height: 1.1;
    background: linear-gradient(135deg, #ffffff 40%, #93c5fd 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    font-size: 28px;
    font-weight: 600;
    color: #a855f7;
    margin-bottom: 20px;
}

.hero-desc {
    width: 55%;
    font-size: 18px;
    color: #cbd5e1;
    line-height: 1.6;
    margin-bottom: 30px;
}

.hero-quote {
    margin-top: 35px;
    font-style: italic;
    color: #64748b;
    border-left: 3px solid #3b82f6;
    padding-left: 15px;
}

/* Beautiful Interactive Buttons styling */
div.stButton > button {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.15) 0%, rgba(139, 92, 246, 0.15) 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 12px !important;
    color: #ffffff !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 600 !important;
    font-size: 16px !important;
    height: 54px !important;
    width: 100% !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
}

div.stButton > button:hover {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.35) 0%, rgba(139, 92, 246, 0.35) 100%) !important;
    border-color: rgba(59, 130, 246, 0.5) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(59, 130, 246, 0.2) !important;
    color: #ffffff !important;
}

div.stButton > button:active {
    transform: translateY(0px) !important;
}

/* Specialized Prediction / Success Gradient Button */
.predict-btn div.stButton > button {
    background: linear-gradient(135deg, #2563eb 0%, #7c3aed 100%) !important;
    border: none !important;
    font-size: 18px !important;
    height: 58px !important;
    font-weight: 700 !important;
    box-shadow: 0 8px 25px rgba(124, 58, 237, 0.3) !important;
}

.predict-btn div.stButton > button:hover {
    background: linear-gradient(135deg, #1d4ed8 0%, #6d28d9 100%) !important;
    box-shadow: 0 10px 30px rgba(124, 58, 237, 0.4) !important;
    transform: translateY(-3px) !important;
}

/* Download Button Styling */
.download-btn div.stDownloadButton > button {
    background: linear-gradient(135deg, #059669 0%, #0d9488 100%) !important;
    border: none !important;
    border-radius: 12px !important;
    color: white !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 600 !important;
    font-size: 15px !important;
    height: 48px !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(13, 148, 136, 0.2) !important;
    width: 100%;
}

.download-btn div.stDownloadButton > button:hover {
    background: linear-gradient(135deg, #047857 0%, #0f766e 100%) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(13, 148, 136, 0.3) !important;
}

/* Form Input Styling overrides */
div[data-testid="stSlider"] > div {
    color: #3b82f6 !important;
}
div[data-testid="stSlider"] [data-testid="stThumb"] {
    border: 2px solid #3b82f6 !important;
    background-color: #0f172a !important;
}

div[data-testid="stNumberInput"] input, 
div[data-testid="stTextInput"] input {
    background-color: rgba(15, 23, 42, 0.5) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    font-family: 'Outfit', sans-serif !important;
    height: 45px !important;
    padding: 10px 14px !important;
    transition: all 0.2s ease !important;
}

div[data-testid="stNumberInput"] input:focus, 
div[data-testid="stTextInput"] input:focus {
    border-color: #3b82f6 !important;
    box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.25) !important;
}

/* Multiselect styling overrides */
div[data-testid="stMultiSelect"] > div {
    background-color: rgba(15, 23, 42, 0.5) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 10px !important;
}

/* Custom indicator / prediction output card */
.prediction-output-card {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.15) 0%, rgba(5, 150, 105, 0.15) 100%) !important;
    border: 1px solid rgba(16, 185, 129, 0.3) !important;
    box-shadow: 0 8px 30px rgba(16, 185, 129, 0.15) !important;
    border-radius: 16px;
    padding: 24px;
    text-align: center;
    color: white;
    transition: all 0.3s ease;
}
.prediction-output-card:hover {
    box-shadow: 0 12px 35px rgba(16, 185, 129, 0.25) !important;
    transform: translateY(-2px);
}
.prediction-val {
    font-size: 42px;
    font-weight: 800;
    color: #10b981;
    margin-top: 5px;
    text-shadow: 0 0 15px rgba(16, 185, 129, 0.4);
}

/* Back Button floating style container */
.back-btn-container {
    margin-bottom: 25px;
}
.back-btn-container div.stButton > button {
    width: auto !important;
    padding: 0 20px !important;
    height: 40px !important;
    font-size: 14px !important;
    background: rgba(15, 23, 42, 0.3) !important;
    border-color: rgba(255,255,255,0.05) !important;
}
.back-btn-container div.stButton > button:hover {
    background: rgba(15, 23, 42, 0.6) !important;
    border-color: rgba(255,255,255,0.15) !important;
}

</style>
"""

def apply_custom_css():
    st.markdown(CSS_STYLE, unsafe_allow_html=True)

# -----------------------------
# Plotly Figures Theme Customizer
# -----------------------------
def apply_plotly_theme(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "Outfit, sans-serif", "color": "#cbd5e1"},
        xaxis={
            "gridcolor": "rgba(255, 255, 255, 0.05)",
            "linecolor": "rgba(255, 255, 255, 0.08)",
            "zerolinecolor": "rgba(255, 255, 255, 0.05)",
            "tickfont": {"size": 11, "color": "#94a3b8"}
        },
        yaxis={
            "gridcolor": "rgba(255, 255, 255, 0.05)",
            "linecolor": "rgba(255, 255, 255, 0.08)",
            "zerolinecolor": "rgba(255, 255, 255, 0.05)",
            "tickfont": {"size": 11, "color": "#94a3b8"}
        },
        legend={
            "bgcolor": "rgba(9, 11, 22, 0.7)",
            "bordercolor": "rgba(255, 255, 255, 0.06)",
            "borderwidth": 1,
            "font": {"size": 11}
        },
        margin=dict(l=40, r=40, t=60, b=40),
        title={
            "font": {"family": "Outfit, sans-serif", "size": 18, "weight": "bold", "color": "#ffffff"},
            "x": 0.5,
            "xanchor": "center"
        }
    )
    # If the chart is a bar chart or pie chart, use consistent colors if possible
    return fig

# -----------------------------
# Glassmorphic Card HTML Template
# -----------------------------
def card_template(title, value=None, subtitle=None, icon="", glow_color="blue"):
    val_html = f'<div class="card-value">{value}</div>' if value is not None else ""
    sub_html = f'<div class="card-subtitle">{subtitle}</div>' if subtitle is not None else ""
    return f"""<div class="glass-card {glow_color}-glow">
        <div class="card-header">
            <span class="card-icon">{icon}</span>
            <span class="card-title">{title}</span>
        </div>
        {val_html}
        {sub_html}
    </div>""".strip()
