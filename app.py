
import streamlit as st
import pandas as pd
import joblib
import os

model = joblib.load(
    r"C:\Users\tiwar\OneDrive\Documents\customer_churn_model.pkl"
)

features = joblib.load(
    r"C:\Users\tiwar\OneDrive\Documents\customer_churn_features.pkl"
)



st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Customer Churn Prediction")

# Professional Dashboard Styling

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FC;
}

h1 {
    color: #17365D;
    font-weight: bold;
}

h2, h3 {
    color: #24476B;
}

.stButton > button {
    background-color: #1769AA;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 25px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #0D477A;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.write("Predict whether a customer is likely to leave the service.")

st.subheader("Enter Customer Details")

age = st.number_input("Age", min_value=18, max_value=100, value=30)
tenure = st.number_input("Tenure", min_value=0, max_value=100, value=12)
usage = st.number_input("Usage Frequency", min_value=0, max_value=100, value=10)
support = st.number_input("Support Calls", min_value=0, max_value=20, value=2)
payment = st.number_input("Payment Delay", min_value=0, max_value=60, value=5)
spend = st.number_input("Total Spend", min_value=0.0, value=500.0)
interaction = st.number_input("Last Interaction", min_value=0, max_value=60, value=10)

gender = st.selectbox("Gender", ["Male", "Female"])
subscription = st.selectbox(
    "Subscription Type",
    ["Basic", "Standard", "Premium"]
)
contract = st.selectbox(
    "Contract Length",
    ["Monthly", "Quarterly", "Annual"]
)

if st.button("Predict Churn"):

    input_values = [[
        age,
        tenure,
        usage,
        support,
        payment,
        spend,
        interaction,
        1 if gender == "Male" else 0,
        1 if subscription == "Premium" else 0,
        1 if subscription == "Standard" else 0,
        1 if contract == "Monthly" else 0,
        1 if contract == "Quarterly" else 0
    ]]

    input_data = pd.DataFrame(
    input_values,
    columns=features
    )

    prediction = model.predict(input_data)

    probability = model.predict_proba(input_data)[0][1]
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Customer Age", age)

    with col2:
        st.metric("Customer Tenure", tenure)

    with col3:
        st.metric(
            "Churn Probability",
            f"{probability * 100:.2f}%"
    )



    if probability >= 0.70:
        st.error("🔴 High Risk - Customer is likely to Churn!")

    elif probability >= 0.40:
        st.warning("🟡 Medium Risk - Customer may Churn!")

    else:
        st.success("🟢 Low Risk - Customer is likely to Stay!")
        st.subheader("Churn Probability Analysis")

    st.progress(float(probability))

    st.write(
        f"Churn Probability: {probability * 100:.2f}%"
    )

    st.subheader("Customer Insights")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Subscription Type:**", subscription)
        st.write("**Contract Length:**", contract)

    with col2:
        st.write("**Support Calls:**", support)
        st.write("**Payment Delay:**", payment)
        st.subheader("Retention Recommendations")

    if probability >= 0.70:
        st.warning("Recommended Actions:")
        st.write("1. Contact customer immediately.")
        st.write("2. Offer a special discount.")
        st.write("3. Resolve pending support issues.")

    elif probability >= 0.40:
        st.info("Recommended Actions:")
        st.write("1. Send customer engagement emails.")
        st.write("2. Provide loyalty benefits.")

    else:
        st.success("Customer retention risk is low.")
        st.write("Continue regular engagement.")