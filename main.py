import os
import re
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ----------------------------
# REQUIRED SKILLS
# ----------------------------
required_skills = ["python", "sql", "machine learning", "data analysis"]


# ----------------------------
# TEXT CLEANING
# ----------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'\W+', ' ', text)
    return text


# ----------------------------
# LOAD RESUMES
# ----------------------------
def load_resumes(folder):
    resumes = []
    names = []

    for file in os.listdir(folder):
        if file.endswith(".txt"):
            path = os.path.join(folder, file)

            with open(path, "r", encoding="utf-8") as f:
                text = f.read()

            text = clean_text(text)

            resumes.append(text)
            names.append(file)

    return names, resumes


# ----------------------------
# LOAD JOB DESCRIPTION
# ----------------------------
def load_job_description(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    return clean_text(text)


# ----------------------------
# TF-IDF + SIMILARITY
# ----------------------------
def calculate_scores(resumes, job_desc):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([job_desc] + resumes)
    scores = cosine_similarity(vectors[0:1], vectors[1:]).flatten()
    return scores


# ----------------------------
# SKILL SCORE
# ----------------------------
def skill_score(resume):
    score = 0
    for skill in required_skills:
        if skill in resume:
            score += 1
    return score


# ----------------------------
# MAIN FUNCTION
# ----------------------------
def main():
    resume_folder = "resumes"
    job_file = "data/job_description.txt"

    names, resumes = load_resumes(resume_folder)
    job_desc = load_job_description(job_file)

    # Similarity scores
    similarity_scores = calculate_scores(resumes, job_desc)

    # Create DataFrame
    df = pd.DataFrame({
        "Resume": names,
        "Similarity Score": similarity_scores
    })

    # Round similarity
    df["Similarity Score"] = df["Similarity Score"].round(2)

    # Skill score
    df["Skill Score"] = [skill_score(r) for r in resumes]

    # Final score
    df["Final Score"] = df["Similarity Score"] + (df["Skill Score"] * 0.1)

    # Ranking
    df = df.sort_values(by="Final Score", ascending=False)
    df["Rank"] = range(1, len(df) + 1)

    # Shortlisting
    df["Status"] = df["Final Score"].apply(
        lambda x: "Shortlisted" if x > 0.3 else "Rejected"
    )

    # Save full results
    df.to_csv("outputs/all_results.csv", index=False)

    # Save shortlisted candidates
    shortlisted_df = df[df["Status"] == "Shortlisted"]
    shortlisted_df.to_csv("outputs/shortlisted.csv", index=False)

    # Print top candidates
    print("\n--- TOP CANDIDATES ---\n")
    print(shortlisted_df)


# ----------------------------
# RUN PROGRAM
# ----------------------------
if __name__ == "__main__":
    main()