import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_core.documents import Document
from langchain_chroma import Chroma
from chromadb import PersistentClient
from app.rag.file_conversion import convert_doc
from app.rag.chunking import (
    recursive_chunking,
    semantic_chunking,
    hierarchical_chuncking,
)

# Ingestion pipeline — load docs/, chunk, embed (local), store in ChromaDB.

load_dotenv()

DOC_PATH = "./data/"
PERSIST_DIR = "./db/chroma_db"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

def load_doc(docs_path=DOC_PATH):
    
    if not os.path.exists(docs_path):
        raise FileNotFoundError(f"Docs path not found: {docs_path}")
    # Ensure there are .txt files present
    txt_files = [f for f in os.listdir(docs_path) if f.lower().endswith('.txt')]
    if not txt_files:
        raise FileNotFoundError(f"No .txt files in {docs_path}. Add the bootcamp material files (e.g. 'aiseason-doc.txt') to this folder.")

    # Validate that at least one expected bootcamp document is present (e.g. 'aiseason' or 'bootcamp' in filename)
    expected_keywords = ("aiseason", "bootcamp")
    if not any(any(kw in fname.lower() for kw in expected_keywords) for fname in txt_files):
        raise FileNotFoundError(
            f"No bootcamp documents found in {docs_path}. Expected files like 'aiseason-doc.txt'. Please add the bootcamp materials to the data folder."
        )

    loader = DirectoryLoader(docs_path, glob="*.txt", loader_cls=TextLoader)
    docs = loader.load()

    if len(docs) == 0:
        raise FileNotFoundError(f"No .txt files could be loaded from {docs_path}")
    
    # Document Pre-processing
    clean_docs = []

    for doc in docs:
        cleaned_text = convert_doc(doc.page_content)

        clean_doc = Document(
            page_content=cleaned_text, # type: ignore
            metadata=doc.metadata
        )

        clean_docs.append(clean_doc)

    return clean_docs


def create_vectorstore(chunks,persist_directory=PERSIST_DIR):
    
    # Initialize embeddings
    embedding_model = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    
    # Create Chroma vector store
    vectorstore = Chroma.from_documents(
        documents= chunks,
        embedding= embedding_model,
        persist_directory=persist_directory,
    )

    return vectorstore

def save_chunks_to_collection(chunks, collection_name, embedding_model, persist_directory=PERSIST_DIR):
    # Chroma.from_documents automatically creates the collection if it doesn't exist
    return Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        collection_name=collection_name,
        persist_directory=persist_directory
    )

def ingest_all_chunks():
    embedding_model = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    
    docs = load_doc()

    recursive_chunks = recursive_chunking(docs)
    semantic_chunks = semantic_chunking(docs, embedding_model)
    hierarchical_chunks = (docs)

    print("Semantic chunks")
    for chunk in semantic_chunks:
        print(len(chunk.page_content))

    print("Recursive chunks")
    for chunk in recursive_chunks:
        print(len(chunk.page_content))

    print("Hierarchical chunks")
    for chunk in hierarchical_chunks:
        print(len(chunk.page_content))

    # Save into SEPARATE collections
    save_chunks_to_collection(recursive_chunks, "recursive", embedding_model)
    save_chunks_to_collection(semantic_chunks, "semantic", embedding_model)
    save_chunks_to_collection(hierarchical_chunks, "hierarchical", embedding_model)


if __name__ == "__main__":
    PERSIST_DIR = "./db/chroma_db"
    EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
        
    embedding_model = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
        
    if os.path.exists(PERSIST_DIR):
        print("Vector store already exists. Loading it instead of re-ingesting.\n")
        vectorstore = Chroma(
            persist_directory=PERSIST_DIR,
            embedding_function=embedding_model,
            collection_metadata={"hnsw:space": "cosine"},
        )
        print(f"Loaded {vectorstore._collection.count()} chunks from {PERSIST_DIR}")
    else:
        ingest_all_chunks()

    client = PersistentClient(path="./db/chroma_db")

    # List all collections
    collections = client.list_collections()
    print(f"Collections found: {[c.name for c in collections]}")

# Check count for each
    for name in ["recursive", "semantic", "hierarchical"]:
        try:
            col = client.get_collection(name)
            print(f"Collection '{name}' count: {col.count()}")
        except Exception as e:
            print(f"Collection '{name}' does not exist or error: {e}")
