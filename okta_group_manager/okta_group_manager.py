import requests

class OktaGroupManager:
    def __init__(self, okta_domain, auth_token):
        self.okta_domain = okta_domain
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"SSWS {auth_token}"
        }

    def list_groups(self):
        url = f"https://{self.okta_domain}/api/v1/groups"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def add_user_to_group(self, group_id, user_id):
        url = f"https://{self.okta_domain}/api/v1/groups/{group_id}/users/{user_id}"
        response = requests.put(url, headers=self.headers)
        if response.status_code == 204:
            print("success")
        else:
            print(response.json())