# Credit Card Fraud Detection

## Overview
This repository contains a machine learning project designed to identify fraudulent credit card transactions. The goal of this project is to accurately classify transactions as legitimate or fraudulent, minimizing false positives while handling a highly imbalanced dataset.

## Project Structure
* **`app.py`**: The main application script used to run the user interface or API for testing the model.
* **`fraud_model.pkl`**: The saved (serialized) machine learning model that has been pre-trained on the transaction data.
* **`requirements.txt`**: The list of Python libraries and dependencies needed to execute the code.

## Technologies Used
* **Language:** Python
* **Libraries:** Scikit-Learn, Pandas, NumPy 

## How to Run Locally
1. Clone this repository to your local machine.
2. Navigate to the project directory.
3. Install the required dependencies by running:
   `pip install -r requirements.txt`
4. Execute the application script:
   `python app.py` *(Note: If you built this using Streamlit, use `streamlit run app.py` instead).*
