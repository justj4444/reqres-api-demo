from utils.helpers import assert_required_fields, assert_status_code, get_json_response
import logging

logger = logging.getLogger(__name__)

# This test verifies that a list of users can be retrieved successfully using the Reqres API.
def test_get_users(reqres_client):
    response = reqres_client.get_users(page=2)

    assert_status_code(response, 200)
    data = get_json_response(response)
    assert "data" in data
    assert isinstance(data["data"], list)
    assert len(data["data"]) > 0
    assert_required_fields(data, ["page", "per_page", "total", "total_pages", "data"])

    logger.info("GET /users?page=2 response: %s", data)