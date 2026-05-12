import os
import sqlite3
import tempfile
from pathlib import Path


SCHEMA = """
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT NOT NULL,
    age INTEGER,
    phone TEXT NOT NULL,
    symptoms TEXT NOT NULL,
    department TEXT NOT NULL,
    doctor_name TEXT NOT NULL,
    appointment_date TEXT NOT NULL,
    slot TEXT NOT NULL,
    notes TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS chat_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    symptoms TEXT NOT NULL,
    suggested_department TEXT NOT NULL,
    suggested_doctor TEXT NOT NULL,
    urgency TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""


def ensure_instance_folder(database_path: str) -> None:
    Path(database_path).parent.mkdir(parents=True, exist_ok=True)


def _candidate_database_paths(preferred_path: str) -> list[str]:
    candidates = [preferred_path]

    local_appdata = os.getenv("LOCALAPPDATA")
    if local_appdata:
        candidates.append(
            str(Path(local_appdata) / "AIHospitalReceptionist" / "hospital_receptionist.db")
        )

    candidates.append(
        str(Path(tempfile.gettempdir()) / "AIHospitalReceptionist" / "hospital_receptionist.db")
    )

    unique_candidates = []
    for candidate in candidates:
        if candidate not in unique_candidates:
            unique_candidates.append(candidate)
    return unique_candidates


def get_connection(database_path: str) -> sqlite3.Connection:
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection


def init_db(database_path: str) -> None:
    with get_connection(database_path) as connection:
        connection.executescript(SCHEMA)
        connection.commit()


def initialize_database_with_fallback(preferred_path: str) -> str:
    last_error = None

    for candidate in _candidate_database_paths(preferred_path):
        try:
            ensure_instance_folder(candidate)
            init_db(candidate)
            return candidate
        except (OSError, sqlite3.Error) as exc:
            last_error = exc

    raise RuntimeError(f"Unable to initialize SQLite database. Last error: {last_error}")


def save_chat_log(database_path: str, patient_name: str, symptoms: str, recommendation: dict) -> None:
    with get_connection(database_path) as connection:
        connection.execute(
            """
            INSERT INTO chat_logs (
                patient_name,
                symptoms,
                suggested_department,
                suggested_doctor,
                urgency
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (
                patient_name,
                symptoms,
                recommendation["department"],
                recommendation["doctor_name"],
                recommendation["urgency"],
            ),
        )
        connection.commit()


def create_appointment(database_path: str, payload: dict) -> int:
    with get_connection(database_path) as connection:
        cursor = connection.execute(
            """
            INSERT INTO appointments (
                patient_name,
                age,
                phone,
                symptoms,
                department,
                doctor_name,
                appointment_date,
                slot,
                notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                payload["patient_name"],
                payload.get("age"),
                payload["phone"],
                payload["symptoms"],
                payload["department"],
                payload["doctor_name"],
                payload["appointment_date"],
                payload["slot"],
                payload.get("notes", ""),
            ),
        )
        connection.commit()
        return int(cursor.lastrowid)


def list_appointments(database_path: str, limit: int = 10) -> list[dict]:
    with get_connection(database_path) as connection:
        rows = connection.execute(
            """
            SELECT
                id,
                patient_name,
                phone,
                department,
                doctor_name,
                appointment_date,
                slot,
                created_at
            FROM appointments
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [dict(row) for row in rows]
