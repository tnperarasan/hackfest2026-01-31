from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import pickle
import numpy as np
import os

app = Flask(__name__, static_folder="static")
CORS(app)

# Path setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "..", "ml_model") # Matches your folder name

# Load models
speed_model = pickle.load(open(os.path.join(MODEL_DIR, "speed_model.pkl"), "rb"))
severity_model = pickle.load(open(os.path.join(MODEL_DIR, "severity_model.pkl"), "rb"))

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    try:
        # Step 1: Predict Safe Speed
        # Features: weather, traffic, visibility, road, heavy
        s1_features = np.array([[ 
            float(data["weather"]), float(data["traffic"]), 
            float(data["visibility"]), float(data["road"]), float(data["heavy"])
        ]])
        safe_speed = speed_model.predict(s1_features)[0]

        # Step 2: Predict Severity (Uses speed from Step 1)
        # Features: weather, traffic, visibility, road, speed
        s2_features = np.array([[ 
            float(data["weather"]), float(data["traffic"]), 
            float(data["visibility"]), float(data["road"]), safe_speed
        ]])
        severity_idx = int(severity_model.predict(s2_features)[0])

        severity_map = {0: "Low", 1: "Moderate", 2: "Serious", 3: "Critical"}

        return jsonify({
            "safe_speed": round(float(safe_speed), 1),
            "severity": severity_map.get(severity_idx, "Unknown")
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
