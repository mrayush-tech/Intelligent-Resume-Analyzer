import json

def generate_report(resume_data, match_data):
    print("\n========== Resume Analysis Report ==========")
    print(f"Candidate Name : {resume_data['name']}")
    print(f"Email          : {resume_data['email']}")
    print(f"Phone          : {resume_data['phone']}")
    print(f"Experience     : {resume_data['experience']} Years")
    print(f"Education      : {resume_data['education']}")

    print("\nMatched Skills:")
    for skill in match_data["matched_skills"]:
        print(f"- {skill}")

    print("\nMissing Skills:")
    for skill in match_data["missing_skills"]:
        print(f"- {skill}")

    print(f"\nMatch Score    : {match_data['match_score']}%")
    print(f"Recommendation : {match_data['recommendation']}")
    print("============================================")

    report = {
        "candidate": resume_data["name"],
        "email": resume_data["email"],
        "phone": resume_data["phone"],
        "experience": resume_data["experience"],
        "education": resume_data["education"],
        "matched_skills": match_data["matched_skills"],
        "missing_skills": match_data["missing_skills"],
        "score": match_data["match_score"],
        "recommendation": match_data["recommendation"]
    }

    with open("analysis_report.json", "w") as file:
        json.dump(report, file, indent=4)