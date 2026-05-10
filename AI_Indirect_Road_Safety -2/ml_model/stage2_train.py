import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

data = pd.read_csv("stage2_accident_data.csv")

X = data[['weather','traffic_density','visibility','road_condition','speed']]
y = data['severity']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

pickle.dump(model, open("severity_model.pkl", "wb"))
print("✅ Severity Model Ready")
