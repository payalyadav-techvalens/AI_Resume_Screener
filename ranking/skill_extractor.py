import re


SKILLS = [
    "python", "java", "sql", "flask", "django", "fastapi",
    "streamlit", "angular", "react", "aws", "azure", "docker",
    "kubernetes", "git", "pandas", "numpy", "scikit-learn",
    "machine learning", "llm", "rag", "langchain", "chromadb",
    "faiss", "postgresql", "mysql", "rest api"
]


def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found_skills.append(skill)

    return list(set(found_skills))


def calculate_skill_match(jd_text, resume_text):
    jd_skills = extract_skills(jd_text)
    resume_skills = extract_skills(resume_text)

    if not jd_skills:
        return 0, jd_skills, resume_skills, []

    matched_skills = list(set(jd_skills) & set(resume_skills))

    score = len(matched_skills) / len(jd_skills)

    return score, jd_skills, resume_skills, matched_skills
