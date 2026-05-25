# secure-rag-kmu
100% local RAG pipeline (Llama3 + ChromaDB) for German KMUs that cannot send IP to cloud APIs.

## Architecture
- **Embedding:** `sentence-transformers` (`all-MiniLM-L6-v2`) via Langchain
- **Vector Database:** ChromaDB (in-memory for MVP)
- **LLM Engine:** Ollama running Llama 3 (locally)
- **Frontend:** Streamlit
- **Document Processing:** LangChain `RecursiveCharacterTextSplitter` & PyPDF2

## Setup Instructions

1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

2. Run tests:
   ```bash
   MOCK_LLM=true pytest
   ```

3. Run Demo Script:
   ```bash
   MOCK_LLM=true python -m src.main
   ```

4. Launch Streamlit UI:
   ```bash
   MOCK_LLM=true streamlit run app.py
   ```
   *(Note: Set MOCK_LLM=false and ensure Ollama is running locally with llama3 to use the real model).*
