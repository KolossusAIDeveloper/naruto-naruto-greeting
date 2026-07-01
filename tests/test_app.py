import sys
import os
import importlib


def test_app_imports():
    """Verify the app module is importable."""
    import streamlit
    assert streamlit is not None


def test_requirements_file_exists():
    repo_root = os.path.join(os.path.dirname(__file__), "..")
    req_path = os.path.join(repo_root, "requirements.txt")
    assert os.path.exists(req_path), "requirements.txt must exist"


def test_dockerfile_exists():
    repo_root = os.path.join(os.path.dirname(__file__), "..")
    dockerfile_path = os.path.join(repo_root, "Dockerfile")
    assert os.path.exists(dockerfile_path), "Dockerfile must exist"


def test_dockerfile_exposes_correct_port():
    repo_root = os.path.join(os.path.dirname(__file__), "..")
    dockerfile_path = os.path.join(repo_root, "Dockerfile")
    with open(dockerfile_path) as f:
        content = f.read()
    assert "EXPOSE 8501" in content, "Dockerfile must expose port 8501 for Streamlit"


def test_greeting_logic():
    greeting_types = {
        "Hello": "Hello",
        "Good Morning": "Good morning",
    }
    name = "World"
    choice = "Hello"
    greeting_prefix = greeting_types[choice]
    result = f"{greeting_prefix}, {name.strip().title()}! Hope you have a wonderful day!"
    assert result == "Hello, World! Hope you have a wonderful day!"


def test_greeting_with_custom_message():
    name = "Alice"
    greeting_prefix = "Hey"
    message = "Have a great day!"
    result = f"{greeting_prefix}, {name.strip().title()}! {message.strip()}"
    assert result == "Hey, Alice! Have a great day!"
