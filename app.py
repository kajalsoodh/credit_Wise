import streamlit as st
import pandas as pd
import numpy as np
import joblib
import pickle

# Model load karne ki koshish
try:
    model = joblib.load('model.pkl')
except:
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)

st.title("Credit Wise System 💳")
st.write("Enter the applicant details below to predict loan approval status:")

# Saare 19 columns ke inputs user se lene ke liye form
applicant_id = st.text_input("Applicant ID", "APP1001")
applicant_income = st.number_input("Applicant Income", min_value=0, value=50000)
coapplicant_income = st.number_input("Coapplicant Income", min_value=0, value=0)
employment_status = st.selectbox("Employment Status", ["Employed", "Self-Employed", "Unemployed"])
age = st.slider("Age", 18, 100, 30)
marital_status = st.selectbox("Marital Status", ["Single", "Married", "Divorced"])
dependents = st.selectbox("Dependents", [0, 1, 2, "3+"])
credit_score = st.slider("Credit Score", 300, 850, 700)
existing_loans = st.number_input("Existing Loans count", min_value=0, value=0)
dti_ratio = st.number_input("DTI Ratio (Debt-to-Income)", min_value=0.0, max_value=1.0, value=0.3, step=0.01)
savings = st.number_input("Savings Balance", min_value=0, value=5000)
collateral_value = st.number_input("Collateral Value", min_value=0, value=0)
loan_amount = st.number_input("Requested Loan Amount", min_value=0, value=15000)
loan_term = st.number_input("Loan Term (in months)", min_value=1, value=360)
loan_purpose = st.selectbox("Loan Purpose", ["Home", "Personal", "Education", "Car", "Business"])
property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])
education_level = st.selectbox("Education Level", ["Graduate", "Undergraduate", "High School"])
gender = st.selectbox("Gender", ["Male", "Female", "Other"])
employer_category = st.text_input("Employer Category", "Type A")

# Predict Button
if st.button("Predict Loan Status"):
    # Saare inputs ko exact usi order mein data frame mein daalna jo Jupyter mein tha
    input_data = pd.DataFrame([[
        applicant_id, applicant_income, coapplicant_income, employment_status, age,
        marital_status, dependents, credit_score, existing_loans, dti_ratio,
        savings, collateral_value, loan_amount, loan_term, loan_purpose,
        property_area, education_level, gender, employer_category
    ]], columns=[
        'Applicant_ID', 'Applicant_Income', 'Coapplicant_Income', 'Employment_Status', 'Age',
        'Marital_Status', 'Dependents', 'Credit_Score', 'Existing_Loans', 'DTI_Ratio',
        'Savings', 'Collateral_Value', 'Loan_Amount', 'Loan_Term', 'Loan_Purpose',
        'Property_Area', 'Education_Level', 'Gender', 'Employer_Category'
    ])
    
    try:
        prediction = model.predict(input_data)
        
        # Output result
        if prediction[0] == 1 or str(prediction[0]).lower() == 'y' or str(prediction[0]).lower() == 'approved':
            st.success("🎉 Congratulations! Loan is Approved.")
        else:
            st.error("❌ Sorry, Loan is Denied.")
            
    except Exception as e:
        st.error(f"Prediction ke waqt error aaya: {e}")
        st.info("Tip: Agar aapne notebook mein Label Encoding ya One-Hot Encoding ki thi, toh app.py mein bhi inputs ko encode karna padega.")
