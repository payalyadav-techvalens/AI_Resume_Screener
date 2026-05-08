import chromadb

client = chromadb.PersistentClient(
    path = "chroma_db"
)

# Create/Get collection
collection = client.get_or_create_collection(
    name = "resume_collection"
)