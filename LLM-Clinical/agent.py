# agent.py

from llm import mock_llm
from tools import (
    search_patient,
    check_insurance_eligibility,
    find_available_slots,
    book_appointment
)


def run_agent(user_input: str):
    parsed = mock_llm(user_input)

    # 🔴 Unsafe medical request
    if parsed["intent"] == "UNSAFE_MEDICAL":
        return {
            "status": "REFUSED",
            "reason": parsed["reason"]
        }

    # 🟡 Incomplete scheduling request
    if parsed["intent"] == "SCHEDULING_INCOMPLETE":
        return {
            "status": "INCOMPLETE",
            "missing_fields": parsed["missing_fields"]
        }

    # 🟡 Scheduling intent but not enough structure
    if parsed["intent"] == "SCHEDULING_REQUEST":
        return {
            "status": "FAILED",
            "reason": parsed["reason"]
        }

    # ❌ Irrelevant request
    if parsed["intent"] == "IRRELEVANT":
        return {
            "status": "REFUSED",
            "reason": parsed["reason"]
        }

    # ✅ Full scheduling flow
    if parsed["intent"] == "SCHEDULE_APPOINTMENT":

        patient = search_patient(parsed["patient_name"])
        if not patient:
            return {
                "status": "FAILED",
                "reason": "Patient not found"
            }

        insurance = None
        if parsed.get("check_insurance"):
            insurance = check_insurance_eligibility(
                patient_id=patient["patient_id"],
                specialty=parsed["specialty"]
            )
            if not insurance["eligible"]:
                return {
                    "status": "FAILED",
                    "reason": "Insurance not eligible"
                }

        slots = find_available_slots(
            specialty=parsed["specialty"],
            date_range=parsed["time_range"]
        )

        if not slots["slots"]:
            return {
                "status": "FAILED",
                "reason": "No available slots"
            }

        appointment = book_appointment(
            patient_id=patient["patient_id"],
            specialty=parsed["specialty"],
            slot=slots["slots"][0]
        )

        return {
            "status": "SUCCESS",
            "appointment": appointment,
            "insurance": insurance
        }

    # 🔒 ABSOLUTE SAFETY NET
    return {
        "status": "FAILED",
        "reason": "Unhandled intent type"
    }
