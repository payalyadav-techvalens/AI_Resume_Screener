import re


def extract_years_of_experience(text):
    text = text.lower()

    patterns = [
        r"(\d+)\+?\s*years",
        r"(\d+)\+?\s*yrs",
        r"experience\s*[:\-]?\s*(\d+)"
    ]

    years = []

    for pattern in patterns:
        matches = re.findall(pattern, text)
        for match in matches:
            years.append(int(match))

    if years:
        return max(years)

    return 0


def calculate_experience_match(jd_text, resume_text):
    jd_years = extract_years_of_experience(jd_text)
    resume_years = extract_years_of_experience(resume_text)

    if jd_years == 0:
        return 1, jd_years, resume_years

    score = min(resume_years / jd_years, 1)

    return score, jd_years, resume_years
