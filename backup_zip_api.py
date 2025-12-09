import os, json, datetime, requests
from pathlib import Path

CONFIG = "repos.json"
DEST = "zip_backups"

def load_config(path):
    with open(path, "r") as f:
        return json.load(f)

def save_zip(response, path):
    with open(path, "wb") as f:
        for chunk in response.iter_content(1024):
            f.write(chunk)

def download_repo(repo, folder):
    repo_clean = repo.replace(".git", "").rstrip("/").split("/")
    owner = repo_clean[-2]
    name = repo_clean[-1]
    url = f"https://api.github.com/repos/{owner}/{name}/zipball"

    response = requests.get(url, stream=True)
    if response.status_code == 200:
        zip_file = f"{owner}__{name}.zip"
        save_zip(response, os.path.join(folder, zip_file))
        print("Downloaded:", zip_file)

def main():
    data = load_config(CONFIG)
    timestamp = datetime.datetime.utcnow().strftime("%Y-%m-%d_%H-%M-%S")
    backup_folder = os.path.join(DEST, timestamp)
    Path(backup_folder).mkdir(parents=True, exist_ok=True)

    for repo in data["repos"]:
        download_repo(repo, backup_folder)

    print("Backup complete!")

if __name__ == "__main__":
    main()
