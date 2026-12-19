import os
import pickle
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, '..', 'Data-processed', 'crop_recommendation.csv')
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'RandomForest.pkl')

# Load dataset
data = pd.read_csv(DATA_PATH)

# Features and target
X = data[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
y = data['label']

# Train model
rf = RandomForestClassifier(random_state=42)
rf.fit(X, y)

# Save in models folder
os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
with open(MODEL_PATH, 'wb') as f:
    pickle.dump(rf, f)

print("Crop Recommendation Model retrained and saved!")
