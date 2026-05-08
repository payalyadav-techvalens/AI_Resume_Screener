from vectordb.chroma_client import collection

def search_similar_resume(query_embedding, top_k=3):
    results = collection.query(
        query_embeddings = [query_embedding.tolist()],
        n_results=top_k)
    
    return results
