from dotenv import load_dotenv
from pathlib import Path
load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")

import os
from . import github_api, context, static_checks, llm

def main():
    print("Running AI Code Review Assistant...")

    repo = os.getenv("REPO_FULL_NAME")
    pr_number = int(os.getenv("PR_NUMBER", 0))
    github_token = os.getenv("GITHUB_TOKEN")

    print(f"Repository: {repo}")
    print(f"PR Number: {pr_number}")

    # Local test mode check
    local_mode = not github_token or github_token.lower() == "dummy_token"
    if local_mode:
        print("🧪 Local test mode enabled (GitHub API calls will be skipped)\n")

    # Build diff
    diff = context.build_diff_context(repo, pr_number)
    static_result = static_checks.run_static_analysis()
    diff_text = "\n\n".join([f"{d['filename']}\n{d['patch']}" for d in diff])
    llm_result = llm.review_with_llm("Provide architectural and security insights.", diff_text)

    # Build comment
    comment = (
        f"#AI Code Review Assistant\n\n"
        f"Static Analysis\n{static_result}\n\n"
        f"LLM Insights\n{llm_result}\n"
    )

    # Only post to GitHub if real token is available
    if not local_mode:
        github_api.post_comment(repo, pr_number, comment)
        print("Posted comment to GitHub successfully.")
    else:
        print("Local run complete. Here’s the review output:\n")
        print(comment)

if __name__ == "__main__":
    main()