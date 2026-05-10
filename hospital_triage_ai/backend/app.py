from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np

from rules import emergency_check
from department import assign_department
from database import init_db, get_patient, save_patient
from queue_manager import add_to_queue, remove_patient, get_queue

app = Flask(__name__)
CORS(app)

# Initialize database
init_db()

# Load ML model
model = pickle.load(open("../ml/risk_model.pkl", "rb"))

@app.route("/register", methods=["POST"])
def register():
    data = request.json

    name = data["name"]
    symptoms = data["symptom"]
    vitals = data["vitals"]

    # Check existing patient
    existing = get_patient(name)
    if existing:
        age, gender = existing
    else:
        age = data["age"]
        gender = data["gender"]
        save_patient(name, age, gender)

    # Emergency detection
    emergency = emergency_check(vitals)

    # ML features (must match training)
    symptoms_count = len(symptoms.split(","))
    emergency_flag = 1 if emergency else 0

    X = np.array([[age, symptoms_count, vitals["heart_rate"], vitals["oxygen"], emergency_flag]])
    risk_index = model.predict(X)[0]

    risk_map = {0: "LOW", 1: "MEDIUM", 2: "HIGH", 3: "CRITICAL"}
    risk = risk_map[risk_index]

    priority_map = {"CRITICAL": 1, "HIGH": 2, "MEDIUM": 3, "LOW": 4}
    priority = priority_map[risk]

    patient = {
        "id": name,
        "risk": risk,
        "priority": priority,
        "department": assign_department(symptoms),
        "wait_time": (priority - 1) * 10
    }

    add_to_queue(patient)
    return jsonify(patient)

@app.route("/queue", methods=["GET"])
def queue():
    return jsonify(get_queue())

@app.route("/consult/<pid>", methods=["POST"])
def consult(pid):
    remove_patient(pid)
    return jsonify({"status": "Consultation Completed"})

if __name__ == "__main__":
    app.run(debug=True)

