# Deployment Guide

This guide explains how to deploy the SecureRAG-KMU app to the Streamlit Community Cloud.
*Note: Streamlit Community Cloud will not have access to a local Ollama instance on your machine, so you will either need to run with `MOCK_LLM=true` for demonstration, or host Ollama on an accessible remote server.*

## Streamlit Community Cloud Deployment

1. **Push your code to GitHub:**
   Ensure this repository is pushed to a public or private GitHub repository.

2. **Sign up / Log in:**
   Go to [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.

3. **Deploy a new app:**
   - Click **"New app"**.
   - Select the repository, branch (e.g., `main` or `feat/mvp-implementation`), and set the main file path to `app.py`.

4. **Configure Environment Variables (Secrets):**
   - Before clicking deploy, click on **"Advanced settings"**.
   - In the "Secrets" box, add your environment variables.
   - To run in mock mode (bypassing Ollama), add:
     ```toml
     MOCK_LLM = "true"
     USE_MOCK_MODEL = "true"
     MOCK_DATA = "true"
     ```
   - If using a real remote Ollama instance, provide any necessary connection URIs your system might require in the future, and leave `MOCK_LLM` empty or `"false"`.

5. **Deploy:**
   Click **"Deploy!"**. Streamlit will install the dependencies from `requirements.txt` and launch your app.

## Required Environment Variables Reference

| Variable | Description |
|---|---|
| `MOCK_LLM` | Set to `true` to use canned responses instead of querying a real Ollama API. Useful for testing or when local Ollama isn't available. |
| `USE_MOCK_MODEL` | Set to `true` to force mock model usage (aliased/used in some testing frameworks). |
| `MOCK_DATA` | Set to `true` to indicate the system is running with mock/demo data configurations. |
