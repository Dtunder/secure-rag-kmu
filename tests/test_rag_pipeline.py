import pytest
from src.rag_pipeline import ingest_documents, query

def test_ingest_documents_empty():
    assert ingest_documents([]) == 0

def test_ingest_documents_and_query():
    # Clear the collection if it exists to ensure a clean state
    from src.rag_pipeline import client
    try:
        client.delete_collection("test_docs")
    except:
        pass

    texts = [
        "Python is a high-level, general-purpose programming language. Its design philosophy emphasizes code readability.",
        "A vector database is a database that is used to store and query vectors.",
        "Retrieval-Augmented Generation (RAG) is a technique that combines information retrieval with text generation."
    ]

    num_chunks = ingest_documents(texts, collection_name="test_docs")
    assert num_chunks > 0
    assert num_chunks >= 3

    # Test query
    results = query("What is a vector database?", collection_name="test_docs", top_k=2)
    assert len(results) > 0
    assert len(results) <= 2

    # Make sure we got text back
    assert "text" in results[0]
    assert "vector database" in results[0]["text"].lower()

def test_query_non_existent_collection():
    results = query("test", collection_name="non_existent", top_k=1)
    assert results == []

def test_chunking_size():
    # Long text that should definitely be chunked
    long_text = "A" * 1000

    # Clear the collection
    from src.rag_pipeline import client
    try:
        client.delete_collection("chunk_test")
    except:
        pass

    num_chunks = ingest_documents([long_text], collection_name="chunk_test")
    # 1000 chars with 500 max should be at least 2 chunks
    assert num_chunks >= 2

    # Query to check chunk size
    results = query("A", collection_name="chunk_test", top_k=10)
    for res in results:
        assert len(res["text"]) <= 500
