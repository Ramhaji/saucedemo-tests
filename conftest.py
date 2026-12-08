import pytest
import requests
import subprocess
import sys
import time

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
        "ignore_https_errors": True,
    }

@pytest.fixture(scope="session")
def api_session():
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    yield session
    session.close()


@pytest.fixture(scope="session", autouse=True)
def start_mock_server():
    """Автоматически запускает локальный FastAPI сервер на время прогона тестов."""
    process = subprocess.Popen(
        [
            sys.executable, "-m", "uvicorn", "mock_server:app",
            "--port", "8089",
            "--no-access-log",
            "--log-level", "critical",
        ]
    )
    time.sleep(1.5)
    yield
    process.terminate()

