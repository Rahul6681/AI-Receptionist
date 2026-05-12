from __future__ import annotations

import json

import requests


def send_booking_to_n8n(webhook_url: str, payload: dict, appointment_id: int) -> dict:
    if not webhook_url:
        return {
            "enabled": False,
            "message": "n8n webhook not configured. Booking saved locally in SQLite.",
        }

    try:
        response = requests.post(
            webhook_url,
            json={"appointment_id": appointment_id, "booking": payload},
            timeout=5,
        )
        response.raise_for_status()
        return {
            "enabled": True,
            "message": "Booking sent to n8n successfully.",
            "status_code": response.status_code,
        }
    except requests.RequestException as exc:
        return {
            "enabled": True,
            "message": "Booking saved locally, but n8n webhook call failed.",
            "error": str(exc),
            "payload_preview": json.dumps({"appointment_id": appointment_id, "booking": payload}),
        }
