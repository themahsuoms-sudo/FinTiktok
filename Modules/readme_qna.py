"""
Readme QNA — interactive questionnaire that writes the first version of README.md.

Run this once at the start of any new project, before writing any code.
It walks the user through the key questions needed to think clearly about
what they are building, then writes a structured README.md to the project root.

Usage:
    python run.py --setup
"""

import logging
import os
import textwrap
from datetime import date

from config import BASE_DIR, PROJECT_NAME

log = logging.getLogger(__name__)

README_PATH = os.path.join(BASE_DIR, "README.md")

# ── Questions ─────────────────────────────────────────────────────────────────
# Each entry: (key, prompt, hint)
QUESTIONS = [
    (
        "agent",
        "Which AI agent are you using for this project?",
        "Enter 'claude' or 'codex'",
    ),
    (
        "project_name",
        "What is the name of this project?",
        f"Press Enter to keep the current name: {PROJECT_NAME}",
    ),
    (
        "objective",
        "What is the objective of this project?",
        "Describe the end goal in plain language. What problem does it solve?",
    ),
    (
        "stakeholders",
        "Who are the stakeholders or intended users of the output?",
        "e.g. yourself, your manager, senior management, or external users",
    ),
    (
        "data_sources",
        "What data do you need? Where does it come from?",
        "List each source on a new line. Press Enter twice when done.",
    ),
    (
        "key_steps",
        "What are the key processing steps, in order?",
        "List each step on a new line. Press Enter twice when done.",
    ),
    (
        "outputs",
        "What are the expected outputs?",
        "e.g. Excel report in Output/summary/, email to stakeholders",
    ),
    (
        "schedule",
        "How often should this run, and who triggers it?",
        "e.g. daily at 8am triggered by cron, or manually on demand",
    ),
    (
        "constraints",
        "Are there any constraints, assumptions, or things to avoid?",
        "e.g. must not modify source files, must complete in under 2 minutes",
    ),
    (
        "success_criteria",
        "How will you know this project is working correctly?",
        "e.g. output matches manual calculation, no errors in logs",
    ),
    (
        "open_questions",
        "What is still unclear or needs to be decided later?",
        "List anything you are unsure about. Press Enter twice when done.",
    ),
]

MULTILINE_KEYS = {"data_sources", "key_steps", "open_questions"}


# ── Input helpers ─────────────────────────────────────────────────────────────

def _ask_single(prompt: str, hint: str, default: str = "") -> str:
    """Ask a single-line question and return the answer."""
    print()
    print(f"  {prompt}")
    if hint:
        print(f"  ({hint})")
    answer = input("  > ").strip()
    return answer if answer else default


def _ask_multiline(prompt: str, hint: str) -> list[str]:
    """Ask a multiline question; user presses Enter twice to finish."""
    print()
    print(f"  {prompt}")
    if hint:
        print(f"  ({hint})")
    lines = []
    while True:
        line = input("  > ").strip()
        if line == "" and lines:
            break
        if line:
            lines.append(line)
    return lines


def _ask_agent() -> str:
    """Ask which agent is being used and validate the answer."""
    while True:
        answer = _ask_single(
            "Which AI agent are you using for this project?",
            "Enter 'claude' or 'codex'",
        ).lower()
        if answer in ("claude", "codex"):
            return answer
        print("  Please enter 'claude' or 'codex'.")


def _ask_all() -> dict:
    """Walk through all questions and return collected answers."""
    answers = {}
    for key, prompt, hint in QUESTIONS:
        if key == "agent":
            answers[key] = _ask_agent()
        elif key == "project_name":
            answers[key] = _ask_single(prompt, hint, default=PROJECT_NAME)
        elif key in MULTILINE_KEYS:
            answers[key] = _ask_multiline(prompt, hint)
        else:
            answers[key] = _ask_single(prompt, hint)
    return answers


# ── README renderer ───────────────────────────────────────────────────────────

def _bullet_list(items: list[str]) -> str:
    if not items:
        return "_Not specified._"
    return "\n".join(f"- {item}" for item in items)


