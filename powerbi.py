import streamlit as st
import os

power_bi="https://drive.google.com/file/d/1byI2IPkIW_DG-00L1ihRKWP7PyatnDc5/view?usp=sharing"

if not power_bi:
    st.error("Power BI Embed URL not found.")
    st.stop()

st.title("📈 Interactive Power BI Dashboard")
st.write("Explore dynamic visualizations of OLA ride data, covering trends, revenue, cancellations, and ratings.")

# --- Power BI Embedding ---
# Adjust width and height as needed to fit your dashboard layout
st.components.v1.iframe(power_bi, width=500, height=500, scrolling=True)

st.subheader("Dashboard Preview:")
try:
    st.image("static/dashboard_screenshot.png", caption="Interactive Power BI Dashboard Overview")
except FileNotFoundError:
    st.warning("Dashboard screenshot image not found. Please ensure 'static/dashboard_screenshot.png' exists.")
st.markdown("---")

st.subheader("Segregated visuals:")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button("Overall", use_container_width=True):
        st.image("static/overall.png", caption="Overall")

with col2:
    if st.button("Vehicle Type", use_container_width=True):
        st.image("static/vehicletype.png", caption="Vehicle Type")

with col3:
    if st.button("Revenue", use_container_width=True):
        st.image("static/revenue.png", caption="Revenue")

with col4:
    if st.button("Cancellation", use_container_width=True):
        st.image("static/cancellation.png", caption="Cancellation")

with col5:
    if st.button("Rating", use_container_width=True):
        st.image("static/rating.png", caption="Rating")

st.markdown("---")


st.markdown(
    """
    **Note:** This dashboard is interactive. You can use the filters, slicers, and drill-through
    options within the Power BI report to explore the data in detail. As there is no organisational email id
    not possible to publish, there fore it will not be shown in this app using url, here sharing drive link instead
    """
)