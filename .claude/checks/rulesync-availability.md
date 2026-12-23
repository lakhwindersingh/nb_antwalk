---
description: Canonical .rulesync tree must exist and be usable
severity: blocking
---

# Check: Rulesync Availability

## Command

```bash
percipience rulesync doctor
```

## Pass condition

`Status: READY` — source present, `rulesync.jsonc` present, at least one rule
source, and a non-zero projection count.

## Failure

`RULESYNC_UNAVAILABLE` — the canonical tree is missing or unusable.

## Remedy

Restore `.rulesync/` from version control. Do not synthesise a tree from a
generated artifact.

## Blocking semantics

An unavailable tree is a gate failure, never a silent skip.
