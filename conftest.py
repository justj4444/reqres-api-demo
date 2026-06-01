import os
import pytest
import requests
import logging
from dotenv import load_dotenv
from api.reqres_client import ReqresClient

load_dotenv()

# Configure logging to output to both console and a file for better traceability of test execution.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("test_execution.log"),
        logging.StreamHandler()
    ]
)

# This fixture sets up a requests session with default headers for API testing.
@pytest.fixture(scope="session")
def client():
    session = requests.Session()
    session.headers.update({
        "Content-Type": "application/json",
        "x-api-key": os.getenv("REQRES_API_KEY") or ""
    })
    yield session
    session.close()

# ReqRes mock API does not persist data between requests, so we do not need to implement setup and teardown for test data. Each test will operate on the API's predefined data or create new data as needed without affecting other tests.
# This fixture provides an instance of the ReqresClient for use in tests.
@pytest.fixture
def reqres_client(client):
    return ReqresClient(client)