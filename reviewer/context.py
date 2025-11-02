import os
from .github_api import get_pr_files

def build_diff_context(repo, pr_number):
    token = os.getenv("GITHUB_TOKEN")

    if not token or token.lower() == "dummy_token":
        print("Using dummy diff (local test mode). Skipping GitHub API call.\n")
        return [
            {
                "filename": "app/main.py",
                "patch": "+ def add_numbers(a, b):\n+     return a + b\n- pass"
            },
            {
                "filename": "utils/security.py",
                "patch": "+ import hashlib\n+ def hash_password(p):\n+     return hashlib.sha256(p.encode()).hexdigest()"
            },
        ]

    try:
        files = get_pr_files(repo, pr_number)
        patches = []
        for f in files:
            patches.append({"filename": f["filename"], "patch": f.get("patch", "")})
        return patches
    except Exception as e:
        print(f"Failed to fetch from GitHub API ({e}). Using dummy diff.\n")
        return [
            {
                "filename": "fallback/example.py",
                "patch": "+ print('Hello from fallback diff!')"
            }
        ]