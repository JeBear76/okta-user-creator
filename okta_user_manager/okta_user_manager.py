import requests

class OktaUserManager:
    def __init__(self, okta_domain, auth_token):
        self.url = f"https://{okta_domain}/api/v1/users"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"SSWS {auth_token}"
        }

    def list_users(self):
        response = requests.get(self.url, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def create_user(self, first_name, last_name, email):
        payload = {
            "profile": {
                "firstName": first_name,
                "lastName": last_name,
                "email": email,
                "login": email
            }
        }
        response = requests.post(self.url, json=payload, headers=self.headers)
        return response.json()

