import streamlit as st
import pickle
import numpy as np

# Load Model & Scaler
model = pickle.load(open('models/creditsense_model.pkl', 'rb'))
scaler = pickle.load(open('models/creditsense_scaler.pkl', 'rb'))

# Page Config
st.set_page_config(page_title="CreditSense", page_icon="💳", layout="centered")

# Title
st.title("💳 CreditSense")
st.subheader("Credit Scoring Prediction App")
st.write("Enter the applicant details below to predict credit risk.")

# Input Fields
st.header("Applicant Details")

age = st.slider("Age", 18, 75, 30)
sex = st.selectbox("Sex", ["Male", "Female"])
job = st.selectbox("Job Type", [0, 1, 2, 3])
housing = st.selectbox("Housing", ["Own", "Free", "Rent"])
saving_accounts = st.selectbox("Saving Accounts", ["Little", "Moderate", "Quite Rich", "Rich", "Unknown"])
checking_account = st.selectbox("Checking Account", ["Little", "Moderate", "Rich", "Unknown"])
credit_amount = st.number_input("Credit Amount ($)", min_value=100, max_value=20000, value=1000)
duration = st.slider("Duration (Months)", 6, 72, 12)
purpose = st.selectbox("Purpose", ["Car", "Furniture/Equipment", "Radio/TV", "Domestic Appliances", "Repairs", "Education", "Business", "Vacation/Others"])

# Encode Inputs
sex_encoded = 1 if sex == "Male" else 0
housing_encoded = {"Own": 2, "Free": 0, "Rent": 1}[housing]
saving_encoded = {"Little": 1, "Moderate": 2, "Quite Rich": 3, "Rich": 4, "Unknown": 0}[saving_accounts]
checking_encoded = {"Little": 1, "Moderate": 2, "Rich": 3, "Unknown": 0}[checking_account]
purpose_encoded = {"Car": 0, "Furniture/Equipment": 1, "Radio/TV": 2, "Domestic Appliances": 3, "Repairs": 4, "Education": 5, "Business": 6, "Vacation/Others": 7}[purpose]

# Predict Button
if st.button("🔍 Predict Credit Risk"):
    input_data = np.array([[age, sex_encoded, job, housing_encoded,
                            saving_encoded, checking_encoded,
                            credit_amount, duration, purpose_encoded]])
    
    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)[0]
    probability = model.predict_proba(input_scaled)[0]

    st.header("Prediction Result")
    
    if prediction == 0:
        st.error("❌ Bad Credit Risk")
        st.write(f"Probability of Bad Risk: **{probability[0]*100:.2f}%**")
    else:
        st.success("✅ Good Credit Risk")
        st.write(f"Probability of Good Risk: **{probability[1]*100:.2f}%**")

    st.info("Note: This prediction is based on ML model and should not be used as final financial advice.")