import json
from pathlib import Path
import pytest

from config.settings import BASE_URL, HEADERS, TIMEOUT
from utils.api_client import APIClient
from utils.auth_helper import create_token

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BOOKING_DATA_FILE = PROJECT_ROOT / "test_data" / "booking_data.json"


@pytest.fixture(scope="session")
def api_client():
    client = APIClient(BASE_URL, timeout=TIMEOUT, headers=HEADERS)
    yield client
    client.close()


@pytest.fixture

def booking_payload():
    with BOOKING_DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


@pytest.fixture(scope="session")
def auth_token(api_client):
    # Restful Booker public demo credentials.
    return create_token(api_client, "admin", "password123")


@pytest.fixture

def auth_headers(auth_token):
    return {"Cookie": f"token={auth_token}"}
