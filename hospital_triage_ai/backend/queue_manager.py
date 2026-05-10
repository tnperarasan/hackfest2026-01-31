priority_queue = []

def add_to_queue(patient):
    priority_queue.append(patient)
    priority_queue.sort(key=lambda x: x["priority"])

def remove_patient(pid):
    global priority_queue
    priority_queue = [p for p in priority_queue if p["id"] != pid]

def get_queue():
    return priority_queue

