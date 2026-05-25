# project-template

A standardised starting point for AI-assisted Python projects at Woodsford. Clone this template when starting any new data or automation project. It is designed to work with **Claude Code** and **OpenAI Codex**.

---

## What this template gives you

| Component | Purpose |
|---|---|
| `CLAUDE.md` / `AGENTS.md` | Tells the AI agent what to do at the start of every session |
| `Modules/readme_qna.py` | Interactive setup that writes your project README before any code is written |
| `instructions/` | Folder for standing instructions that persist across sessions |
| `CONVENTIONS.md` | Coding standards every agent must follow |
| `config.py` | Central place for all paths, dates, and configurable values |
| `run.py` | Single entry point for running the project |
| `Core/` | Shared utilities used across modules |
| `Modules/` | One file per data source or processing task |
| `Sources/` | Raw input files (not committed to GitHub) |
| `Output/` | Generated files (not committed to GitHub) |
| `Logs/` | Run logs (not committed to GitHub) |

---

## How to start a new project

1. **Create a new repo on GitHub** using this template
2. **Create a new empty folder** locally (e.g. `AI_Sandbox/Project A`) and open it in VS Code
3. **Pull from GitHub first** — open the VS Code terminal and run:
   ```bash
   git init -b main
   git remote add origin <your-github-repo-url>
   git pull origin main
   ```
   > **Important:** do this before reopening in the devcontainer. Pulling first avoids a `.devcontainer` conflict and ensures the branch is named `main`, not `master`.
4. Open the Command Palette (`Ctrl+Shift+P`) and run **"Dev Containers: Reopen in Container"**
5. Once inside the container, **open Claude Code**
6. The agent will detect that `README.md` is empty and automatically run the setup questionnaire
7. Answer the questions — they cover objective, data sources, key steps, outputs, and constraints
8. The agent writes a structured `README.md` for your project
9. Start building

> The setup step is not optional. A clear README is the contract between you and the agent. Skipping it leads to misaligned code and wasted effort.

## Commit and push workflow

Before every `git commit` and `git push`, the agent will:

1. Review `README.md` and update it to reflect current project state
2. Stage `README.md` alongside all other changed files
3. Only then commit and push

This keeps the GitHub copy of `README.md` always in sync with the actual project.

---

## How the agent session works

Every time you open a project built from this template, the agent will:

1. Check `README.md` — if empty, run setup first
2. Read `CONVENTIONS.md`
3. Read `README.md`
4. Read `config.py`
5. Read every `.md` file in `instructions/`
6. Confirm it has read all of the above before writing any code

If you give the agent new instructions during a session, it will save them to `instructions/` so they apply to all future sessions automatically.

---

## Requirements

- Python 3.11
- Run everything from the project root: `python run.py`
- For setup: `python run.py --setup`
