import chromadb
from chromadb.utils import embedding_functions

def get_chroma_collection():
    client = chromadb.PersistentClient(
        path="data/chroma"
    )

    embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    collection = client.get_or_create_collection(
        name="agentic_ai",
        embedding_function=embedding_function
    )

    return collection
