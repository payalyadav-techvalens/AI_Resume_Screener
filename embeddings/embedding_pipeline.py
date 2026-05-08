from embeddings.embedding_model import embedding_model

def generate_embeddings(chunks):
    embeddings = embedding_model.encode(chunks)
    return embeddings