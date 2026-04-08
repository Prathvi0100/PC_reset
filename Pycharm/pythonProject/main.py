from sklearn.preprocessing import LabelEncoder

# Sample data
categories = ['red', 'blue', 'green', 'blue', 'red']

# Initialize the encoder
le = LabelEncoder()

# Fit and transform the data
numeric_labels = le.fit_transform(categories)

print(numeric_labels)
