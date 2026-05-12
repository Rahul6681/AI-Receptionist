# Viva Preparation

## 1. What is the objective of this project?
The objective is to build an AI-powered hospital receptionist that helps patients share symptoms, get doctor suggestions, and book appointments online.

## 2. Why is this project useful?
It reduces waiting time, lowers the load on manual reception staff, and improves patient guidance.

## 3. What makes it an AI project?
The project uses symptom analysis logic to classify patient input and recommend the most suitable doctor or department. It also detects emergency-related symptoms.

## 4. Which technologies are used?
- HTML, CSS, JavaScript
- Python Flask
- SQLite
- Optional n8n workflow integration

## 5. How does the system work?
The user enters name and symptoms, the backend processes the text, maps it to a doctor category, shows slots, and stores bookings in the database.

## 6. Why did you use SQLite?
SQLite is lightweight, simple to set up, and suitable for beginner-friendly academic projects.

## 7. What is the role of n8n here?
n8n can receive booking details through a webhook and automate notifications, CRM updates, or follow-up workflows.

## 8. What are the future improvements?
- Voice input
- OpenAI-based advanced conversation
- Email or SMS reminders
- Patient login and medical history
