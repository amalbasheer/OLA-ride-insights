
import streamlit as st
import pandas as pd
import os
import sqlalchemy as sa
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px # For interactive plots

DB_HOST = "localhost"
DB_NAME = "OLA"
DB_USER = "postgres"
DB_PASSWORD = "123456"
conn_string = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

@st.cache_resource
def get_db_engine():
    try:
        engine = sa.create_engine(conn_string)
        return engine
    except Exception as e:
        st.error(f"Could not connect to the database: {e}")
        st.stop()

engine = get_db_engine()

@st.cache_data
def execute_sql_query(query):
    try:
        with engine.connect() as connection:
            result = pd.read_sql(query, connection)
        return result
    except Exception as e:
        st.error(f"Error executing query: {e}")
        return pd.DataFrame()

st.title("📊 SQL Insights")
st.write("Run predefined SQL queries against the OLA database to extract key data and trends.")

# --- All SQL Queries Defined Here ---
SQL_QUERIES = {
    "1. Retrieve all successful bookings": """
        SELECT * FROM OLA WHERE booking_status = 'Success';
    """,
    "2. Find the average ride distance for each vehicle type": """
        SELECT
            vehicle_type,
            AVG(ride_distance) AS Average_Ride_Distance
        FROM
            ola
        WHERE
            booking_status = 'Success'
        GROUP BY
            vehicle_type
        ORDER BY
            Average_Ride_Distance DESC;
    """,
    "3. Get the total number of cancelled rides by customers": """
        SELECT
            COUNT(booking_id) AS Total_Cancelled_by_Customer
        FROM
            ola
        WHERE
            canceled_rides_by_driver = 'Canceled_by_customer';
    """,
    "4. List the top 5 customers who booked the highest number of rides": """
        SELECT
            Customer_ID,
            COUNT(Booking_ID) AS Total_Rides_Booked
        FROM
            ola
        GROUP BY
            Customer_ID
        ORDER BY
            Total_Rides_Booked DESC
        LIMIT 5;
    """,
    "5. Get the number of rides cancelled by drivers due to personal and car-related issues": """
        SELECT
            COUNT(Booking_ID) AS Total_Cancelled_by_Driver_Specific_Reasons
        FROM
            ola
        WHERE
            Canceled_Rides_by_Driver = 'Personal & Car related issues';
    """,
    "6. Find the maximum and minimum driver ratings for Prime Sedan bookings": """
        SELECT
            MAX(Driver_Ratings) AS Max_Driver_Rating_Prime_Sedan,
            MIN(Driver_Ratings) AS Min_Driver_Rating_Prime_Sedan
        FROM
            ola
        WHERE
            Vehicle_Type = 'Prime Sedan' -- Adjust based on actual Vehicle_Type names for Prime Sedan
            AND Driver_Ratings IS NOT NULL;
    """,
    "7. Retrieve all rides where payment was made using UPI": """
        SELECT * FROM ola WHERE Payment_Method = 'UPI';
    """,
    "8. Find the average customer rating per vehicle type": """
        SELECT
            Vehicle_Type,
            AVG(Customer_Rating) AS Average_Customer_Rating
        FROM
            ola
        WHERE
            Customer_Rating IS NOT NULL
        GROUP BY
            Vehicle_Type
        ORDER BY
            Average_Customer_Rating DESC;
    """,
    "9. Calculate the total booking value of rides completed successfully": """
        SELECT
            SUM(booking_Value) AS Total_Successful_Booking_Value
        FROM
            ola
        WHERE
            Booking_Status = 'Success';
    """,
    "10. List all incomplete rides along with the reason": """
        SELECT * FROM ola
        WHERE
            Incomplete_Rides = 'Yes'
            AND Incomplete_Rides_Reason IS NOT NULL;
    """
}

selected_query_name = st.selectbox(
    "Select an SQL Query to run:",
    list(SQL_QUERIES.keys())
)

if selected_query_name:
    st.subheader(f"Query: {selected_query_name}")
    query_to_run = SQL_QUERIES[selected_query_name]
    st.code(query_to_run, language="sql")

    if st.button(f"Execute {selected_query_name}"):
        with st.spinner("Executing query..."):
            results_df = execute_sql_query(query_to_run)
            if not results_df.empty:
                st.success("Query executed successfully!")
                st.write(results_df)

                # --- Conditional Charting Logic ---
                st.subheader("Visualizations:")
                if selected_query_name == "2. Find the average ride distance for each vehicle type":
                    fig = px.bar(
                        results_df,
                        x="vehicle_type",
                        y="average_ride_distance",
                        title="Average Ride Distance by Vehicle Type",
                        color="vehicle_type"
                    )
                    st.plotly_chart(fig, use_container_width=True)
                elif selected_query_name == "4. List the top 5 customers who booked the highest number of rides":
                    fig = px.bar(
                        results_df,
                        x="customer_id",
                        y="total_rides_booked",
                        title="Top 5 Customers by Number of Rides Booked",
                        color="total_rides_booked"
                    )
                    st.plotly_chart(fig, use_container_width=True)
                elif selected_query_name == "5. Get the number of rides cancelled by drivers due to personal and car-related issues":
                    # This query returns a single value, so a KPI or a small bar chart for count
                    st.metric(label="Total Driver Cancellations (Specific Reasons)", value=results_df.iloc[0, 0])
                    # If you had multiple reasons, a bar chart would be better
                elif selected_query_name == "8. Find the average customer rating per vehicle type":
                    fig = px.bar(
                        results_df,
                        x="vehicle_type",
                        y="average_customer_rating",
                        title="Average Customer Rating per Vehicle Type",
                        color="vehicle_type",
                        range_y=[1, 5]  # Assuming ratings are 1-5
                    )
                    st.plotly_chart(fig, use_container_width=True)
                elif selected_query_name == "9. Calculate the total booking value of rides completed successfully":
                    # This query returns a single total value, so a KPI is suitable
                    st.metric(label="Total Booking Value for Completed Rides", value=f"${results_df.iloc[0, 0]:,.2f}")

                csv = results_df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="Download data as CSV",
                    data=csv,
                    file_name=f"{selected_query_name.replace(' ', '_').lower()}.csv",
                    mime="text/csv",
                )
            else:
                st.warning("No results returned or an error occurred.")

