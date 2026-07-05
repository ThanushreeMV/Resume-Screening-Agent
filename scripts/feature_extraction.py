import re

# List of skills we want to detect
SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "SQL",
    "MySQL",
    "MongoDB",
    "Git",
    "GitHub",
    "AWS",
    "Flask",
    "FastAPI",
    "Machine Learning",
    "Deep Learning",
    "OpenCV",
    "YOLO",
    "PowerBI",
    "Tableau",
    "React",
    "TypeScript"
]

def extract_name(text):
    """
    Extract the first non-empty line as the candidate's name.
    """
    lines = text.split("\n")

    for line in lines:
        if line.strip():
            return line.strip()

    return "Not Found"


def extract_skills(text):
    """
    Extract matching skills from the resume.
    """
    found_skills = []

    text = text.lower()

    for skill in SKILLS:
        if skill.lower() in text:
            found_skills.append(skill)

    return found_skills