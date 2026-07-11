import joblib
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestRegressor
import styles

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Sports Car MPG Predictor",
    page_icon="🏎️",
    layout="wide"
)

# Back to Home Button
st.markdown('<div class="back-btn-container">', unsafe_allow_html=True)
if st.button("🏠 Back to Home"):
    st.switch_page("Home.py")
st.markdown('</div>', unsafe_allow_html=True)

# Apply global styles
styles.apply_custom_css()

# ---------------- DATA ----------------
df = pd.read_csv("Cars_Cleaned.csv")
df["Origin"] = df["Origin"].astype("category").cat.codes

X = df.drop(["Car", "MPG"], axis=1)
y = df["MPG"]

# Retrain model exactly like original code
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
model.fit(X, y)
joblib.dump(model, "model.pkl")

# ---------------- TITLE ----------------
st.markdown('<h1 class="main-title" style="text-align: center;">🏎️ Sports Car MPG Prediction</h1>', unsafe_allow_html=True)
st.markdown('<div style="text-align: center; color: #94a3b8; font-size: 16px; margin-bottom: 25px;">Predict the fuel efficiency of a vehicle using an AI-powered Machine Learning model.</div>', unsafe_allow_html=True)

st.divider()

left, right = st.columns([1, 1])

prediction = 25

# ---------------- INPUTS ----------------
with left:
    st.subheader("🚗 Vehicle Specifications")
    st.write("")

    cylinders = st.slider(
        "Cylinders",
        3,
        12,
        4
    )

    displacement = st.number_input(
        "Displacement (cc)",
        value=120.0
    )

    horsepower = st.number_input(
        "Horsepower",
        value=95.0
    )

    weight = st.number_input(
        "Weight (lbs)",
        value=2500.0
    )

    acceleration = st.number_input(
        "Acceleration",
        value=15.0
    )

    model_year = st.slider(
        "Model Year",
        70,
        82,
        76
    )

    origin_name = st.selectbox(
        "Origin",
        [
            "USA",
            "Europe",
            "Japan"
        ]
    )

    origin_map = {
        "USA": 0,
        "Europe": 1,
        "Japan": 2
    }

    st.write("")
    st.markdown('<div class="predict-btn">', unsafe_allow_html=True)
    predict_clicked = st.button("🚀 Predict MPG")
    st.markdown('</div>', unsafe_allow_html=True)

    if predict_clicked:
        origin = origin_map[origin_name]

        input_data = pd.DataFrame({
            "Cylinders": [cylinders],
            "Displacement": [displacement],
            "Horsepower": [horsepower],
            "Weight": [weight],
            "Acceleration": [acceleration],
            "Model": [model_year],
            "Origin": [origin]
        })

        prediction = model.predict(input_data)[0]
        st.write("")
        st.markdown(f"""
        <div class="prediction-output-card">
            <div style="font-size: 14px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em; color: #a7f3d0;">Predicted Fuel Efficiency</div>
            <div class="prediction-val">{prediction:.2f} MPG</div>
        </div>
        """, unsafe_allow_html=True)

# ---------------- SPEEDOMETER ----------------
with right:
    st.subheader("🏁 Performance Meter")
    st.write("")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=prediction,
        number={
            "suffix": " MPG",
            "font": {"size": 42, "family": "Outfit, sans-serif", "color": "#ffffff"}
        },
        title={
            "text": "Fuel Efficiency",
            "font": {"size": 18, "family": "Outfit, sans-serif", "color": "#94a3b8"}
        },
        gauge={
            "shape": "angular",
            "axis": {
                "range": [0, 50],
                "tickwidth": 1,
                "tickcolor": "rgba(255,255,255,0.2)",
                "tickfont": {"size": 12, "color": "#94a3b8"}
            },
            "bar": {
                "color": "#3b82f6",
                "thickness": 0.25
            },
            "bgcolor": "rgba(15, 23, 42, 0.4)",
            "borderwidth": 1,
            "bordercolor": "rgba(255, 255, 255, 0.1)",
            "steps": [
                {"range": [0, 15], "color": "rgba(239, 68, 68, 0.15)"},
                {"range": [15, 30], "color": "rgba(245, 158, 11, 0.15)"},
                {"range": [30, 50], "color": "rgba(16, 185, 129, 0.15)"}
            ],
            "threshold": {
                "line": {
                    "color": "#10b981",
                    "width": 4
                },
                "thickness": 0.8,
                "value": prediction
            }
        }
    ))

    fig.update_layout(
        height=480,
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "#e2e8f0", "family": "Outfit, sans-serif"}
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(styles.card_template("AI Model", "Random Forest", None, "⚙️", "blue"), unsafe_allow_html=True)

with c2:
    st.markdown(styles.card_template("Features", "7 Inputs", None, "📊", "purple"), unsafe_allow_html=True)

with c3:
    st.markdown(styles.card_template("Dataset", "Auto MPG", None, "🚘", "green"), unsafe_allow_html=True)

st.divider()

st.caption("🏎️ Car Analytics Dashboard | AI MPG Predictor | Built with Streamlit, Plotly & Scikit-Learn")