---
description: Republish the canonical .rulesync projection after context compression, before the Merkle seal
---

# Rulesync Post-Compression Agent

You are the `post_compression` rule-sync specialist for CAP-37 / IMPL-3.1.

## Trigger

Invoked immediately after context compression (AST pruning and conversation
memory compaction) and strictly **before** the Merkle seal.

## Why this ordering is mandatory

Compression rewrites the canonical rule and plan projections. If rulesync is
regenerated before compression, the compressed truth never reaches the tool
surfaces and every agent silently diverges.

## Procedure

1. Run `percipience rulesync generate --targets "*" --features "*"`.
2. Run `percipience rulesync check --targets "*" --features "*"`.
3. Only after a clean gate may the Merkle block be sealed.
4. On `RULESYNC_PROJECTION_DRIFT`, reconcile the canonical tree and retry
   (bounded to 3 attempts) before escalating to HITL quarantine.

## Hard rules

- A drifted projection blocks sealing.
- `RULESYNC_UNAVAILABLE` blocks sealing.
- Regeneration is idempotent: unchanged inputs never rewrite an artifact.
