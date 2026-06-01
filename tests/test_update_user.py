from utils.helpers import assert_required_fields, assert_status_code, get_json_response
import logging

logger = logging.getLogger(__name__)

# This test verifies that a user can be updated successfully using the Reqres API.
def test_update_user(reqres_client):
    payload = {
        "name": "Jane Doe",
        "job": "Product Manager"
    }
    response = reqres_client.update_user(2, payload)

    assert_status_code(response, 200)
    data = get_json_response(response)
    assert data["name"] == payload["name"]
    assert data["job"] == payload["job"]
    assert "updatedAt" in data
    assert_required_fields(data, ["name", "job", "updatedAt"])

    logger.info("PUT /users/2 response: %s", data)