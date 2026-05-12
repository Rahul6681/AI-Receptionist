from __future__ import annotations

from collections import defaultdict


DOCTOR_DIRECTORY = [
    {
        "department": "General Physician",
        "doctor_name": "Dr. Ananya Mehta",
        "specialization": "Fever, cold, weakness, stomach pain, basic health concerns",
        "slots": ["09:00 AM", "11:30 AM", "04:00 PM"],
    },
    {
        "department": "Cardiologist",
        "doctor_name": "Dr. Rohan Kapoor",
        "specialization": "Chest pain, high blood pressure, heartbeat issues",
        "slots": ["10:00 AM", "01:00 PM", "05:30 PM"],
    },
    {
        "department": "Dentist",
        "doctor_name": "Dr. Simran Gill",
        "specialization": "Tooth pain, gum swelling, mouth infection",
        "slots": ["09:30 AM", "12:30 PM", "03:30 PM"],
    },
    {
        "department": "Dermatologist",
        "doctor_name": "Dr. Neha Verma",
        "specialization": "Skin allergy, itching, rashes, acne",
        "slots": ["10:30 AM", "02:00 PM", "06:00 PM"],
    },
    {
        "department": "Orthopedic",
        "doctor_name": "Dr. Vivek Sharma",
        "specialization": "Bone pain, joint pain, fractures, back pain",
        "slots": ["08:30 AM", "12:00 PM", "05:00 PM"],
    },
    {
        "department": "ENT Specialist",
        "doctor_name": "Dr. Kavya Iyer",
        "specialization": "Ear pain, throat infection, sinus issues",
        "slots": ["09:45 AM", "01:45 PM", "04:45 PM"],
    },
]

EMERGENCY_KEYWORDS = {
    "chest pain",
    "difficulty breathing",
    "breathing problem",
    "unconscious",
    "stroke",
    "severe bleeding",
    "heart attack",
    "seizure",
    "emergency",
}

DEPARTMENT_KEYWORDS = {
    "Cardiologist": {"chest pain", "bp", "blood pressure", "heart", "palpitations", "heartbeat"},
    "Dentist": {"tooth", "teeth", "gum", "mouth pain", "cavity", "dental"},
    "Dermatologist": {"skin", "rash", "itching", "acne", "allergy", "eczema"},
    "Orthopedic": {"bone", "joint", "knee", "back pain", "fracture", "shoulder", "leg pain"},
    "ENT Specialist": {"ear", "nose", "throat", "tonsil", "sinus", "hearing"},
}

FAQ_RESPONSES = {
    "timing": "Our outpatient desk is open from 8:00 AM to 8:00 PM every day.",
    "location": "The hospital reception is near the main entrance and emergency care is open 24/7.",
    "emergency": "If the symptoms are serious, visit the hospital immediately or call emergency services.",
    "payment": "We support cash, card, and most insurance-assisted billing at the front desk.",
    "appointment": "Please share your symptoms first and I will guide you to the right doctor before booking.",
    "insurance": "Please carry your insurance card or policy details. The front desk will help you with verification.",
}


def _find_doctor(department: str) -> dict:
    return next(
        doctor
        for doctor in DOCTOR_DIRECTORY
        if doctor["department"].lower() == department.lower()
    )


def _match_department(symptoms: str) -> str:
    normalized = symptoms.lower()
    department_scores = defaultdict(int)
    for department, keywords in DEPARTMENT_KEYWORDS.items():
        for keyword in keywords:
            if keyword in normalized:
                department_scores[department] += len(keyword.split()) + 1
    if department_scores:
        best_department, best_score = max(department_scores.items(), key=lambda item: item[1])
        if best_score >= 2:
            return best_department
    return "General Physician"


def _get_faq_answer(symptoms: str) -> str:
    normalized = symptoms.lower()
    for keyword, response in FAQ_RESPONSES.items():
        if keyword in normalized:
            return response
    return ""


def analyze_symptoms(patient_name: str, symptoms: str) -> dict:
    normalized = symptoms.lower()
    faq_answer = _get_faq_answer(symptoms)
    cleaned_name = patient_name or "Patient"

    if faq_answer:
        general_doctor = _find_doctor("General Physician")
        return {
            "patient_name": cleaned_name,
            "urgency": "normal",
            "department": general_doctor["department"],
            "doctor_name": general_doctor["doctor_name"],
            "available_slots": general_doctor["slots"],
            "advice": faq_answer,
            "summary": "I can help with your question and also guide you to the right doctor if you share your symptoms.",
            "is_emergency": False,
        }

    is_emergency = any(keyword in normalized for keyword in EMERGENCY_KEYWORDS)
    department = _match_department(symptoms)
    doctor = _find_doctor(department)
    vague_input = len(normalized.split()) < 2 or normalized.strip() in {"pain", "fever", "help", "sick"}

    if is_emergency:
        advice = "Please visit the hospital immediately. These symptoms may need urgent medical attention."
        urgency = "high"
        summary = (
            f"{cleaned_name}, your symptoms sound urgent. "
            f"For follow-up care, you may consult {doctor['doctor_name']} from {doctor['department']}."
        )
    elif vague_input:
        doctor = _find_doctor("General Physician")
        advice = (
            "Please tell me a little more, such as where it hurts, how long you have had it, "
            "or whether you also have fever, swelling, cough, rash, tooth pain, or chest discomfort."
        )
        urgency = "normal"
        summary = (
            f"{cleaned_name}, I need a bit more detail before I can guide you accurately. "
            f"You may start with {doctor['doctor_name']} for an initial consultation."
        )
    else:
        advice = (
            f"You should consult {doctor['doctor_name']} in {doctor['department']}. "
            "If the problem becomes severe, please visit the hospital without delay."
        )
        urgency = "normal"
        summary = (
            f"Based on the symptoms shared, I recommend {doctor['doctor_name']} from {doctor['department']}."
        )

    return {
        "patient_name": cleaned_name,
        "urgency": urgency,
        "department": doctor["department"],
        "doctor_name": doctor["doctor_name"],
        "available_slots": doctor["slots"],
        "advice": advice,
        "summary": summary,
        "is_emergency": is_emergency,
    }
