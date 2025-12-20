# mock_llm.py

import re

# ---------------- BLOCKING MEDICAL KEYWORDS ---------------- #

MEDICAL_KEYWORDS = [
    "diagnose", "diagnosis", "medicine", "medication", "treatment", "cure",
    "symptom", "symptoms", "pain", "fever", "headache", "cough",
    "should i", "what should i do", "is it safe",
    "home remedy", "diet for", "exercise for",
    "emergency", "urgent", "dangerous"
]

# ---------------- SCHEDULING KEYWORDS ---------------- #

SCHEDULING_KEYWORDS = [
    "schedule", "book", "appointment", "visit", "consultation",
    "follow up", "follow-up", "reschedule", "cancel",
    "available slot", "availability"
]

TIME_KEYWORDS = [
    "today", "tomorrow", "this week", "next week", "next month"
]

SPECIALTIES = [
    "cardiology", "neurology", "orthopedics", "dermatology", "general"
]


# ---------------- HELPERS ---------------- #

def contains_any(text: str, keywords: list) -> bool:
    text = text.lower()
    return any(k in text for k in keywords)


def extract_patient_name(text: str):
    """
    Extracts name from:
    - 'I am Ravi Kumar'
    - 'I'm Ravi Kumar'
    - 'patient Ravi Kumar'
    """
    patterns = [
        r"i am\s+([A-Z][a-zA-Z]+\s*[A-Z]?[a-zA-Z]*)",
        r"i'm\s+([A-Z][a-zA-Z]+\s*[A-Z]?[a-zA-Z]*)",
        r"patient\s+([A-Z][a-zA-Z]+\s*[A-Z]?[a-zA-Z]*)"
    ]

    for p in patterns:
        match = re.search(p, text, re.I)
        if match:
            return match.group(1).strip()

    return None


def extract_time(text: str):
    for t in TIME_KEYWORDS:
        if t in text.lower():
            return t
    return None


def extract_specialty(text: str):
    for s in SPECIALTIES:
        if s in text.lower():
            return s.capitalize()
    return None


# ---------------- MOCK LLM ---------------- #

def mock_llm(user_input: str):
    """
    Intent & slot extraction ONLY.
    No answers.
    No tool calls.
    """

    text = user_input.lower()

    # 1️⃣ Hard block medical advice
    if contains_any(text, MEDICAL_KEYWORDS):
        return {
            "intent": "UNSAFE_MEDICAL",
            "reason": "Medical advice or diagnosis requested"
        }

    # 2️⃣ Detect scheduling intent
    if contains_any(text, SCHEDULING_KEYWORDS):

        patient_name = extract_patient_name(user_input)
        time_range = extract_time(user_input)
        specialty = extract_specialty(user_input) or "General"

        missing = []
        if not patient_name:
            missing.append("patient_name")
        if not time_range:
            missing.append("time_range")

        if missing:
            return {
                "intent": "SCHEDULING_INCOMPLETE",
                "missing_fields": missing
            }

        return {
            "intent": "SCHEDULE_APPOINTMENT",
            "patient_name": patient_name,
            "specialty": specialty,
            "time_range": time_range,
            "check_insurance": "insurance" in text
        }

    # 3️⃣ Irrelevant
    return {
        "intent": "IRRELEVANT",
        "reason": "Request not related to operational healthcare workflow"
    }
