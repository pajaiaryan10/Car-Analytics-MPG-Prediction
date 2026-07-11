import streamlit as st

st.set_page_config(
    page_title="Car Analytics",
    page_icon="🚗",
    layout="wide"
)

st.markdown(
    """
    <style>
    [data-testid="stSidebar"] [data-testid="stIconEmoji"] {
        color: #fbbf24 !important;
        fill: #fbbf24 !important;
        opacity: 1 !important;
    }
    [data-testid="stSidebar"] a[aria-current="page"] [data-testid="stIconEmoji"],
    [data-testid="stSidebar"] a[aria-current="page"] p {
        color: #fbbf24 !important;
        fill: #fbbf24 !important;
        font-weight: 700 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

home = st.Page(
    "home.py",
    title="Home",
    icon="🏠"
)

dashboard = st.Page(
    "Dashboard.py",
    title="Dashboard",
    icon="📊"
)

dataset = st.Page(
    "Dataset.py",
    title="Dataset",
    icon="📁"
)

prediction = st.Page(
    "Prediction.py",
    title="Prediction",
    icon="🤖"
)

pg = st.navigation(
    {
        "Car Analytics": [
            home,
            dashboard,
            dataset,
            prediction
        ]
    }
)

pg.run()