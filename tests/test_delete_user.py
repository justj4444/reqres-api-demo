from utils.helpers import assert_status_code
import logging

logger = logging.getLogger(__name__)

# This test verifies that a user can be deleted successfully using the Reqres API.
def test_delete_user(reqres_client):
    response = reqres_client.delete_user(2)

    assert_status_code(response, 204)
    logger.info("DELETE /users/2 response: No Content (204)")