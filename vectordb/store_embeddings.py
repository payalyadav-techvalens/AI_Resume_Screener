from vectordb.chroma_client import collection

def store_embeddings(chunks, embeddings, file_name):
    ids = []
    metadatas = []

    for i, chunk in enumerate(chunks):

        ids.append(f"{file_name}_chunk_{i}")

        metadatas.append({
            "source_file": file_name,
            "chunk_id": i
        })

    collection.add(
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas,
        ids=ids
    )
