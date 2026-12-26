import streamlit as st
import pandas as pd
import plotly.express as px
import requests
@st.cache_data
def load_data():
    df = pd.read_csv("customer_churn_prediction.csv")
    return df

churn_df = load_data()
st.set_page_config(
    page_title="customer360",
    page_icon="📊",
    layout="wide"

)

st.title("Customer 360 Analytics")

st.header("AI-Powered Customer Insights")

st.write("Welcome to our Customer 360 Analytics Platform")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    [
        "Dashboard",
        "Customer Analysis",
        "Churn Prediction",
        "Business Insights"
    ]
)


if page == "Dashboard":

    st.header("Customer Dashboard")
    st.write("Overview of customer performance and business metrics")

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Customers", "500")
    col2.metric("Total Orders", "5,000")
    col3.metric("Total Revenue", "456,482,544")
    col4.metric("Total Profit", "69,890,708")

    st.divider()

    # Customer Segmentation
    st.subheader("Customer Segmentation")

    segments = pd.DataFrame({
        "Segment": [
            "Champions",
            "Loyal",
            "Potential Loyal",
            "At Risk"
        ],
        "Customers": [67, 142, 159, 132]
    })

    fig = px.bar(
        segments,
        x="Segment",
        y="Customers",
        title="Customers by Segment",
        text="Customers"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Churn Risk Analysis
    st.subheader("Churn Risk Analysis")

    risk = pd.DataFrame({
        "Risk Level": ["Low Risk", "High Risk"],
        "Customers": [373, 127]
    })

    fig2 = px.pie(
        risk,
        names="Risk Level",
        values="Customers",
        title="Customer Churn Risk Distribution",
        hole=0.4
    )

    st.plotly_chart(fig2, use_container_width=True)



elif page == "Customer Analysis":
    st.header("Customer Analysis")
    st.write("Explore customer segments and understand customer distribution.")

    # Customer segment data
    customer_segments = pd.DataFrame({
        "Segment": [
            "Champions",
            "Loyal",
            "Potential Loyal",
            "At Risk"
        ],
        "Customers": [67, 142, 159, 132]
    })

    # Segment selection
    selected_segment = st.selectbox(
        "Select Customer Segment",
        ["All Segments", "Champions", "Loyal", "Potential Loyal", "At Risk"]
    )

    # Filter data
    if selected_segment == "All Segments":
        filtered_data = customer_segments
    else:
        filtered_data = customer_segments[
            customer_segments["Segment"] == selected_segment
        ]

    # Customer metrics
    total_customers = filtered_data["Customers"].sum()
    overall_customers = customer_segments["Customers"].sum()

    col1, col2 = st.columns(2)

    col1.metric("Customers in Selected Segment", total_customers)
    col2.metric(
        "Percentage of Total Customers",
        f"{(total_customers / overall_customers) * 100:.1f}%"
    )

    st.divider()

    # Display customer segment data
    st.subheader("Customer Segment Details")
    st.dataframe(filtered_data, use_container_width=True, hide_index=True)

    # Customer distribution chart
    st.subheader("Customer Distribution")

    fig = px.bar(
        filtered_data,
        x="Segment",
        y="Customers",
        color="Segment",
        text="Customers",
        title="Customers by Segment"
    )

    st.plotly_chart(fig, use_container_width=True)

elif page == "Churn Prediction":

    st.header("AI-Powered Churn Analysis")

    st.write("Explore customer churn predictions and risk levels.")

    # Display actual dataset
    st.subheader("Customer Churn Dataset")

    st.dataframe(churn_df, use_container_width=True)

    # Dataset information
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(churn_df))

    col2.metric(
        "High Risk Customers",
        (churn_df["Risk_Level"] == "High Risk").sum()
    )

    col3.metric(
        "Low Risk Customers",
        (churn_df["Risk_Level"] == "Low Risk").sum()
    )

    st.divider()

    # 1. Churn Risk Distribution
    st.subheader("Churn Risk Distribution")

    risk_data = churn_df["Risk_Level"].value_counts().reset_index()
    risk_data.columns = ["Risk Level", "Customers"]

    fig1 = px.pie(
        risk_data,
        names="Risk Level",
        values="Customers",
        title="High Risk vs Low Risk",
        hole=0.4
    )

    st.plotly_chart(fig1, use_container_width=True)

    # 2. Churn Prediction Distribution
    st.subheader("Churn Prediction Overview")

    churn_data = churn_df["Churn_Prediction"].value_counts().reset_index()
    churn_data.columns = ["Churn Prediction", "Customers"]

    churn_data["Churn Prediction"] = churn_data[
        "Churn Prediction"
    ].map({0: "No Churn", 1: "Churn"})

    fig2 = px.bar(
        churn_data,
        x="Churn Prediction",
        y="Customers",
        color="Churn Prediction",
        text="Customers",
        title="Predicted Churn vs No Churn"
    )

    st.plotly_chart(fig2, use_container_width=True)
    
    st.divider()

    # New Customer Prediction using FastAPI

    st.subheader("New Customer Churn Prediction")

    st.write(
        "Enter customer information to generate an AI prediction."
    )

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input(
            "Customer Age",
            min_value=18,
            max_value=100,
            value=58
        )

        recency = st.number_input(
            "Recency",
            min_value=0,
            value=123
        )

        frequency = st.number_input(
            "Frequency",
            min_value=0,
            value=6
        )

    with col2:
        monetary = st.number_input(
            "Monetary",
            min_value=0.0,
            value=557684.0
        )

        rfm_score = st.number_input(
            "RFM Score",
            min_value=1,
            max_value=5,
            value=3
        )

    if st.button("Predict Churn", type="primary"):

        customer_data = {
            "age": age,
            "Recency": recency,
            "Frequency": frequency,
            "Monetary": monetary,
            "RFM_Score": rfm_score
        }

        api_url = "https://customer-360-ai-churn-prediction.onrender.com/predict"
        try:
            response = requests.post(
                api_url,
                json=customer_data,
                timeout=10
            )

            response.raise_for_status()

            result = response.json()

            st.success("Prediction generated successfully!")

            st.subheader("AI Prediction Result")

            st.metric(
                "Predicted Class",
                result["predicted_class"]
            )

            st.write("Class Probabilities")

            probabilities = result["class_probabilities"]

            for class_name, probability in probabilities.items():

                st.write(
                    f"Class {class_name}: {probability * 100:.2f}%"
                )

                st.progress(probability)

        except requests.exceptions.Timeout:
            st.error("API is taking too long to respond. Please try again.")

        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot connect to the deployed FastAPI backend. "
                "Please check whether the API is live."
            )

        except requests.exceptions.RequestException as error:
            st.error(f"API request failed: {error}")

        except (KeyError, ValueError) as error:
            st.error(f"Invalid API response: {error}")

            
elif page == "Business Insights":

    st.header("Business Insights")
    st.write("Understand customer behavior and identify business opportunities.")

    st.divider()

    # High-risk customer analysis
    high_risk = churn_df[
        churn_df["Risk_Level"] == "High Risk"
    ]

    low_risk = churn_df[
        churn_df["Risk_Level"] == "Low Risk"
    ]

    col1, col2 = st.columns(2)

    col1.metric("Customers Requiring Attention", len(high_risk))
    col2.metric("Customers at Low Risk", len(low_risk))

    st.subheader("High-Risk Customer Segments")

    segment_risk = high_risk["customer_segment"].value_counts().reset_index()

    segment_risk.columns = ["Customer Segment", "High-Risk Customers"]

    fig = px.bar(
        segment_risk,
        x="Customer Segment",
        y="High-Risk Customers",
        color="Customer Segment",
        text="High-Risk Customers",
        title="High-Risk Customers by Segment"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Business Recommendation")

    st.write(
        "Focus retention campaigns on customer segments "
        "with a higher number of high-risk customers."
    )    