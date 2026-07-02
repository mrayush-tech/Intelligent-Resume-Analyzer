import re

def parse_resume(file_path):
    with open(file_path, "r") as file:
        text = file.read()

    name = re.search(r"Name:\s*(.*)", text)
    email = re.search(r"Email:\s*(.*)", text)
    phone = re.search(r"Phone:\s*(.*)", text)
    experience = re.search(r"Experience:\s*(\d+)", text)
    education = re.search(r"Education:\s*(.*)", text)

    skills = []
    if "Skills:" in text:
        skill_section = text.split("Skills:")[1].split("Experience:")[0]
        skills = [s.strip() for s in skill_section.split("\n") if s.strip()]

    return {
        "name": name.group(1) if name else "",
        "email": email.group(1) if email else "",
        "phone": phone.group(1) if phone else "",
        "skills": skills,
        "experience": int(experience.group(1)) if experience else 0,
        "education": education.group(1) if education else ""
    }