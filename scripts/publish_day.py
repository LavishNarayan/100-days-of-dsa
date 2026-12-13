import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

STATE_FILE = Path(".published.json")
README_FILE = Path("README.md")
SOLUTIONS_DIR = Path("solutions")
MAX_DAYS = 100


def run_git(args: list[str]) -> str:
    result = subprocess.run(
        ["git", *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def set_github_output(key: str, value: str) -> None:
    output_path = os.environ.get("GITHUB_OUTPUT")
    if output_path:
        with open(output_path, "a", encoding="utf-8") as f:
            f.write(f"{key}={value}\n")


def format_problem_title(filename: str) -> str:
    stem = Path(filename).stem
    cleaned = re.sub(r"^\d+[-_\s]*", "", stem)
    return cleaned.replace("_", " ").replace("-", " ").title() or stem


def main() -> None:
    if STATE_FILE.exists():
        state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    else:
        state = {"day": 0, "files": []}

    if state["day"] >= MAX_DAYS:
        print("100 Days of DSA challenge is already complete.")
        set_github_output("committed", "false")
        return

    queue_output = run_git(["ls-tree", "-r", "--name-only", "origin/queue", "problems"])
    queue_files = sorted(f.strip() for f in queue_output.splitlines() if f.strip())

    next_file = next((f for f in queue_files if f not in state["files"]), None)
    if not next_file:
        print("Queue is empty. Push more solutions to the queue branch.")
        set_github_output("committed", "false")
        return

    next_day = state["day"] + 1
    filename = Path(next_file).name
    day_folder = SOLUTIONS_DIR / f"Day-{next_day:03d}"
    day_folder.mkdir(parents=True, exist_ok=True)

    content = run_git(["show", f"origin/queue:{next_file}"])
    target_path = day_folder / filename
    target_path.write_text(content, encoding="utf-8")

    problem_title = format_problem_title(filename)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    if not README_FILE.exists():
        README_FILE.write_text(
            "# 100 Days of DSA\n\n"
            "| Day | Problem | Solution | Date |\n"
            "| --- | --- | --- | --- |\n",
            encoding="utf-8",
        )

    rel_link = target_path.as_posix()
    with README_FILE.open("a", encoding="utf-8") as f:
        f.write(f"| Day {next_day:03d} | {problem_title} | [{filename}]({rel_link}) | {today} |\n")

    state["day"] = next_day
    state["files"].append(next_file)
    STATE_FILE.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

    commit_msg = f"Day {next_day:03d}: Add {problem_title} solution"
    print(f"Prepared: {commit_msg}")
    set_github_output("committed", "true")
    set_github_output("commit_msg", commit_msg)


if __name__ == "__main__":
    main()
