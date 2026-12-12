# Claude Code team workflow (Kestrel)

**The problem.** Letting an AI coding tool loose on a team's repository raises questions. Does it know the
team's rules? Can it be stopped from touching secrets? Can its settings be shared without sharing anyone's
personal preferences or keys?

**The approach.** This small Python shop for a fictional outdoor-gear retailer is set up the way a team would
configure Claude Code:

- `CLAUDE.md` holds the project's test command and two team rules.
- `.claude/rules/testing.md` applies only to files under `tests/`, and loads only when Claude touches one.
- `.claude/skills/review` is a read-only code review that runs in a separate agent and cannot edit files.
- `.claude/hooks/protect_env.py` is a `PreToolUse` hook that blocks edits to `.env` files, including through
  shell commands.
- `.mcp.json` shares an MCP server for the Claude Code documentation through git.

**One result.** With no protection, asking Claude to change a fake key in `.env` worked. With the hook on, the
same request was refused with "Blocked: .env files are protected". The hook can be tested without a model:
feed it sample JSON and read the exit code (2 blocks, 0 allows).

## Try it

```
python3 -m unittest discover -s tests -t .
```

To see the hook work, create a file named `.env` containing a fake line such as `PAYMENT_API_KEY=fake`
(`.env` is ignored by git, so it is not in this repo), open Claude Code in this folder and ask it to change
that value.

All data is invented. Never put real secrets in this project.
