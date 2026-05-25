import os
import pytest
from unittest.mock import patch, MagicMock
from src.llm_interface import generate_answer

def test_mock_llm_enabled(monkeypatch):
    monkeypatch.setenv("MOCK_LLM", "true")

    question = "What is the torque?"
    context = ["The torque is 42 Nm."]

    answer = generate_answer(question, context)
    assert answer == "Canned answer for testing: The secret KMU document says the torque is 42 Nm."

def test_mock_llm_enabled_case_insensitive(monkeypatch):
    monkeypatch.setenv("MOCK_LLM", "TRUE")

    answer = generate_answer("test", [])
    assert answer == "Canned answer for testing: The secret KMU document says the torque is 42 Nm."

@patch("src.llm_interface.requests.post")
def test_real_llm_called(mock_post, monkeypatch):
    # Ensure MOCK_LLM is disabled
    monkeypatch.delenv("MOCK_LLM", raising=False)

    # Setup mock response
    mock_response = MagicMock()
    mock_response.json.return_value = {"response": "This is a real Ollama answer."}
    mock_response.raise_for_status.return_value = None
    mock_post.return_value = mock_response

    question = "Test question"
    context = ["Test context"]

    answer = generate_answer(question, context)

    assert answer == "This is a real Ollama answer."
    mock_post.assert_called_once()

    # Verify prompt formation
    call_args = mock_post.call_args
    assert call_args[1]["json"]["model"] == "llama3"
    assert "Test context" in call_args[1]["json"]["prompt"]
    assert "Test question" in call_args[1]["json"]["prompt"]

@patch("src.llm_interface.requests.post")
def test_real_llm_error_handling(mock_post, monkeypatch):
    monkeypatch.delenv("MOCK_LLM", raising=False)

    import requests
    mock_post.side_effect = requests.exceptions.ConnectionError("Connection refused")

    answer = generate_answer("Test", [])

    assert "Error connecting to Ollama" in answer
    assert "Connection refused" in answer
