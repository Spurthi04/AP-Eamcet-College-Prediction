import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_csv("colleges.csv")

# Features and target
X = df[['Rank', 'Category']]
y = df[['College', 'Branch']].astype(str).agg(' - '.join, axis=1)

# Encode Category
category_encoder = LabelEncoder()
X['Category'] = category_encoder.fit_transform(X['Category'])

# Encode target (College + Branch)
target_encoder = LabelEncoder()
y_encoded = target_encoder.fit_transform(y)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save model and encoders
pickle.dump(model, open("college_model.pkl", "wb"))
pickle.dump(category_encoder, open("category_encoder.pkl", "wb"))
pickle.dump(target_encoder, open("target_encoder.pkl", "wb"))

print("Model trained and saved successfully!")

