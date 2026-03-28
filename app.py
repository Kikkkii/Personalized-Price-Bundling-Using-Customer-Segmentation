import streamlit as st
import pickle
import numpy as np
import pandas as pd

# Load trained models and scaler
log_model = pickle.load(open("logistic_model.pkl", "rb"))
rf_model = pickle.load(open("rf_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# Bundle recommendations based on cluster
bundles = {
    0: ["Beauty and personal care", "Fragrances", "Vitamins & Dietary Supplements"],
    1: ["Mobile phones", "Mobile accessories", "Tablets"],
    2: ["Men's fashion", "Boy's fashion", "Girl's fashion"]
}

# UI Title
st.title("Personalized Price Bundling System")

st.write("Enter customer information to predict bundle buying behavior.")

# Input fields
total_spend = st.number_input("Total Spend", min_value=0.0)
total_orders = st.number_input("Total Orders", min_value=0)
avg_rating = st.number_input("Average Rating", min_value=0.0, max_value=5.0)
avg_delivery_days = st.number_input("Average Delivery Days", min_value=0.0)
age = st.number_input("Customer Age", min_value=0)

cluster = st.selectbox(
    "Customer Cluster (Segment)",
    [0, 1, 2]
)

model_choice = st.selectbox(
    "Choose Prediction Model",
    ["Logistic Regression", "Random Forest"]
)

# Prediction button
if st.button("Predict Bundle Buyer"):

    # Create feature array
    features = np.array([[total_spend, total_orders, avg_rating, avg_delivery_days, age]])

    # Scale features
    features_scaled = scaler.transform(features)

    # Model selection
    if model_choice == "Logistic Regression":
        prediction = log_model.predict(features_scaled)
        probability = log_model.predict_proba(features_scaled)[0][1]
    else:
        prediction = rf_model.predict(features_scaled)
        probability = rf_model.predict_proba(features_scaled)[0][1]

    # Show probability
    st.subheader("Prediction Result")
    st.write("Probability of Bundle Purchase:", round(probability * 100, 2), "%")

    # Prediction output
    if prediction[0] == 1:
        st.success("Customer is unlikely to buy bundles")

        st.subheader("Recommended Bundle for this Customer Segment")

        for item in bundles[cluster]:
            st.write("•", item)

    else:
        st.warning("Customer is likely to buy bundles")

        st.subheader("Suggested Popular Products in this Segment")

        for item in bundles[cluster]:
            st.write("•", item)