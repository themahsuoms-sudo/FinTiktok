# Instructions

This folder contains standing instructions from the project owner.
**Every agent must read all files in this folder before starting any task.**

## How it works

- Each file covers one topic and contains one or more instructions.
- Instructions are written in markdown for easy reading by both humans and agents.
- When the user gives new guidance during a session, the agent records it here so it persists into future sessions.
- Instructions marked `Status: superseded` are kept for history but must not be followed.

## File naming

| Pattern | Use for |
|---|---|
| `output_format.md` | How outputs should be structured |
| `logging_style.md` | Logging and error handling preferences |
| `code_style.md` | Code quality and formatting rules |
| `workflow.md` | How tasks should be approached |
| `YYYY-MM-DD_topic.md` | One-off instructions tied to a date |

## Agent checklist

Before starting any task in this project:

1. Read `CONVENTIONS.md`
2. Read `README.md`
3. Read `config.py`
4. **Read every `.md` file in `instructions/` (this folder)**
5. Confirm you have read them before proceeding
