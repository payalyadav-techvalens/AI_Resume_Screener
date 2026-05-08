# def generate_candidate_summary(candidate):
#     final_score = candidate["final_score"]
#     matched_skills = candidate["matched_skills"]
#     jd_skills = candidate["jd_skills"]
#     resume_skills = candidate["resume_skills"]
#     jd_years = candidate["jd_years"]
#     resume_years = candidate["resume_years"]

#     missing_skills = list(set(jd_skills) - set(resume_skills))

#     if final_score >= 60:
#         recommendation = "Strong Match"
#     elif final_score >= 40:
#         recommendation = "Moderate Match"
#     else:
#         recommendation = "Weak Match"

#     summary = {
#         "recommendation": recommendation,
#         "summary": create_summary_text(
#             final_score,
#             matched_skills,
#             missing_skills,
#             jd_years,
#             resume_years,
#             recommendation
#         ),
#         "strengths": matched_skills,
#         "missing_skills": missing_skills,
#         "experience_gap": max(jd_years - resume_years, 0)
#     }

#     return summary


# def create_summary_text(
#     final_score,
#     matched_skills,
#     missing_skills,
#     jd_years,
#     resume_years,
#     recommendation
# ):
#     matched_skills_text = ", ".join(matched_skills) if matched_skills else "no clear matching skills"
#     missing_skills_text = ", ".join(missing_skills) if missing_skills else "no major missing skills"

#     return (
#         f"This candidate is a {recommendation} with an ATS score of {final_score}%. "
#         f"The candidate matches skills like {matched_skills_text}. "
#         f"Missing or unclear skills are {missing_skills_text}. "
#         f"The JD requires around {jd_years} years of experience and the resume shows around {resume_years} years."
#     )

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_candidate_summary(candidate, jd_text):
    prompt = f"""
You are an AI recruiter assistant.

Evaluate this candidate against the job description.

Job Description:
{jd_text}

Candidate Data:
Final ATS Score: {candidate["final_score"]}%
Semantic Score: {candidate["semantic_score"]}%
Skill Score: {candidate["skill_score"]}%
Experience Score: {candidate["experience_score"]}%
Matched Skills: {candidate["matched_skills"]}
Missing/All JD Skills: {candidate["jd_skills"]}
Resume Skills: {candidate["resume_skills"]}
JD Years: {candidate["jd_years"]}
Resume Years: {candidate["resume_years"]}
Matched Resume Chunk:
{candidate["matched_chunk"]}

Give output in this format:
Recommendation:
Summary:
Strengths:
Missing Skills:
Interview Questions:
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text