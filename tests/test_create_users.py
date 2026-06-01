from test_data.users import USERS
from utils.helpers import assert_required_fields, assert_status_code, get_json_response
import pytest
import logging

logger = logging.getLogger(__name__)

# This test verifies that a user can be created successfully using the Reqres API.
@pytest.mark.parametrize("user", USERS, ids=[user["name"] for user in USERS])
def test_create_user(reqres_client, user):
    
    response = reqres_client.create_user(user)

    assert_status_code(response, 201)
    data = get_json_response(response)
    assert data["name"] == user["name"]
    assert data["job"] == user["job"]
    assert "id" in data
    assert "createdAt" in data
    assert_required_fields(data, ["name", "job", "id", "createdAt"])

    logger.info("User creation response: %s", data)
