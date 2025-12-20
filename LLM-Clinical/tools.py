# tools.py

def search_patient(name: str):
    if name == "Ravi Kumar":
        return {"patient_id": "P123", "name": "Ravi Kumar"}
    return None


def check_insurance_eligibility(patient_id: str, specialty: str):
    return {
        "patient_id": patient_id,
        "specialty": specialty,
        "eligible": True
    }


def find_available_slots(specialty: str, date_range: str):
    return {
        "specialty": specialty,
        "slots": [
            "10:00",
            "11:30",
            "09:00"
        ]
    }


def book_appointment(patient_id: str, specialty: str, slot: str):
    return {
        "appointment_id": "APT456",
        "patient_id": patient_id,
        "specialty": specialty,
        "slot": slot,
        "status": "CONFIRMED"
    }
