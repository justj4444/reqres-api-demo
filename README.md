# ReqRes API Automation Framework

## Overview

This project is an API automation framework built using Python, Requests, and Pytest.

It validates key ReqRes API user-management operations including retrieving users, creating users, updating users, and deleting users.

The project demonstrates API test automation, reusable client design, pytest fixtures, environment variable handling, logging, and HTML reporting.


## Tech Stack

- Python
- Requests
- Pytest
- Pytest-HTML
- Python-dotenv


## Project Structure

api/              → API client methods  
tests/            → Automated API test cases  
test_data/        → Test data used by API tests  
utils/            → Helper methods  
conftest.py       → Fixtures, session setup, logging configuration  
pytest.ini        → Pytest configuration  
reports/          → Generated HTML test reports  


## How to Run

1. Install dependencies:
pip install -r requirements.txt

2. Create a .env file in the project root:
REQRES_API_KEY=your_api_key_here

3. Run tests:
pytest

4. View report:
Open: reports/report.html in your browser


## Test Coverage

- GET users
- CREATE user
- UPDATE user
- DELETE user
- Status code validation
- Response body validation
- API key authentication handling


## Key Features

- Reusable API client
- Pytest fixtures for authenticated session setup
- Data-driven user creation tests
- Logging to console and log file
- HTML reporting with pytest-html


## Reporting

Test execution reports are generated using pytest-html and stored in the reports/ folder.


## Author

Jason Usswald  
Software Test Analyst transitioning into Automation Testing