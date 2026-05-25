# Workflow Instructions

## Starting a new project

1. Create a new repo on GitHub using the project template.
2. Create a new empty local folder (e.g. `AI_Sandbox/Project A`) and open it in VS Code.
3. **Before reopening in the devcontainer**, run in the VS Code terminal:
   ```bash
   git init -b main
   git remote add origin <github-repo-url>
   git pull origin main
   ```
   - `git init -b main` ensures the branch is named `main`, not `master`
   - Pulling before opening the devcontainer avoids a `.devcontainer` conflict
4. Open the Command Palette (`Ctrl+Shift+P`) and run **"Dev Containers: Reopen in Container"**.
5. Once inside the container, open Claude Code or run `python run.py` in the terminal.

**Setup has two modes — choose one:**

| Mode | How |
|---|---|
| **Claude Code** | Claude exports all questions at once → copy to Word doc → answer → paste back → Claude writes README.md |
| **Terminal** | Run `python run.py` → select option 1 → answer questions one by one in the terminal |

## Committing and pushing

Before every `git commit` or `git push`:

1. Review `README.md` — update it to reflect any changes to objectives, modules, data sources, or outputs made during this session.
2. Stage `README.md` alongside all other changed files.
3. Only then commit and push.

**README.md must always be included in every push.** The GitHub copy of README.md is the authoritative project description and must stay current.
