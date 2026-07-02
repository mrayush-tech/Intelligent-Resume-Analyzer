import json

def calculate_match(resume_data, job_file):
    with open(job_file, "r") as file:
        job = json.load(file)

    required_skills = job["required_skills"]
    matched_skills = [
        skill for skill in resume_data["skills"]
        if skill in required_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_data["skills"]
    ]

    # Skills Score (70 Marks)
    skill_score = (len(matched_skills) / len(required_skills)) * 70

    # Experience Score (20 Marks)
    experience_score = 20 if resume_data["experience"] >= job["minimum_experience"] else 0

    # Education Score (10 Marks)
    education_score = (
        10 if resume_data["education"].lower() == job["education"].lower() else 0
    )

    total_score = round(skill_score + experience_score + education_score)

    # Recommendation
    if total_score >= 90:
        recommendation = "Strong Hire"
    elif total_score >= 75:
        recommendation = "Hire"
    elif total_score >= 60:
        recommendation = "Consider"
    else:
        recommendation = "Reject"

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_score": total_score,
        "recommendation": recommendation
    }