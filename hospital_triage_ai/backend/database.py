patients_db = {}

def init_db():
    global patients_db
    patients_db = {}

def get_patient(name):
    return patients_db.get(name)

def save_patient(name, age, gender):
    patients_db[name] = (age, gender)

