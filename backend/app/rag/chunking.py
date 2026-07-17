from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_experimental.text_splitter import SemanticChunker

# Recursive chuncking
def recursive_chunking(doc, chunk_size=500, chunk_overlap=100):
    recursive_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = recursive_splitter.split_documents(doc)
    for chunk in chunks:
        chunk.metadata["chunk_type"] = "recursive"
    return chunks


# Semantic chuncking
def semantic_chunking(doc, embeddings, threshold=80):
    splitter = SemanticChunker(
        embeddings=embeddings,
        breakpoint_threshold_type= "percentile",
        breakpoint_threshold_amount=threshold
    )
    chunks = splitter.split_documents(doc)
    for chunk in chunks:
        chunk.metadata["chunk_type"] = "semantic"

    return chunks

# Hierarchical Chunking
def hierarchical_chunking(doc):
    parent_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    parent_chunks = parent_splitter.split_documents(doc)
    child_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = []
    for i, parent_chunk in enumerate(parent_chunks):
        parent_chunk.metadata["parent_id"] = f"parent_{i}"
        child_chunks = child_splitter.split_documents([parent_chunk])
        for j, chunk in enumerate(child_chunks):
            chunk.metadata["child_id"] = j
            chunk.metadata["chunk_type"] = "hierarchical"
            chunk.metadata["parent_id"] = f"parent_{i}"
        chunks.extend(child_chunks)
    return chunks