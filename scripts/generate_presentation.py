from pathlib import Path

from pptx import Presentation


SLIDES = [
    ("AI-Powered Hospital Receptionist System", ["Full-stack academic project", "AI-based doctor suggestion", "Appointment booking and hospital query support"]),
    ("Problem Statement", ["Long queues in hospitals", "Patients need better guidance", "Manual reception process wastes time"]),
    ("Proposed Solution", ["Digital front desk assistant", "Collects symptoms and suggests doctors", "Books appointments in a few clicks"]),
    ("Objectives", ["Reduce waiting time", "Improve patient support", "Digitize hospital reception tasks"]),
    ("Core Features", ["Chatbot UI", "Symptom input", "Doctor suggestion", "Appointment booking", "FAQ support", "Emergency alert"]),
    ("Technology Stack", ["Frontend: HTML, CSS, JavaScript", "Backend: Flask", "Database: SQLite", "Automation: n8n webhook"]),
    ("System Flow", ["Patient enters symptoms", "AI maps symptoms to department", "Available slots shown", "Appointment stored in database", "n8n can trigger alerts or CRM updates"]),
    ("Architecture", ["Frontend web client", "Flask REST API layer", "Symptom analysis service", "SQLite database", "Optional n8n workflow"]),
    ("Benefits", ["24/7 assistance", "Faster service", "Reduced load on reception desk", "Beginner-friendly deployment"]),
    ("Future Scope", ["Voice input", "Medical history", "SMS reminders", "OpenAI-powered advanced triage"]),
    ("Demo Showcase", ["Reception chat UI", "Booking form", "Doctor directory", "Database-stored appointments"]),
    ("Conclusion", ["Practical healthcare automation project", "Useful for academic demo and prototype deployment"]),
]


def build_presentation(output_path: Path) -> None:
    presentation = Presentation()

    title_slide = presentation.slides.add_slide(presentation.slide_layouts[0])
    title_slide.shapes.title.text = "AI-Powered Hospital Receptionist System"
    title_slide.placeholders[1].text = "Concept, architecture, features, and demo overview"

    for title, bullets in SLIDES[1:]:
        slide = presentation.slides.add_slide(presentation.slide_layouts[1])
        slide.shapes.title.text = title
        text_frame = slide.placeholders[1].text_frame
        text_frame.clear()

        for index, bullet in enumerate(bullets):
            paragraph = text_frame.paragraphs[0] if index == 0 else text_frame.add_paragraph()
            paragraph.text = bullet
            paragraph.level = 0

    presentation.save(output_path)


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[1]
    output = project_root / "docs" / "AI_Hospital_Receptionist_Presentation.pptx"
    build_presentation(output)
    print(f"Presentation created at {output}")
