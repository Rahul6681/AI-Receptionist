import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "hospital-receptionist-demo-key")
    DATABASE_PATH = os.getenv(
        "DATABASE_PATH",
        str(BASE_DIR / "instance" / "hospital_receptionist.db"),
    )
    N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", "")
    HOSPITAL_NAME = os.getenv("HOSPITAL_NAME", "City Care Hospital")
