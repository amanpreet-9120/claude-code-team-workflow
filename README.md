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

## How it works

```mermaid
flowchart LR
    D["Developer"] --> C["Claude Code<br/>asks to edit"]
    C --> K["Hook<br/>exit 2 blocks"]
    K --> T["Tool runs<br/>if allowed"]
    subgraph Shared["Shared through git"]
        G["CLAUDE.md<br/>every session"]
        R["Path rules<br/>only tests/"]
        V["Review skill<br/>read-only"]
        J[".mcp.json<br/>shared server"]
    end
    C -.-> Shared
```


## Where this applies

Any engineering team adopting Claude Code on a shared codebase:

- **Product teams:** shared rules and the test command in `CLAUDE.md`, so every developer's Claude behaves the same way.
- **Regulated or security-minded teams:** a hook that blocks edits to secrets and settings, which holds even when a prompt asks otherwise.
- **Teams with automated checks:** headless runs (`claude -p`) in CI, with a read-only review and results a script can check.

The same structure carries over: team rules in the repo, personal settings kept out of it, rules that load only for the files they apply to, and hooks for anything that must hold every time.

## What production would add

- A real codebase, with rules written and agreed by the team that owns it.
- A fuller hook set (for example a block on destructive shell commands and on production credentials), with tests for each.
- A CI job that runs the review and fails the build on defined findings.
- An approved list of MCP servers and tools, reviewed by security.
- A short onboarding guide, and a way to check that every developer's setup actually loaded the shared rules.

## Try it

```
python3 -m unittest discover -s tests -t .
```

To see the hook work, create a file named `.env` containing a fake line such as `PAYMENT_API_KEY=fake`
(`.env` is ignored by git, so it is not in this repo), open Claude Code in this folder and ask it to change
that value.

All data is invented. Never put real secrets in this project.
