# Rulesync Mandatory Lifecycle (CAP-37 / IMPL-3.1)

`.rulesync/` is the **single source of truth** for agent operating policy.
Generated tool files are build artifacts and are never hand-edited.

## Two mandatory execution points

1. **After every heavy task** (`post_execution`): any task that mutates source,
   contracts, plans, model pins, or agent assets republishes the projection
   before handoff so the next agent starts from current policy.
2. **After context compression** (`post_compression`): compression rewrites the
   canonical rule and plan projections, so rulesync must regenerate immediately
   afterwards. This run is strictly ordered **before** the Merkle seal.

## Drift gate

```bash
percipience rulesync generate --targets "*" --features "*"
percipience rulesync check    --targets "*" --features "*"
```

- `generate` is deterministic and idempotent: unchanged inputs never rewrite an
  output.
- `check` exits non-zero when any generated file is stale.
- Drift is a gate failure: `RULESYNC_PROJECTION_DRIFT` halts the sealing hook,
  reports the offending paths, and enters the bounded self-healing loop
  (N ≤ 3) before HITL quarantine.
- A missing or unusable canonical tree is `RULESYNC_UNAVAILABLE` — a gate
  failure, never a silent skip.

## Projection targets

Claude Code, Codex CLI, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Cline,
Zed, JetBrains AI Assistant, JetBrains Junie, Amp, Warp, Qwen Code, Kiro, and
the shared `AGENTS.md` open standard.

## Features

`rules`, `ignore`, `mcp`, `models`, `commands`, `subagents`, `skills`, `hooks`,
`permissions`, `checks`, `workflows`.
