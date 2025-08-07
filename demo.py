import os
import subprocess
import requests

# === Configuration ===
source_org = "source-org-name"
repo_name = "repository-name"
destination_org = "destination-org-name"
source_token = "source-personal-access-token"
destination_token = "destination-personal-access-token"

# === Clone the repository from the source organization ===
clone_url = f"https://{source_token}@github.com/{source_org}/{repo_name}.git"
subprocess.run(["git", "clone", "--mirror", clone_url])

# === Change directory to the cloned repository ===
os.chdir(f"{repo_name}.git")

# === Create the repository in the destination organization ===
create_repo_url = f"https://api.github.com/orgs/{destination_org}/repos"
headers = {
    "Authorization": f"token {destination_token}",
    "Accept": "application/vnd.github.v3+json"
}
data = {
    "name": repo_name,
    "private": False
}
response = requests.post(create_repo_url, headers=headers, json=data)

if response.status_code == 201:
    print("✅ Repository created successfully in the destination organization.")
else:
    print("❌ Failed to create repository:", response.json())

# === Push the repository to the destination organization ===
push_url = f"https://{destination_token}@github.com/{destination_org}/{repo_name}.git"
subprocess.run(["git", "push", "--mirror", push_url])

print("✅ Repository migration completed.")
