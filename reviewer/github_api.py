import os
import requests

GITHUB_API = "https://api.github.com"

def _auth():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("Missing GITHUB_TOKEN")
    return {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"}

def get_pr_files(repo, pr_number):
    url = f"{GITHUB_API}/repos/{repo}/pulls/{pr_number}/files"
    r = requests.get(url, headers=_auth(), timeout=30)
    r.raise_for_status()
    return r.json()

def post_comment(repo, pr_number, body):
    url = f"{GITHUB_API}/repos/{repo}/issues/{pr_number}/comments"
    payload = {"body": body}
    r = requests.post(url, headers=_auth(), json=payload, timeout=30)
    r.raise_for_status()