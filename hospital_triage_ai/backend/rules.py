
def emergency_check(vitals):
    if vitals["oxygen"] < 90:
        return True
    if vitals["heart_rate"] > 120:
        return True
    return False
