# tests/conftest.py
# This file contains shared test setup (e.g. test client, fixtures)

import pytest
from fastapi.testclient import TestClient
from main import app  # Assumes your FastAPI app is defined in main.py

# Create a reusable TestClient instance for all tests
@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c
