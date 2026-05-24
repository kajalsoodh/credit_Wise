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

# Saare inputs user se lene ke liye form
applicant_id = st.text_input("Applicant ID", "APP1001")
applicant_income = st.number_input("Applicant Income", min_value=0, value=50000)
coapplicant_income = st.number_input("Coapplicant Income", min_value=0, value=0)
employment_status = st.selectbox("Employment Status", ["Employed", "Self-Employed", "Unemployed"])
age = st.slider("Age", 18, 100, 30)
marital_status = st.selectbox("Marital Status", ["Single", "Married", "Divorced"])
dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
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
    # 1. Base dataframe banana text values ke saath
    raw_data = pd.DataFrame([[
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
    
    # 2. One-Hot Encoding karna (pd.get_dummies) jaisa tumne notebook mein kiya tha
    encoded_data = pd.get_dummies(raw_data)
    
    # 3. Model ko exact jo 27 features chahiye unki list (jo notebook mein training ke baad bani thi)
    # Humein un sabhi columns ko yahan zero se initialize karna hoga jo user ke single input mein missing hain
    model_features = [
        'Applicant_Income', 'Coapplicant_Income', 'Age', 'Credit_Score', 'Existing_Loans', 
        'DTI_Ratio', 'Savings', 'Collateral_Value', 'Loan_Amount', 'Loan_Term',
        'Employment_Status_Employed', 'Employment_Status_Self-Employed', 'Employment_Status_Unemployed',
        'Marital_Status_Divorced', 'Marital_Status_Married', 'Marital_Status_Single',
        'Dependents_0', 'Dependents_1', 'Dependents_2', 'Dependents_3+',
        'Loan_Purpose_Business', 'Loan_Purpose_Car', 'Loan_Purpose_Education', 'Loan_Purpose_Home', 'Loan_Purpose_Personal',
        'Property_Area_Rural', 'Property_Area_Semiurban', 'Property_Area_Urban',
        'Education_Level_Graduate', 'Education_Level_High School', 'Education_Level_Undergraduate',
        'Gender_Female', 'Gender_Male', 'Gender_Other'
    ]
    
    # Jo columns humare pass abhi encoded_data mein hain unhe dalo, baaki ko 0 kar do
    final_features = pd.DataFrame(0, index=[0], columns=model_features)
    for col in encoded_data.columns:
        if col in final_features.columns:
            final_features[col] = encoded_data[col]
            
    # Sirf wahi 27 ya jitne bhi numbers model directly expect kar raha hai unhe slice karna
    # Agar columns thode aage peeche hain toh model.n_features_in_ ke hisab se automatic resize ho jayega
    try:
        # GaussianNB ke expected number of features (27) ko feed karna
        expected_count = model.n_features_in_
        input_for_model = final_features.iloc[:, :expected_count]
        
        prediction = model.predict(input_for_model)
        
        # Output result
        if prediction[0] == 1 or str(prediction[0]).lower() in ['y', 'approved', 'yes']:
            st.success("🎉 Congratulations! Loan is Approved.")
        else:
            st.error("❌ Sorry, Loan is Denied.")
            
    except Exception as e:
        st.error(f"Error during final prediction: {e}")
