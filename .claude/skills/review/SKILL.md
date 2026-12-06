---
name: review
description: Reviews code for logic bugs, missing tests and money rounding errors. Use when asked to review code.
argument-hint: [file-or-folder]
context: fork
agent: Explore
allowed-tools: Read, Grep, Glob
---
Review $ARGUMENTS for:
1. Logic bugs (give file and line).
2. Functions with no unit test.
3. Money values not rounded to 2 decimal places.
Report findings as a short table: location, issue, severity (high/medium/low). Do not suggest edits you cannot verify by reading the code.
