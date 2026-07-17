
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from app.rag.vectorstore import get_vectorstore

PERSIST_DIR = "./db/chroma_db"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

embedding_model = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

def similarity_score_retriever(query,chunking_strategy: str | None = None):
    #=== METHOD 1: Similarity with Score Threshold ===
    db = get_vectorstore(chunking_strategy)

    # Build search kwargs; rely on collection selection (via get_vectorstore)
    search_kwargs = {"k": 4, "score_threshold": 0.3}

    retriever = db.as_retriever(
        search_type="similarity_score_threshold",
        search_kwargs=search_kwargs,
    )

    docs = retriever.invoke(query)

    # Fallback: if no docs found due to strict threshold, return top-k similarity results
    if not docs:
        print("No docs found with threshold 0.3 — falling back to top-k similarity search")
        try:
            return db.similarity_search(query, k=4)
        except Exception:
            return []

    return docs

def mmr_retrieval(query,k=4, lambda_param=0.5, chunking_strategy: str | None = None):
    # "== METHOD 2: Maximum Marginal Relevance ==="
    db = get_vectorstore(chunking_strategy)

    search_kwargs = {"k": k, "lambda_mult": lambda_param}

    retriever = db.as_retriever(
        search_type="mmr",
        search_kwargs=search_kwargs,
    )
    docs = retriever.invoke(query)
    return docs