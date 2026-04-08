import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Sample weather data (replace with actual data)
weather_data = {
    'Temperature': np.random.uniform(15, 35, 100),
    'Humidity': np.random.uniform(50, 80, 100)
}

# Create a synthetic dataset with weather data
data = {
    'Overs': np.random.uniform(1, 20, 100),
    'Runs_Scored': np.random.uniform(50, 200, 100),
    'Win': np.random.choice([0, 1], 100),
    'Temperature': weather_data['Temperature'],
    'Humidity': weather_data['Humidity']
}

df = pd.DataFrame(data)

# Prepare the data
X = df[['Overs', 'Runs_Scored', 'Temperature', 'Humidity']]
y = df['Win']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the Logistic Regression model
model = LogisticRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
conf_matrix = confusion_matrix(y_test, y_pred)
class_report = classification_report(y_test, y_pred)

print(f'Accuracy: {accuracy:.2f}')
print('Confusion Matrix:')
print(conf_matrix)
print('Classification Report:')
print(class_report)

# Visualize the results (simplified due to multiple features)
plt.scatter(df['Overs'], df['Runs_Scored'], c=df['Win'], cmap='coolwarm', alpha=0.5)
plt.xlabel('Overs')
plt.ylabel('Runs Scored')
plt.title('Scatter plot of Overs vs Runs Scored with Win/Loss Indicator')
plt.colorbar(label='Win (1) / Loss (0)')
plt.show()

# User input for future prediction
def get_user_input():
    while True:
        try:
            overs = float(input("Enter the number of overs: "))
            runs_scored = float(input("Enter the runs scored: "))
            temperature = float(input("Enter the temperature: "))
            humidity = float(input("Enter the humidity: "))
            user_data = pd.DataFrame([[overs, runs_scored, temperature, humidity]], columns=['Overs', 'Runs_Scored', 'Temperature', 'Humidity'])
            return user_data
        except ValueError:
            print("Invalid input. Please enter numeric values.")

# Get input from the user
user_input = get_user_input()

# Make prediction
prediction = model.predict_proba(user_input)

# Access win and loss probabilities
win_proba = prediction[0][1]  # Probability of class 1 (win)
loss_proba = prediction[0][0]  # Probability of class 0 (loss)

# Output prediction with probability
result = "Win" if prediction[0][1] > 0.5 else "Loss"  # Adjust threshold as needed
print(f"Based on your input, the prediction is: {result} (Win Probability: {win_proba:.2f}, Loss Probability: {loss_proba:.2f})")