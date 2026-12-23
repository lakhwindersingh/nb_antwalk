---
description: Rulesync projection must be drift-free before the Merkle seal
severity: blocking
---

# Check: Rulesync Projection Drift

## Command

```bash
percipience rulesync check --targets "*" --features "*"
```

## Pass condition

Exit code 0 and zero stale artifacts.

## Failure

`RULESYNC_PROJECTION_DRIFT` — one or more generated tool files no longer match
the canonical `.rulesync/` tree.

## Remedy

Regenerate from the canonical source. Never patch a generated file:

```bash
percipience rulesync generate --targets "*" --features "*"
```

## Blocking semantics

The gate blocks `gate` stage 7 and the `post_compression` seal.
