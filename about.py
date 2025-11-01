import streamlit as st

st.title("ℹ️ About This Project")

st.header("Project Overview")
st.markdown(
    """
    This project is an end-to-end data analytics solution for an OLA-like ride-hailing dataset.
    It demonstrates the process of data understanding, cleaning, insightful query development,
    interactive dashboarding, and deployment through a user-friendly Streamlit application.
    """
)

st.header("Business Use Cases")
st.markdown(
    """
    *   **Identifying peak demand hours and optimizing driver allocation:** Visualizing ride volume over time and analyzing V_TAT.
    *   **Analyzing customer behavior for personalized marketing strategies:** Understanding top customers, payment methods, and rating patterns.
    *   **Understanding pricing patterns and surge pricing effectiveness:** Analyzing booking value distribution against ride distance and vehicle types.
    *   **Detecting anomalies or fraudulent activities in ride data:** Initial EDA and specific queries can flag unusual patterns.
    """
)

st.header("Technical Stack")
st.markdown(
    """
    *   **Programming Language:** Python
    *   **Data Manipulation:** Pandas, NumPy
    *   **Database:** PostgreSQL
    *   **SQL Queries:** Custom queries for data extraction
    *   **Data Visualization:** Power BI, Matplotlib, Seaborn
    *   **Web Application Framework:** Streamlit
    *   **Version Control:** Git
    """
)

st.header("How to Use the App")
st.markdown(
    """
    1.  **SQL Insights:** Navigate to the "SQL Insights" page from the sidebar. Select a predefined query from the dropdown and click "Execute" to see the tabular results directly from the database.
    2.  **Interactive Dashboard:** Visit the "Power BI Dashboard" page to interact with the full Power BI report. Use its filters and slicers to drill down into specific data points.
    3.  **About:** You're here!
    """
)

st.markdown("---")
st.info("Developed by Amal.")