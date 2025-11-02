import subprocess

def run(cmd):
    try:
        result = subprocess.run(cmd, text=True, capture_output=True)
        return result.stdout.strip()
    except FileNotFoundError:
        return f"Command not found: {' '.join(cmd)}"

def run_static_analysis():
    results = []
    results.append("## Ruff Lint\n" + run(["ruff", "check", "."]))
    results.append("\n## Bandit Scan\n" + run(["bandit", "-q", "-r", "."]))
    results.append("\n## Radon Complexity\n" + run(["radon", "cc", "-s", "-a", "."]))
    return "\n".join(results)