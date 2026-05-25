# Codex Agent Instructions

## Before doing anything else

1. Check whether `README.md` exists and contains a completed project description.
   - A blank or placeholder README (only contains the repo name) counts as **empty**.
2. If README.md is empty or missing:
   - Tell the user: "README.md is empty. Let's set up your project first."
   - Run `python run.py --setup` and wait for it to complete.
   - Do not write any code, create any files, or proceed with any task until setup is done.
3. If README.md is complete, proceed normally.

## Every session

Read these files before starting any task, in this order:

1. `CONVENTIONS.md`
2. `README.md`
3. `config.py`
4. Every `.md` file inside `instructions/`

Confirm you have read them before proceeding.

## Recording new instructions

When the user gives new guidance during a session (style preferences, constraints, workflow changes), save it as a `.md` file in the `instructions/` folder so it persists into future sessions.
