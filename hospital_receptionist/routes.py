from flask import Blueprint, current_app, jsonify, render_template, request

from hospital_receptionist.database import create_appointment, list_appointments, save_chat_log
from hospital_receptionist.services.chat_logic import DOCTOR_DIRECTORY, analyze_symptoms
from hospital_receptionist.services.n8n import send_booking_to_n8n


main_blueprint = Blueprint("main", __name__)


@main_blueprint.get("/")
def index():
    return render_template(
        "index.html",
        hospital_name=current_app.config["HOSPITAL_NAME"],
        doctors=DOCTOR_DIRECTORY,
    )


@main_blueprint.get("/api/health")
def health_check():
    return jsonify({"status": "ok", "message": "AI Hospital Receptionist is running"})


@main_blueprint.get("/api/doctors")
def get_doctors():
    return jsonify({"doctors": DOCTOR_DIRECTORY})


@main_blueprint.get("/api/bookings")
def get_bookings():
    bookings = list_appointments(current_app.config["DATABASE_PATH"])
    return jsonify({"bookings": bookings})


@main_blueprint.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    patient_name = (payload.get("patient_name") or "").strip()
    symptoms = (payload.get("symptoms") or "").strip()

    if not symptoms:
        return jsonify({"error": "Please enter symptoms so I can suggest a doctor."}), 400

    recommendation = analyze_symptoms(patient_name, symptoms)
    save_chat_log(current_app.config["DATABASE_PATH"], patient_name, symptoms, recommendation)

    return jsonify(recommendation)


@main_blueprint.post("/api/book")
def book():
    payload = request.get_json(silent=True) or {}
    required_fields = [
        "patient_name",
        "phone",
        "symptoms",
        "department",
        "doctor_name",
        "appointment_date",
        "slot",
    ]

    missing_fields = [field for field in required_fields if not str(payload.get(field, "")).strip()]
    if missing_fields:
        return jsonify({"error": f"Missing required fields: {', '.join(missing_fields)}"}), 400

    appointment_id = create_appointment(current_app.config["DATABASE_PATH"], payload)
    n8n_result = send_booking_to_n8n(current_app.config["N8N_WEBHOOK_URL"], payload, appointment_id)

    return jsonify(
        {
            "message": "Appointment booked successfully.",
            "appointment_id": appointment_id,
            "n8n_status": n8n_result,
        }
    )
