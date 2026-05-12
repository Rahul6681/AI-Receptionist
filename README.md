---
title: AI Hospital Receptionist
emoji: 🏥
colorFrom: teal
colorTo: blue
sdk: docker
app_port: 7860
---

# AI Hospital Receptionist

AI Hospital Receptionist is a full-stack academic project built with Flask, SQLite, HTML, CSS, and JavaScript. It works like a digital hospital front desk that collects symptoms, suggests a doctor, books appointments, and optionally sends booking data to n8n for further automation.

## Features
- Chatbot-style receptionist interface
- Symptom-based doctor suggestion
- Emergency warning for serious symptoms
- Appointment booking form
- SQLite database storage
- REST APIs for chat, doctors, bookings, and health check
- Optional n8n webhook integration

## Project Structure
```text
AI Receptionist/
|-- app.py
|-- config.py
|-- requirements.txt
|-- hospital_receptionist/
|   |-- __init__.py
|   |-- database.py
|   |-- routes.py
|   `-- services/
|       |-- chat_logic.py
|       `-- n8n.py
|-- templates/
|   `-- index.html
|-- static/
|   |-- css/style.css
|   `-- js/app.js
|-- docs/
|   |-- concept-note.md
|   |-- lean-canvas.md
|   |-- presentation-outline.md
|   `-- submission-summary.md
|-- scripts/
|   `-- generate_presentation.py
`-- workflows/
    `-- n8n-hospital-booking.json
```

## Setup
1. Create a virtual environment:
   `py -m venv .venv`
2. Activate it:
   `.\.venv\Scripts\Activate.ps1`
3. Install dependencies:
   `py -m pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and update values if needed.
5. Start the app:
   `py app.py`
6. Open:
   `http://127.0.0.1:5000`

## Hugging Face Spaces Deployment
This project is prepared for a Hugging Face Docker Space.

1. Create a new Space on Hugging Face.
2. Choose `Docker` as the SDK.
3. Upload all project files from this folder.
4. The Space will build automatically and run the Flask app on port `7860`.

After deployment, your public app URL will look like:
`https://<your-space-name>.hf.space`

## API Endpoints
- `GET /api/health`
- `GET /api/doctors`
- `GET /api/bookings`
- `POST /api/chat`
- `POST /api/book`

## n8n Integration
If you want the project to work with n8n:
1. Import `workflows/n8n-hospital-booking.json` into n8n.
2. Activate the webhook.
3. Paste the webhook URL into `N8N_WEBHOOK_URL` in your `.env`.
4. New bookings will still save in SQLite and will also be pushed to n8n.

## PowerPoint Presentation
After installing dependencies, generate the PowerPoint with:

```powershell
py scripts/generate_presentation.py
```

The file will be created at `docs/AI_Hospital_Receptionist_Presentation.pptx`.

## Notes
- The current AI logic is rule-based and beginner-friendly.
- You can later replace the symptom engine with OpenAI or another LLM API.
- This project is suitable for demos, viva, and mini-project submissions.
