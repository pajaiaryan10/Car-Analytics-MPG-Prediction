import streamlit as st
import pandas as pd
import styles

st.set_page_config(layout="wide")

# Back to Home Button in custom container
st.markdown('<div class="back-btn-container">', unsafe_allow_html=True)
if st.button("🏠 Back to Home"):
    st.switch_page("Home.py")
st.markdown('</div>', unsafe_allow_html=True)

# Apply global styles
styles.apply_custom_css()

# Load Dataset
df = pd.read_csv("Cars_Cleaned.csv")

# Header Section
left, right = st.columns([8, 2])

with left:
    st.markdown('<h1 class="main-title"><span style="color:#fbbf24; font-weight:700;">📁</span> Car Dataset</h1>', unsafe_allow_html=True)  
    st.caption("Browse, search, and export the cleaned automobile database")

with right:
    st.write("")
    st.write("")
    st.markdown('<div class="download-btn">', unsafe_allow_html=True)
    st.download_button(
        "⬇ Download CSV",
        df.to_csv(index=False),
        file_name="Cars_Cleaned.csv",
        mime="text/csv",
        use_container_width=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

st.write("")

# KPI Cards
c1, c2, c3, c4 = st.columns(4)

total_records = len(df)
total_cols = len(df.columns)
missing_vals = df.isnull().sum().sum()
memory = f"{df.memory_usage(deep=True).sum()/1024:.2f} KB"

with c1:
    st.markdown(styles.card_template("Total Records", total_records, None, "📋", "blue"), unsafe_allow_html=True)

with c2:
    st.markdown(styles.card_template("Total Columns", total_cols, None, "📊", "purple"), unsafe_allow_html=True)

with c3:
    st.markdown(styles.card_template("Missing Values", missing_vals, None, "⚠️", "pink"), unsafe_allow_html=True)

with c4:
    st.markdown(styles.card_template("Memory Usage", memory, None, "💾", "green"), unsafe_allow_html=True)

st.write("")

# Search Input
search = st.text_input("🔍 Search Car...")

if search:
    filtered_df = df[df["Car"].str.contains(search, case=False, na=False)]
else:
    filtered_df = df

# Dataset Table
st.dataframe(
    filtered_df,
    use_container_width=True,
    height=520
)

st.caption(f"Rows: {len(filtered_df)} of {len(df)}")