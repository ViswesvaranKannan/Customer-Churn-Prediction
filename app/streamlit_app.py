import streamlit as st
import pandas as pd
import joblib
model = joblib.load("models/churn_model_deploy.pkl")
scaler = joblib.load("models/scaler_deploy.pkl")
feature_names = joblib.load("models/feature_names_deploy.pkl")
st.set_page_config(page_title="Customer Churn Predictor", page_icon="📊", layout="centered")
st.sidebar.title("About")
st.sidebar.info(
    """
    **Customer Churn Prediction App**

    Predict whether a telecom customer is likely to churn.

    **Model:** Logistic Regression

    **Accuracy:** 79.2%

    **Built With:**
    - Python
    - Scikit-Learn
    - Streamlit
    """
)
st.title("📊 Customer Churn Prediction")
st.write("Predict whether a telecom customer is likely to leave the telecom service.")
senior = st.selectbox("Senior Citizen", [0, 1], help="0 = No, 1 = Yes")
tenure = st.slider("Tenure (Months)", min_value=0, max_value=72, value=12)
monthly_charges = st.number_input("Monthly Charges", min_value=18.0, max_value=120.0, value=70.0)
contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
payment = st.selectbox("Payment Method",["Electronic check", "Credit card (automatic)", "Mailed check", "Bank transfer"])
if st.button("Predict Churn"):
    data = {
        'SeniorCitizen': senior,
        'tenure': tenure,
        'MonthlyCharges': monthly_charges,
        'InternetService_Fiber optic': 0,
        'InternetService_No': 0,
        'Contract_One year': 0,
        'Contract_Two year': 0,
        'PaymentMethod_Credit card (automatic)': 0,
        'PaymentMethod_Electronic check': 0,
        'PaymentMethod_Mailed check': 0
    }
    if contract == "One year":
        data['Contract_One year'] = 1
    elif contract == "Two year":
        data['Contract_Two year'] = 1
    if internet == "Fiber optic":
        data['InternetService_Fiber optic'] = 1
    elif internet == "No":
        data['InternetService_No'] = 1
    if payment == "Credit card (automatic)":
        data['PaymentMethod_Credit card (automatic)'] = 1
    elif payment == "Electronic check":
        data['PaymentMethod_Electronic check'] = 1
    elif payment == "Mailed check":
        data['PaymentMethod_Mailed check'] = 1
    input_df = pd.DataFrame([data])
    input_df = input_df.reindex(columns=feature_names)
    input_scaled = scaler.transform(input_df)
    prediction = model.predict(input_scaled)[0]
    probability = model.predict_proba(input_scaled)[0][1]
    st.subheader("Prediction Result")
    st.metric(label="Churn Probability", value=f"{probability:.2%}")
    if probability > 0.70:
        st.error("🔴 High Risk Customer")
        st.write("### Recommended Actions")
        st.write("- Offer loyalty discounts")
        st.write("- Contact customer proactively")
        st.write("- Review customer satisfaction")
    elif probability > 0.40:
        st.warning("🟡 Medium Risk Customer")
        st.write("### Recommended Actions")
        st.write("- Monitor engagement levels")
        st.write("- Offer personalized plans")
    else:
        st.success("🟢 Low Risk Customer")
        st.write("### Recommended Actions")
        st.write("- Maintain current service quality")
        st.write("- Continue customer engagement")