import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier

# Simulated training data
# Features: age, symptoms_count, heart_rate, oxygen_level, emergency_flag
X = np.array([
    [65, 4, 120, 88, 1],
    [30, 1, 75, 98, 0],
    [50, 3, 110, 92, 1],
    [25, 1, 70, 99, 0],
    [40, 2, 90, 96, 0],
    [70, 4, 130, 85, 1],
])

# Labels: 0 = Low, 1 = Medium, 2 = High, 3 = Critical
y = np.array([3, 0, 2, 0, 1, 3])

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# Save model to file
with open("risk_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Risk model trained and saved as risk_model.pkl")

