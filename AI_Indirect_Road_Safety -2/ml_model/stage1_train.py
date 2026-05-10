import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

data = pd.read_csv("stage1_speed_data.csv")

X = data[['weather','traffic_density','visibility','road_condition','heavy_vehicle_percent']]
y = data['safe_speed']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

pickle.dump(model, open("speed_model.pkl", "wb"))
print("✅ Speed Model Ready")
