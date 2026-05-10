def assign_department(symptoms):
    s = symptoms.lower()

    if "tooth" in s:
        return "Dentist"
    elif "nerve" in s:
        return "Neurologist"
    elif "chest" in s:
        return "Cardiologist"
    elif "bone" in s or "fracture" in s:
        return "Orthopedic"
    else:
        return "General Physician"

