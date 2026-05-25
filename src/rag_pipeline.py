import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

# Use in-memory ChromaDB for tests/MVP
client = chromadb.Client()
embedding_function = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def ingest_documents(texts: list[str], collection_name: str = "kmu_docs") -> int:
    """
    Ingests text documents, chunks them, and stores in ChromaDB.
    Returns the number of chunks added.
    """
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)

    # Generate chunks
    chunks = []
    for text in texts:
        chunks.extend(splitter.split_text(text))

    if not chunks:
        return 0

    # Get or create collection
    collection = client.get_or_create_collection(name=collection_name)

    # Generate embeddings
    embeddings = embedding_function.embed_documents(chunks)

    # Create IDs
    # Simplistic ID generation for MVP based on existing counts
    existing_count = collection.count()
    ids = [f"doc_{i+existing_count}" for i in range(len(chunks))]

    # Add to collection
    collection.add(
        embeddings=embeddings,
        documents=chunks,
        ids=ids
    )

    return len(chunks)

def query(question: str, collection_name: str = "kmu_docs", top_k: int = 3) -> list[dict]:
    """
    Queries the collection and returns the top_k chunks.
    """
    try:
        collection = client.get_collection(name=collection_name)
    except Exception:
        # Collection might not exist yet
        return []

    question_embedding = embedding_function.embed_query(question)

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(top_k, collection.count()) if collection.count() > 0 else 0
    )

    if not results or not results['documents'] or len(results['documents']) == 0:
        return []

    # Return list of dicts with text
    return [{"text": doc} for doc in results['documents'][0]]
