import streamlit as st
import joblib
import numpy as np
import pandas as pd
# 1. Load the trained model
model = joblib.load('fraud_model.pkl')


st.subheader("Bulk Transaction Checker")
st.write("Upload a CSV file to check multiple transactions at once.")

# 1. Create the file uploader widget
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

# 2. Check if a file was successfully uploaded
if uploaded_file is not None:
    
    # Read the CSV file using Pandas
    input_data = pd.read_csv(uploaded_file)
    # --- NEW CLEANUP CODE ---
    # 1. Drop the 'Class' column if it is in the uploaded file
    if 'Class' in input_data.columns:
        input_data = input_data.drop('Class', axis=1)
        
    # 2. Rename Amount and Time to match the trained model
    input_data = input_data.rename(columns={
        'Amount': 'scaled_amount', 
        'Time': 'scaled_time'
    })
    # ------------------------

    # Show a quick preview of the uploaded data on the screen
    
    # Show a quick preview of the uploaded data on the screen
    st.write("Preview of uploaded data:")
    st.dataframe(input_data.head())
    
    # Create a button to run the predictions
    if st.button("Check for Fraud"):
# --- NEW REORDERING CODE ---
    # Ask the model what order it expects, and rearrange the CSV to match
        expected_columns = model.feature_names_in_
        input_data = input_data[expected_columns]
    # ---------------------------

    
        # Run the model on the entire dataset at once
        predictions = model.predict(input_data)
        
        # Add the model's predictions as a new column in the dataset
        input_data['Fraud_Prediction'] = predictions
        input_data['Fraud_Prediction'] = input_data['Fraud_Prediction'].replace({1: 'Fraud 🚨', 0: 'Safe ✅'})
        # Display the final results (1 usually means Fraud, 0 means Safe)
        st.success("Predictions complete!")
        st.write("Results:")
        st.dataframe(input_data)


# 2. Create the Title and Description
st.title("Credit Card Fraud Detection System")
st.write("Enter the transaction details below to check for potential fraud.")

# 3. Create input fields for features 
# (For simplicity, we use the first few V features and the Amount)
v1 = st.number_input("Feature V1")
v2 = st.number_input("Feature V2")
v3 = st.number_input("Feature V3")
amount = st.number_input("Transaction Amount ($)")

# 4. Create a Predict button
if st.button("Analyze Transaction"):
    # Create a feature array (Note: Model expects all features used during training)
    # We fill the rest with zeros for this basic demo
    features = np.zeros(30) 
    features[0] = amount
    features[2] = v1
    features[3] = v2
    features[4] = v3
    
    prediction = model.predict([features])
    
    if prediction[0] == 1:
        st.error("Warning: This transaction is likely FRAUDULENT!")
    else:
        st.success("This transaction appears to be LEGITIMATE.")