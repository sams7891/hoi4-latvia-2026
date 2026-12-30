---
name: project-memory
description: Keep project context between sessions. Use at the start of a task, when the user says remember, continue or "where were we", and after a decision or a finished change.
---

# Project memory

Notes live in `.agents/context.md`.

## Start of a task
- Read `.agents/context.md` if it exists.
- Treat it as possibly outdated. Check important facts against the files.

## Save
Update the file after a decision, a finished change or when the user says remember.

Use these headings:
- Mod facts (tags, prefixes, game version)
- Decisions
- Current work
- Open problems

## Rules
- Keep it under 60 lines. Replace old entries instead of adding duplicates.
- Record only what the user said or what you checked. Mark untested work as untested.
- Never store passwords, keys or personal data.