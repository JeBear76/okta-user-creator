import os
import sys


from okta_group_manager.okta_group_manager import OktaGroupManager
from okta_user_manager.okta_user_manager import OktaUserManager
from file_reader.file_reader import read_yaml
from dotenv import load_dotenv

load_dotenv()

file_name = 'userfile.yaml'
if len(sys.argv) > 1:
    file_name = sys.argv[1]

user_data = read_yaml(file_name)

print(user_data)

token = os.getenv('API_KEY')
okta_domain = os.getenv('OKTA_DOMAIN')

group_manager = OktaGroupManager(okta_domain, token)
user_manager = OktaUserManager(okta_domain, token)

groups = [{ 'group_name': grp['profile']['name'], 'id': grp['id']} for grp in group_manager.list_groups()]
users = [{ 'login': usr['profile']['login'], 'id': usr['id']} for usr in user_manager.list_users()]

print(groups)
print(users)

for entry in user_data:
    user_id = None
    first_name = entry['user']['name']
    last_name = entry['user']['surname']
    email = entry['user']['email']
    user_groups = entry['user'].get('groups', [])

    print(f"Creating user: {first_name} {last_name}, Email: {email}, Groups: {user_groups}")
    if any(usr['login'] == email for usr in users):
        print(f"User with email {email} already exists. Skipping creation.")
        user_id = next(usr['id'] for usr in users if usr['login'] == email)
    else:
        created_user = user_manager.create_user(first_name, last_name, email)        
        print(f"User created with ID: {created_user['id']}")
        user_id = created_user['id']

    for group_name in user_groups:
        matching_groups = [grp for grp in groups if grp['group_name'] == group_name]
        if matching_groups:
            group_id = matching_groups[0]['id']
            print(f"Adding user {email} to group {group_name} (ID: {group_id})")
            group_manager.add_user_to_group(group_id, user_id)
        else:
            print(f"Group '{group_name}' not found. Skipping adding user to this group.")