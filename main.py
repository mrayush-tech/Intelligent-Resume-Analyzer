from parser import parse_resume
from matcher import calculate_match
from report import generate_report


def main():
    try:
        resume_file = "resumes/resume1.txt"
        job_file = "job_requirements.json"

        # Parse Resume
        resume_data = parse_resume(resume_file)

        # Match Resume with Job Requirements
        match_data = calculate_match(resume_data, job_file)

        # Generate Report
        generate_report(resume_data, match_data)

        print("\n Analysis completed successfully!")
        print(" Report saved as analysis_report.json")

    except FileNotFoundError as e:
        print(" File not found:", e)

    except Exception as e:
        print(" Error:", e)


if __name__ == "__main__":
    main()