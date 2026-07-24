# Credit Card Fraud Detection

🚀 **Live Interactive Web App:** [Test the Model Here](https://credit-card-fraud-detection-komijmqma3ngjcijhehwjx.streamlit.app/)

## Overview
This repository contains a machine learning project designed to identify fraudulent credit card transactions. The goal of this project is to accurately classify transactions as legitimate or fraudulent, minimizing false positives while handling a highly imbalanced dataset.

## Project Structure
* **`app.py`**: The Streamlit application script used to run the interactive web interface.
* **`fraud_model.pkl`**: The saved (serialized) machine learning model that has been pre-trained on the transaction data.
* **`requirements.txt`**: The list of Python libraries and dependencies needed to execute the code.

## Technologies Used
* **Language:** Python
* **Libraries:** Scikit-Learn, Pandas, NumPy, Streamlit

## How to Run Locally
1. Clone this repository to your local machine.
2. Navigate to the project directory.
3. Install the required dependencies by running:
   `pip install -r requirements.txt`
4. Execute the application script:
   `streamlit run app.py`
