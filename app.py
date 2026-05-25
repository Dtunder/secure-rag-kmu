import streamlit as st
import tempfile
import os
from PyPDF2 import PdfReader
from dotenv import load_dotenv

from src.rag_pipeline import ingest_documents, query
from src.llm_interface import generate_answer

# Load environment variables
load_dotenv()

st.set_page_config(page_title="SecureRAG-KMU", page_icon="🔒")
st.title("SecureRAG-KMU: 100% Local Document Chat")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar for PDF upload
with st.sidebar:
    st.header("Document Upload")
    uploaded_files = st.file_uploader("Upload PDF documents", type="pdf", accept_multiple_files=True)

    if st.button("Ingest Documents"):
        if uploaded_files:
            with st.spinner("Processing..."):
                texts = []
                for file in uploaded_files:
                    reader = PdfReader(file)
                    text = ""
                    for page in reader.pages:
                        text += page.extract_text() + "\n"
                    texts.append(text)

                num_chunks = ingest_documents(texts)
                st.success(f"Successfully ingested {len(uploaded_files)} documents into {num_chunks} chunks.")
        else:
            st.warning("Please upload at least one PDF file.")

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "citations" in message and message["citations"]:
            with st.expander("Sources"):
                for citation in message["citations"]:
                    st.caption(citation)

# React to user input
if prompt := st.chat_input("Ask a question about your documents..."):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Process query
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            results = query(prompt)
            context_chunks = [res["text"] for res in results]

            response = generate_answer(prompt, context_chunks)
            st.markdown(response)

            if context_chunks:
                with st.expander("Sources"):
                    for chunk in context_chunks:
                        st.caption(chunk)

    # Add assistant response to chat history
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "citations": context_chunks
    })
