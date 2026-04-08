import pandas as pd
import numpy as np
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


# Function to load and preprocess data
def load_data(file_path):
    ds = pd.read_csv(file_path)
    ds.columns = ds.columns.str.strip()

    label_encoders = {}
    for column in ds.columns:
        if ds[column].dtype == 'object':
            le = LabelEncoder()
            ds[column] = le.fit_transform(ds[column])
            label_encoders[column] = le
    return ds, label_encoders


# Function to split data
def split_data(ds):
    X = ds.iloc[:, 1:12]  # Features
    y = ds['loan_status']  # Target variable
    return train_test_split(X, y, test_size=0.2, random_state=42)


# Function to initialize and train the model
def train_model(X_train, y_train):
    model = LogisticRegression(max_iter=10000)
    model.fit(X_train, y_train)
    return model


# Function to preprocess user input
def preprocess_input(input_data, label_encoders):
    input_df = pd.DataFrame([input_data])
    for column in input_df.columns:
        if input_df[column].dtype == 'object':
            le = label_encoders.get(column)
            if le:
                input_df[column] = input_df[column].apply(lambda x: le.transform([x])[0] if x in le.classes_ else -1)
    return input_df


# Main function to run the app
def main():
    st.title("Loan Approval Prediction")

    # Load and preprocess dataset
    ds, label_encoders = load_data('newset.csv')
    X_train, X_test, y_train, y_test = split_data(ds)

    # Train the model
    model = train_model(X_train, y_train)

    # Evaluate the model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)

    # Create input fields for user input
    input_data = {}
    for column in X_train.columns:
        if ds[column].dtype == 'int64':
            input_data[column] = st.number_input(f"Enter {column}:", value=0, step=1)
        else:
            input_data[column] = st.text_input(f"Enter {column}:")

    # Make predictions
    if st.button('Predict'):
        input_df = preprocess_input(input_data, label_encoders)
        prediction = model.predict(input_df)
        prediction_proba = model.predict_proba(input_df)

        prob_approval = prediction_proba[0][1]  # Probability of approval
        prob_rejection = prediction_proba[0][0]  # Probability of rejection

        if prediction[0] == 0:
            st.write(f"The loan application is likely to be rejected with a probability of {prob_rejection:.2f}.")
            st.write("Consider improving your credit score or reducing your debt-to-income ratio.")
        else:
            st.write(f"The loan application is likely to be approved with a probability of {prob_approval:.2f}.")
            st.write("Your financial profile appears strong. Keep maintaining a good credit history.")

    # Optionally display model accuracy and classification report
    # Remove this block for deployment to avoid showing internal details
    st.write(f"Model Accuracy: {accuracy:.2f}")
    st.write("Classification Report:")
    st.text(report)


if __name__ == "_main_":
    main()