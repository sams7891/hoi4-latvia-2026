---
name: low-usage
description: Keep token and usage-limit consumption low while working in a repository. Use when the user mentions usage, limits, tokens, cost or being economical, or asks for a quick or cheap task, including HOI4 mod edits.
---

# Low usage

Do the task correctly with as little context and output as possible.

## Find
- Search with `rg -n` for the exact ID, key or filename before opening anything.
- List matching files with `rg -l` when results could be long.
- Read only the needed line range. Do not reread unchanged content.

## Skip
- Do not dump whole localisation files, `history/states/`, `map/` or logs.
- Do not open images or other binary files.
- Do not scan the game install. Look up only the definition you need.

## Run
- Limit command output to about 40 lines.
- Batch related edits, then run validation once.
- After two failed attempts at the same fix, stop and report what you know.

## Stay in scope
- Change only what was asked. No unrequested refactors or extra features.
- Ask one question if the target is unclear, instead of exploring widely.
- Do not use subagents unless asked.

## Report
- List changed files, test status and open problems in a few lines.
- Do not paste file contents or diffs back unless asked.
- If the session has grown long and the task is done, suggest starting a new one.

Saving usage never justifies guessing syntax or claiming untested work was tested.