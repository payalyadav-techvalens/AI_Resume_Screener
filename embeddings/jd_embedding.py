from embeddings.embedding_model import embedding_model


def generate_jd_embedding(jd_text):

    embedding = embedding_model.encode([jd_text])

    return embedding[0]