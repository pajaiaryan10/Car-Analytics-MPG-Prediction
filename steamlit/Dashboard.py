import streamlit as st
import pandas as pd
import plotly.express as px
import styles

st.set_page_config(layout="wide")

# Back to Home Button in custom styled container
st.markdown('<div class="back-btn-container">', unsafe_allow_html=True)
if st.button("🏠 Back to Home"):
    st.switch_page("Home.py")
st.markdown('</div>', unsafe_allow_html=True)

# Apply global custom styles
styles.apply_custom_css()

# Load Data
df = pd.read_csv("Cars_Cleaned.csv")

# Title
st.title("Car Analytics Dashboard")
st.caption("Interactive Vehicle Analytics & Key Performance Indicators")
st.write("")

# Sidebar Filters
st.sidebar.header("Filters")

origin = st.sidebar.multiselect(
    "Select Origin",
    sorted(df["Origin"].unique()),
    default=sorted(df["Origin"].unique())
)

filtered_df = df[df["Origin"].isin(origin)]

# KPI Cards row
c1, c2, c3, c4 = st.columns(4)

total_cars = len(filtered_df)

avg_mpg_val = filtered_df['MPG'].mean()
avg_mpg = f"{avg_mpg_val:.1f}" if pd.notnull(avg_mpg_val) else "N/A"

avg_hp_val = filtered_df['Horsepower'].mean()
avg_hp = f"{avg_hp_val:.0f}" if pd.notnull(avg_hp_val) else "N/A"

avg_weight_val = filtered_df['Weight'].mean()
avg_weight = f"{avg_weight_val:.0f}" if pd.notnull(avg_weight_val) else "N/A"

with c1:
    st.markdown(styles.card_template("Total Cars", total_cars, None, "🚗", "blue"), unsafe_allow_html=True)

with c2:
    st.markdown(styles.card_template("Avg MPG", avg_mpg, None, "⛽", "purple"), unsafe_allow_html=True)

with c3:
    st.markdown(styles.card_template("Avg Horsepower", avg_hp, None, "⚡", "pink"), unsafe_allow_html=True)

with c4:
    st.markdown(styles.card_template("Avg Weight", f"{avg_weight} lbs", None, "🏋", "green"), unsafe_allow_html=True)

st.write("")

# Charts row
left, right = st.columns(2)

with left:
    # If filtered_df is empty, handle groupby gracefully
    if not filtered_df.empty:
        groupby_df = filtered_df.groupby("Origin", as_index=False)["MPG"].mean()
    else:
        groupby_df = pd.DataFrame(columns=["Origin", "MPG"])
        
    fig1 = px.bar(
        groupby_df,
        x="Origin",
        y="MPG",
        color="Origin",
        color_discrete_map=styles.ORIGIN_COLORS,
        title="Average MPG by Origin",
        text_auto=".1f"
    )
    styles.apply_plotly_theme(fig1)
    fig1.update_layout(height=420)
    st.plotly_chart(fig1, use_container_width=True)

with right:
    fig2 = px.pie(
        filtered_df,
        names="Origin",
        hole=.6,
        color="Origin",
        color_discrete_map=styles.ORIGIN_COLORS,
        title="Cars by Origin"
    )
    styles.apply_plotly_theme(fig2)
    fig2.update_layout(height=420)
    st.plotly_chart(fig2, use_container_width=True)

# Bottom Cylinder Chart
fig3 = px.histogram(
    filtered_df,
    x="Cylinders",
    color="Cylinders",
    title="Cars by Cylinders",
    text_auto=True,
    color_discrete_sequence=px.colors.sequential.Agsunset
)
styles.apply_plotly_theme(fig3)
fig3.update_layout(
    height=450,
    showlegend=False
)
st.plotly_chart(fig3, use_container_width=True)

st.write("")
st.caption("🚗 Car Analytics Dashboard | Built with Streamlit & Plotly")