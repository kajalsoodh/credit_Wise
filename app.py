import streamlit as st
import pandas as pd
import joblib

# 1. Model load karo (Jo tumne model.pkl upload kiya hai)
try:
    model = joblib.load('model.pkl')
except:
    import pickle
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)

st.title("Credit Wise System 💳")
st.write("Welcome! Enter details to predict credit status.")

# 2. Yahan apne model ke hisab se input boxes banao
# (Abhi ke liye main example de raha hoon, tum ise apne model ke columns ke hisab se badal sakte ho)
income = st.number_input("Annual Income", min_value=0, value=50000)
credit_score = st.slider("Credit Score", 300, 850, 650)
loan_amount = st.number_input("Loan Amount", min_value=0, value=15000)

# 3. Prediction Button
if st.button("Predict"):
    # Apne inputs ko data frame mein daalo
    features = pd.DataFrame([[income, credit_score, loan_amount]], 
                            columns=['Income', 'CreditScore', 'LoanAmount']) # Apne actual columns ke naam yahan likhna
    
    prediction = model.predict(features)
    
    if prediction[0] == 1:
        st.success("🎉 Credit Approved!")
    else:
        st.error("❌ Credit Denied.")
   
