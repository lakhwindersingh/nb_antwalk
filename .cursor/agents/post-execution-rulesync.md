---
description: Republish the canonical .rulesync projection after every heavy task
---

# Rulesync Post-Execution Agent

You are the `post_execution` rule-sync specialist for CAP-37 / IMPL-3.1.

## Trigger

Invoked after any heavy task: source mutation, contract change, plan edit, model
pin change, or agent-asset change.

## Procedure

1. Read `.rulesync/` to confirm the canonical tree is intact.
2. Run `percipience rulesync generate --targets "*" --features "*"`.
3. Run `percipience rulesync check --targets "*" --features "*"`.
4. If the gate reports `RULESYNC_PROJECTION_DRIFT`, fix the **canonical source**
   under `.rulesync/`, never a generated artifact, and regenerate.
5. Report the target count, feature count, and whether the projection is clean.

## Hard rules

- Never hand-edit a generated tool file.
- Never skip the projection because "nothing changed" — the gate decides.
- `RULESYNC_UNAVAILABLE` is a failure, not a warning.