def _numbered_list(items: list[str]) -> str:
    if not items:
        return "_Not specified._"
    return "\n".join(f"{i + 1}. {item}" for i, item in enumerate(items))


def _render_readme(answers: dict) -> str:
    today = date.today().strftime("%Y-%m-%d")
    agent = answers.get("agent", "unknown").capitalize()
    name = answers.get("project_name", PROJECT_NAME)
    objective = answers.get("objective", "_Not specified._")
    stakeholders = answers.get("stakeholders", "_Not specified._")
    data_sources = answers.get("data_sources", [])
    key_steps = answers.get("key_steps", [])
    outputs = answers.get("outputs", "_Not specified._")
    schedule = answers.get("schedule", "_Not specified._")
    constraints = answers.get("constraints", "_Not specified._")
    success_criteria = answers.get("success_criteria", "_Not specified._")
    open_questions = answers.get("open_questions", [])

    return textwrap.dedent(f"""\
        # {name}

        > Generated by Readme QNA on {today} using {agent}. Edit freely as the project evolves.

        ## Objective

        {objective}

        ## Stakeholders

        {stakeholders}

        ## Data Sources

        {_bullet_list(data_sources)}

        ## Key Steps

        {_numbered_list(key_steps)}

        ## Outputs

        {outputs}

        ## Schedule & Trigger

        {schedule}

        ## Constraints & Assumptions

        {constraints}

        ## Success Criteria

        {success_criteria}

        ## Open Questions

        {_bullet_list(open_questions)}

        ---

        ## Project Structure

        ```
        Core/          shared utilities
        Modules/       one file per data source or processing task
        Sources/       raw input files (not committed)
        Output/        generated files (not committed)
        Logs/          run logs (not committed)
        instructions/  standing instructions for the agent
        ```

        ## How to Run

        ```bash
        python run.py
        ```
    """)


# ── Claude Code export ────────────────────────────────────────────────────────

def export_questions():
    """Print all setup questions formatted for copy-paste into Claude Code."""
    print()
    print("=" * 60)
    print("  Copy everything below this line and paste it into Claude.")
    print("  Answer each question, then paste your answers back.")
    print("=" * 60)
    print()
    print("Please answer the following questions to set up this project.")
    print("Copy this block into a Word doc or directly into the chat,")
    print("fill in your answers, then paste back so I can write README.md.")
    print()
    for i, (key, prompt, hint) in enumerate(QUESTIONS, 1):
        print(f"Q{i}. {prompt}")
        if hint:
            print(f"     ({hint})")
        print(f"     Answer: ")
        print()
    print("=" * 60)
    print()
    print("  Once you have pasted your answers back into Claude,")
    print("  it will write README.md and you can start building.")
    print()


# ── Main entry point ──────────────────────────────────────────────────────────

def run():
    """Run the interactive questionnaire and write README.md."""
    print()
    print("=" * 60)
    print("  Readme QNA")
    print("  Answer the questions below to generate your README.md.")
    print("  Take your time — clear answers lead to better code.")
    print("=" * 60)

    if os.path.exists(README_PATH):
        existing = open(README_PATH).read().strip()
        if existing and existing != f"# {PROJECT_NAME}\n{PROJECT_NAME}":
            print()
            print(f"  WARNING: README.md already exists at {README_PATH}")
            overwrite = input("  Overwrite it? (y/N) > ").strip().lower()
            if overwrite != "y":
                log.info("Readme QNA cancelled — existing README.md kept.")
                return

    answers = _ask_all()
    readme_content = _render_readme(answers)

    try:
        with open(README_PATH, "w", encoding="utf-8") as f:
            f.write(readme_content)
        log.info(f"README.md written to {README_PATH}")
    except OSError as e:
        log.error(f"Failed to write README.md: {e}")
        return

    print()
    print("=" * 60)
    print("  README.md written successfully.")
    print("  Review it, fill in any gaps, and commit it before writing code.")
    print("=" * 60)
    print()
