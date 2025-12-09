import os, json, datetime, subprocess
from pathlib import Path

CONFIG = "repos.json"
DEST = "git_backups"

def load_config(path):
    with open(path, "r") as f:
        return json.load(f)

def repo_name(url):
    cleaned = url.rstrip("/").replace(".git", "").split("/")
    owner = cleaned[-2]
    name = cleaned[-1]
    return f"{owner}__{name}"

def run_command(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd).returncode

def clone_repo(url, folder):
    print("Cloning:", url)
    return run_command(["git", "clone", "--mirror", url, folder]) == 0

def update_repo(folder):
    print("Updating:", folder)
    return run_command(["git", "remote", "update"], cwd=folder) == 0

def main():
    data = load_config(CONFIG)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_folder = Path(DEST) / timestamp
    backup_folder.mkdir(parents=True, exist_ok=True)

    for repo in data["repos"]:
        name = repo_name(repo)
        target = backup_folder / f"{name}.git"

        if target.exists():
            print("Repo exists → updating:", name)
            update_repo(target)
        else:
            print("Repo not found → cloning:", name)
            clone_repo(repo, target)

    print("\nFull Git Backup Complete!")

if __name__ == "__main__":
    main()
