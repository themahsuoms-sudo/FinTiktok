# Project Conventions

## Read this before touching any code.

### Language and Runtime
- Python 3.11
- All scripts must run from the project root using `python run.py`

### File and Folder Structure
- `Core/` - shared utilities used across modules
- `Modules/` - one file per data source or processing task
- `Sources/` - raw input files, never committed to GitHub
- `Output/` - all generated files, never committed to GitHub
- `Logs/` - run logs, never committed to GitHub
- `instructions/` - standing instructions from the project owner, read before every task

### Code Style
- Use clear descriptive function names, no abbreviations
- Every function must have a docstring explaining what it does
- Use f-strings for string formatting, not .format() or %
- No hardcoded file paths anywhere, all paths go in config.py
- Maximum line length 100 characters

### Error Handling
- All file operations must have try/except blocks
- Log errors with INFO/WARNING/ERROR levels, never use print() for logging
- If a file is missing, fall back gracefully and log the fallback

### Config
- All configurable values go in config.py
- Never hardcode dates, paths, or credentials in module files
- API keys and passwords go in .env, never in config.py

### Git
- Commit messages must be descriptive
- Never commit Output/, Sources/, or Logs/ folders
- Always run the script successfully before committing

### Starting a New Project
- Run `python run.py --setup` before writing any code on a new project
- This launches the Readme QNA module, which asks structured questions and writes README.md
- Do not skip this step — a clear README prevents wasted effort and misaligned code

### Agent Instructions
- See `CLAUDE.md` (Claude Code) or `AGENTS.md` (Codex) for session startup rules
- Do not restructure existing working code unless explicitly asked
