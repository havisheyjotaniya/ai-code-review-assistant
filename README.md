# AI Code Review Assistant

An AI-powered GitHub Action that performs intelligent, context aware code reviews using OpenAI and static analysis tools like Ruff, Bandit, and Radon.  
It provides meaningful architectural insights, security warnings, and refactoring suggestions directly on pull requests or locally via the CLI.

--

# Features

AI Code Review with Context  
Understands your code, not just syntax. Suggests improvements for structure, readability, and design.

Security & Quality Checks  
Integrates Bandit, Ruff, and Radon to detect security risks, complexity issues, and style violations.

GitHub Integration
Works as a GitHub Action or standalone local reviewer.

Local Test Mode
Run it offline with dummy diffs for demos or testing.

--

##  Project Structure

```
ai-code-review-assistant/
├── LICENSE
├── README.md
└── reviewer/
    ├── __init__.py
    ├── config.yaml
    ├── context.py
    ├── github_api.py
    ├── llm.py
    ├── pr_reviewer.py
    ├── static_checks.py
    ├── requirements.txt
    └── prompts/
        ├── README.md
        ├── python_prompt.txt
        ├── security_prompt.txt
        └── javascript_prompt.txt
```


### Setup & Installation

Clone this repository
```bash
git clone https://github.com/yourusernamehere/ai-code-review-assistant.git
cd ai-code-review-assistant

#install dependencies
pip install -r reviewer/requirements.txt
pip install ruff bandit radon

#create a new env file in your project root
OPENAI_API_KEY=sk-xxxxxx
REPO_FULL_NAME=test_repo/local_test
PR_NUMBER=1
GITHUB_TOKEN=dummy_token
