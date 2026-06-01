import requests

BASE_URL = "https://reqres.in/api"

# This client provides methods to interact with the Reqres API for user management.
class ReqresClient:

    def __init__(self, session: requests.Session):
        self.session = session

    def get_users(self, page=1):
        return self.session.get(f"{BASE_URL}/users", params={"page": page})
    
    def create_user(self, payload):
        return self.session.post(f"{BASE_URL}/users", json=payload)
    
    def update_user(self, user_id, payload):
        return self.session.put(f"{BASE_URL}/users/{user_id}", json=payload)
    
    def delete_user(self, user_id):
        return self.session.delete(f"{BASE_URL}/users/{user_id}")