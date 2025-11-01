import streamlit as st
import os
import pandas as pd
from sqlalchemy import create_engine
import base64 # Not strictly needed here, but kept for context if you add local images later

# --- Database Connection ---
DB_HOST = "localhost"
DB_NAME = "OLA"
DB_USER = "postgres"
DB_PASSWORD = "123456"
power_bi="https://drive.google.com/file/d/1byI2IPkIW_DG-00L1ihRKWP7PyatnDc5/view?usp=sharing"


if not all([DB_HOST, DB_NAME, DB_USER, DB_PASSWORD, power_bi]):
    st.error("Missing database credentials")
    st.stop()

conn_string = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

@st.cache_resource # Use st.cache_resource for objects that shouldn't be recreated on rerun
def get_db_engine():
    try:
        engine = create_engine(conn_string)
        return engine
    except Exception as e:
        st.error(f"Could not connect to the database: {e}")
        st.stop()

engine = get_db_engine()

# --- Streamlit App Configuration ---
st.set_page_config(
    page_title="OLA Ride Analytics",
    page_icon="🚕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Home Page Content ---
st.title("🚕 OLA Ride Data Analytics Dashboard")

st.markdown(
    """
    Welcome to the OLA Ride Data Analytics Dashboard! This application provides a comprehensive suite
    of tools to explore booking trends, customer behavior, and operational efficiency
    within the OLA ride-hailing dataset.

    Navigate through the different sections using the sidebar or the quick links below to:
    *   **SQL Insights:** Run predefined SQL queries to extract specific data points and aggregations.
    *   **Power BI Dashboard:** Interact with a full Power BI report for dynamic data visualization.
    *   **About:** Learn more about the project, its goals, and the technologies used.

    ### Business Use Cases Addressed:
    *   **Identifying peak demand hours and optimizing driver allocation.**
    *   **Analyzing customer behavior for personalized marketing strategies.**
    *   **Understanding pricing patterns and surge pricing effectiveness.**
    *   **Detecting anomalies or fraudulent activities in ride data.**

    This project leverages a robust data pipeline, from raw data to actionable insights,
    combining the power of SQL for data extraction, Power BI for interactive visualization,
    and Streamlit for a user-friendly analytical application.
    """
)


st.markdown("---")

st.subheader("Quick Navigation:")

# Create columns for the buttons
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Go to SQL Insights 📊", use_container_width=True):
        st.switch_page("pages/sql.py") # Use the relative path to the page file

with col2:
    if st.button("Go to Power BI Dashboard 📈", use_container_width=True):
        st.switch_page("pages/powerbi.py") # Use the relative path to the page file

with col3:
    if st.button("About This Project ℹ️", use_container_width=True):
        st.switch_page("pages/about.py") # Use the relative path to the page file

st.markdown("---")

