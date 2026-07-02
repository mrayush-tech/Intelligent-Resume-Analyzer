# Intelligent Resume Analyzer

## 📌 Project Overview

The Intelligent Resume Analyzer is a Python-based application that automates the resume screening process. It extracts candidate information from resumes, compares the candidate's profile with job requirements, calculates a match score, and generates a hiring recommendation along with a detailed analysis report.

---

## 🚀 Features

- Extracts candidate details from resume
- Parses Name, Email, Phone, Skills, Experience, and Education
- Matches candidate skills with job requirements
- Calculates a match score (0–100)
- Generates hiring recommendations
- Saves analysis results in JSON format
- Professional report generation
- Basic error handling for missing files and invalid data

---

## 🛠 Technologies Used

- Python 3
- JSON
- Regular Expressions (Regex)
- File Handling

---

## 📂 Project Structure

```
Intelligent-Resume-Analyzer/
│
├── resumes/
│   └── resume1.txt
├── parser.py
├── matcher.py
├── report.py
├── utils.py
├── main.py
├── job_requirements.json
├── analysis_report.json
└── README.md
```

---

## ▶️ How to Run

1. Clone the repository

```bash
git clone https://github.com/mrayush-tech/Intelligent-Resume-Analyzer.git
```

2. Navigate to the project folder

```bash
cd Intelligent-Resume-Analyzer
```

3. Run the project

```bash
python main.py
```

---

## 📊 Sample Output

```
========== Resume Analysis Report ==========

Candidate Name : Ayush Kumar
Email          : ayush@gmail.com
Phone          : 9876543210
Experience     : 3 Years
Education      : MCA

Matched Skills:
- Python
- SQL
- Machine Learning

Missing Skills:
- Git

Match Score    : 82%

Recommendation : Hire
============================================
```

---

## 📄 Output File

The project automatically generates:

- analysis_report.json

This file contains the complete candidate analysis in JSON format.

---

## 🎯 Future Improvements

- PDF Resume Parsing
- DOCX Resume Support
- ATS Score Calculation
- Multiple Resume Analysis
- AI-Based Skill Matching
- Web Interface using Streamlit or Flask

---

## 👨‍💻 Author

**Ayush Kumar**

GitHub: https://github.com/mrayush-tech

---

## 📜 License

This project is created for educational and learning purposes.
