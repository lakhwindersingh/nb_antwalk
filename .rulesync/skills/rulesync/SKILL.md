---
name: rulesync
description: Project the canonical .rulesync tree into every AI-tool surface and enforce the drift gate. Use after any heavy task and after context compression.
---

# Rulesync Skill

## Commands

```bash
percipience rulesync doctor
percipience rulesync generate --targets "*" --features "*"
percipience rulesync check    --targets "*" --features "*"
percipience rulesync post-execution
percipience rulesync post-compression
```

## Model

- `.rulesync/` is the single source of truth.
- `generate` is deterministic and idempotent.
- `check` exits non-zero with `RULESYNC_PROJECTION_DRIFT` on staleness.
- A missing canonical tree is `RULESYNC_UNAVAILABLE`.

## Targets

claude-code, agents-md, codex-cli, copilot, cursor, gemini-cli, opencode,
cline, zed, jetbrains-ai, junie, amp, warp, qwen-code, kiro.

## Features

rules, ignore, mcp, models, commands, subagents, skills, hooks, permissions,
checks, workflows.

## Anti-patterns

- Editing `.claude/CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, or any generated file
  by hand. Edit `.rulesync/` and regenerate.
- Treating the drift gate as advisory. It blocks the Merkle seal.
