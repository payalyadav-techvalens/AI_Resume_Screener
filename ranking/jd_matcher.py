from embeddings.jd_embedding import generate_jd_embedding
from vectordb.search_embeddings import search_similar_resume

def match_jd_with_resumes(jd_text, top_k=5):

    # Step 1: Convert JD to embedding
    jd_embedding = generate_jd_embedding(jd_text)

    # Step 2: Search similar resumes
    results = search_similar_resume(jd_embedding, top_k)

    return results
