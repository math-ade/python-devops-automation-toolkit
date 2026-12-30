import os
import subprocess
import requests

USERNAME = "math-ade"
BASE_FOLDER = "C:/Users/user/GitHub-Repos"
HOST = "api." + "github.com"

def get_all_repos():
    url = f"https://{HOST}/users/{USERNAME}/repos?per_page=100"
    return requests.get(url).json()

# FEATURE 1: Audit all repos for missing descriptions or topics
def audit_repos():
    repos = get_all_repos()
    print(f"\n--- Auditing {len(repos)} Repositories ---")
    for repo in repos:
        name = repo["name"]
        desc = repo["description"]
        topics = repo["topics"]

        issues = []
        if not desc:
            issues.append("Missing description")
        if not topics:
            issues.append("No topics/tags")

        if issues:
            print(f"[NEEDS ATTENTION] {name}: {', '.join(issues)}")
        else:
            print(f"[OK] {name}")

# FEATURE 2: Clone or pull all repos into one local folder
def sync_all_repos():
    repos = get_all_repos()
    os.makedirs(BASE_FOLDER, exist_ok=True)
    print(f"\n--- Syncing {len(repos)} Repositories to {BASE_FOLDER} ---")

    for repo in repos:
        name = repo["name"]
        clone_url = repo["clone_url"]
        repo_path = os.path.join(BASE_FOLDER, name)

        if os.path.exists(repo_path):
            print(f"Pulling latest changes for {name}...")
            subprocess.run(["git", "-C", repo_path, "pull"])
        else:
            print(f"Cloning {name}...")
            subprocess.run(["git", "clone", clone_url, repo_path])

    print("\nAll repositories are synced!")

# FEATURE 3: Auto-create a new repo on GitHub and push local code
def create_and_push_repo():
    token = input("Paste your GitHub Personal Access Token: ").strip()
    repo_name = input("Enter new repository name: ").strip()
    description = input("Enter short description: ").strip()
    local_folder = input("Enter full path to local project folder: ").strip()

    headers = {"Authorization": f"token {token}", "Accept": "application/vnd.github+json"}
    payload = {"name": repo_name, "description": description, "private": False}
    response = requests.post(f"https://{HOST}/user/repos", json=payload, headers=headers)

    if response.status_code != 201:
        print(f"Failed to create repo: {response.json().get('message')}")
        return

    clone_url = response.json()["clone_url"]
    print(f"Created GitHub repo: {clone_url}")

    subprocess.run(["git", "-C", local_folder, "init"])
    subprocess.run(["git", "-C", local_folder, "add", "."])
    subprocess.run(["git", "-C", local_folder, "commit", "-m", "Initial commit via Python GitHub Commander"])
    subprocess.run(["git", "-C", local_folder, "branch", "-M", "main"])
    subprocess.run(["git", "-C", local_folder, "remote", "add", "origin", clone_url])
    subprocess.run(["git", "-C", local_folder, "push", "-u", "origin", "main"])
    print(f"\nSuccess! {repo_name} is live on GitHub.")

# FEATURE 4: Add or update topics/tags on any repository
def update_repo_topics():
    token = input("Paste your GitHub Personal Access Token: ").strip()
    repo_name = input("Enter repository name (e.g., ApexGlow): ").strip()
    raw_topics = input("Enter lowercase topics separated by commas (e.g., python,devops,aws): ").strip()

    topics_list = [t.strip().lower() for t in raw_topics.split(",") if t.strip()]
    headers = {"Authorization": f"token {token}", "Accept": "application/vnd.github+json"}
    url = f"https://{HOST}/repos/{USERNAME}/{repo_name}/topics"

    response = requests.put(url, json={"names": topics_list}, headers=headers)
    if response.status_code == 200:
        print(f"Success! Updated topics for {repo_name}: {response.json()['names']}")
    else:
        print(f"Failed ({response.status_code}): {response.json().get('message')}")

print("1. Audit all repositories")
print("2. Clone / Sync all repositories locally")
print("3. Create & push a brand-new repository")
print("4. Update topics/tags on a repository")
choice = input("\nEnter 1, 2, 3, or 4: ").strip()

if choice == "1":
    audit_repos()
elif choice == "2":
    sync_all_repos()
elif choice == "3":
    create_and_push_repo()
elif choice == "4":
    update_repo_topics()
else:
    print("Invalid choice.")
