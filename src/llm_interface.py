import os
import requests
import json

def generate_answer(question: str, context_chunks: list[str]) -> str:
    """
    Generates an answer using either a mock LLM or the real Ollama API.
    """
    # MOCK_LLM=true bypasses all Ollama calls
    if os.environ.get("MOCK_LLM", "").lower() == "true":
        return "Canned answer for testing: The secret KMU document says the torque is 42 Nm."

    context_str = "\n".join(context_chunks)
    prompt = f"Context information is below.\n---------------------\n{context_str}\n---------------------\nGiven the context information and not prior knowledge, answer the query.\nQuery: {question}\nAnswer: "

    # Call real Ollama API
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            },
            timeout=30
        )
        response.raise_for_status()
        return response.json().get("response", "")
    except Exception as e:
        return f"Error connecting to Ollama: {str(e)}"
