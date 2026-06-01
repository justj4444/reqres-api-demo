
# This module contains helper functions for validating API responses.
def assert_required_fields(response_data, required_fields: list[str]) -> None:
    for field in required_fields:
        assert field in response_data, f"Missing required field: {field}"
        
def assert_status_code(response, expected_status_code: int) -> None:
    assert response.status_code == expected_status_code, f"Expected status code {expected_status_code}, got {response.status_code}"
    
def get_json_response(response) -> dict:
    return response.json()