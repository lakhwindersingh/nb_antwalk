---
description: Heavy task closure sequence — tests, projection, drift gate, seal
---

# Workflow: Heavy Task Closure

## Steps

1. **Verify** — run the relevant test suites
   (`cargo test --workspace`, `pytest workplace/tests/`).
2. **Compress** — refresh the AST-pruned context and compact memory.
3. **Project** — `percipience rulesync generate --targets "*" --features "*"`.
4. **Gate** — `percipience rulesync check --targets "*" --features "*"`.
5. **Seal** — append the Merkle block only after a clean gate.

## Rollback

If the drift gate fails, revert the canonical change under `.rulesync/` and
regenerate; do not seal a drifted projection.
