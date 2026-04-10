import streamlit as st
import pandas as pd
import pickle

# -------------------- UI --------------------
st.title("Salary Prediction App")
st.write("Predict salary based on profile")

# -------------------- Load Model --------------------
with open("model.pickle", "rb") as f:
    lr_model = pickle.load(f)

# -------------------- Inputs --------------------
age = st.number_input("Enter your age", min_value=18, max_value=100, value=25)
exp = st.number_input("Enter your years of experience", min_value=0, max_value=80, value=0)

bach = st.selectbox("Bachelor's degree", ("Yes", "No"))
master = st.selectbox("Master's degree", ("Yes", "No"))
phd = st.selectbox("PhD degree", ("Yes", "No"))

# -------------------- Prediction --------------------
if st.button("Submit"):

    # Convert Yes/No → 1/0
    bach_val = 1 if bach == "Yes" else 0
    master_val = 1 if master == "Yes" else 0
    phd_val = 1 if phd == "Yes" else 0

    # Create DataFrame
    df = pd.DataFrame({
        "Age": [age],
        "Years of Experience": [exp],
        "Bachelor's": [bach_val],
        "Master's": [master_val],
        "PhD": [phd_val]
    })

    predicted_salary = lr_model.predict(df)[0]

    st.subheader("Predicted Salary:")
    st.write(round(predicted_salary, 2))