from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

PERSIST_DIR = "./db/chroma_db"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

embedding_model = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

def get_vectorstore(collection_name):
    """
    Returns the vectorstore for a specific chunking strategy.
    """
    return Chroma(
        persist_directory=PERSIST_DIR, 
        embedding_function=embedding_model,
        collection_name=collection_name # Point to the specific collection
    )
