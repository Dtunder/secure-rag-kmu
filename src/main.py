from dotenv import load_dotenv

from .rag_pipeline import ingest_documents, query
from .llm_interface import generate_answer

# Load environment variables
load_dotenv()

def run_demo() -> None:
    print("--- SecureRAG-KMU Demo ---")

    # 3 hardcoded text strings
    docs = [
        "Die Acme Corp GmbH hat ein neues Getriebemodell X-9000 entwickelt. Das maximale Drehmoment beträgt 42 Nm.",
        "Sicherheitsrichtlinie V1.2: Alle Mitarbeiter müssen beim Betreten der Produktionshalle Helme tragen.",
        "Der Umsatz im Quartal 3 stieg um 15% aufgrund der starken Nachfrage nach dem neuen Sensor B-2."
    ]

    print("Indexing documents...")
    num_chunks = ingest_documents(docs)
    print(f"Indexed {num_chunks} chunks.")

    queries = [
        "Wie hoch ist das maximale Drehmoment des X-9000?",
        "Welche Sicherheitsrichtlinien gelten für die Produktionshalle?"
    ]

    for q in queries:
        print(f"\nQuery: {q}")
        results = query(q, top_k=2)
        context_chunks = [res["text"] for res in results]

        answer = generate_answer(q, context_chunks)
        print(f"Answer: {answer}")

if __name__ == "__main__":
    run_demo()
