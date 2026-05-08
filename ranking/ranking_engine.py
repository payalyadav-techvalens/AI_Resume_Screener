from ranking.skill_extractor import calculate_skill_match
from ranking.experience_extractor import calculate_experience_match


def convert_distance_to_similarity(distance):
    similarity = 1 - distance
    return max(similarity, 0)


def rank_candidates(results, jd_text):
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    ranked_candidates = []

    for i in range(len(documents)):
        resume_chunk = documents[i]
        metadata = metadatas[i]
        distance = distances[i]

        semantic_score = convert_distance_to_similarity(distance)

        skill_score, jd_skills, resume_skills, matched_skills = calculate_skill_match(
            jd_text,
            resume_chunk
        )

        experience_score, jd_years, resume_years = calculate_experience_match(
            jd_text,
            resume_chunk
        )

        final_score = (
            0.50 * semantic_score +
            0.30 * skill_score +
            0.20 * experience_score
        )

        ranked_candidates.append({
            "candidate_rank": i + 1,
            "final_score": round(final_score * 100, 2),
            "semantic_score": round(semantic_score * 100, 2),
            "skill_score": round(skill_score * 100, 2),
            "experience_score": round(experience_score * 100, 2),
            "jd_skills": jd_skills,
            "resume_skills": resume_skills,
            "matched_skills": matched_skills,
            "jd_years": jd_years,
            "resume_years": resume_years,
            "matched_chunk": resume_chunk,
            "metadata": metadata
        })

    ranked_candidates = sorted(
        ranked_candidates,
        key=lambda x: x["final_score"],
        reverse=True
    )

    return ranked_candidates
