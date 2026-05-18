# Automated Resume Screening Tool

An AI/NLP-based Python project that automates resume screening using TF-IDF vectorization, cosine similarity, and skill matching techniques.

This project simulates how Applicant Tracking Systems (ATS) help HR teams shortlist candidates based on job requirements and resume content.

---
## Project Overview

Recruiters and HR teams often receive hundreds of resumes for a single job role. Manually screening resumes is time-consuming and inefficient.

This project automates the resume screening process by:
- Extracting resume text
- Matching resumes with job descriptions
- Calculating similarity scores
- Ranking candidates
- Generating shortlist reports

The system uses Natural Language Processing (NLP) techniques such as:
- TF-IDF Vectorization
- Cosine Similarity
- Keyword Matching
- Skill-based Scoring

---
## Features

- Resume text processing
- Job description matching
- TF-IDF vectorization
- Cosine similarity scoring
- Skill extraction and matching
- Resume ranking system
- Automated shortlisting
- CSV report generation
- Beginner-friendly implementation

---
## Tech Stack

- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity
- Regex
- CSV
- VS Code
- Git & GitHub

---

## Folder Structure

```bash
Automated-Resume-Screening-Tool/
│
├── resumes/
├── data/
├── outputs/
├── images/
├── docs/
├── src/
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

---
## Sample Output

The system generates:
- Resume ranking reports
- Similarity scores
- Skill matching scores
- Shortlisted candidate reports

Example:
- resume1.txt → Shortlisted
- resume3.txt → Shortlisted
- resume2.txt → Rejected

---
## Project Screenshots

### Project Structure
![Project Structure](images/setup/resume_screening_project_structure.png)

### Terminal Output
![Terminal Output](images/terminal/resume_screening_terminal_output.png)

### Resume Ranking Report
![Resume Ranking](images/reports/resume_ranking_report.png)

### Shortlisted Candidates
![Shortlisted Candidates](images/reports/shortlisted_candidates_report.png)

---
## How to Run

### Clone Repository

```bash
git clone <repository-link>
```

### Install Requirements

```bash
pip install -r requirements.txt
```

### Run Project

```bash
python main.py
```

---
## Learning Outcomes

Through this project, I learned:
- NLP basics
- Resume text processing
- TF-IDF implementation
- Cosine similarity scoring
- Skill-based filtering
- Data analysis using Python
- GitHub project structuring
- Documentation and reporting

---
