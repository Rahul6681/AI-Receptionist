# Concept Note

## Project Title
AI-Powered Hospital Receptionist System

## Introduction
Hospitals often face long reception queues, repeated patient questions, and delays in guiding people to the right department. Many patients do not know which doctor to consult, and this causes confusion, wasted time, and pressure on front-desk staff.

## Problem Statement
- Long waiting lines at the hospital reception.
- Patients are unsure which department or doctor to visit.
- Manual appointment booking takes time.
- Common questions overload the reception desk.

## Proposed Solution
This project builds an AI-based hospital receptionist web application that acts like a smart digital front desk. It interacts with patients, collects their symptoms, suggests the appropriate doctor, answers basic hospital questions, and books appointments instantly.

## Objectives
- Reduce patient waiting time.
- Improve initial guidance and doctor selection.
- Digitize appointment booking.
- Provide 24/7 support for common hospital queries.

## Key Features
- Chat-based receptionist interface
- Symptom-based doctor suggestion
- Emergency symptom alert
- Appointment booking form
- SQLite database for storing appointments
- REST API backend using Flask
- Optional n8n webhook integration for automation

## Technology Stack
- Frontend: HTML, CSS, JavaScript
- Backend: Python Flask
- Database: SQLite
- Automation: n8n webhook integration

## Innovation / AI Component
The AI part of the project uses symptom classification logic to recommend a suitable department and doctor. It also detects emergency-related symptoms and advises the patient to visit the hospital immediately. The design is modular so OpenAI or other LLM APIs can be added later.

## Benefits
- Saves staff time
- Faster patient guidance
- Supports 24/7 digital assistance
- Beginner-friendly and low-cost deployment
- Useful for small hospitals and clinics

## Expected Outcome
A working hospital receptionist web application that can be demonstrated live and used as an academic mini project, major project prototype, or automation-ready healthcare front desk demo.
