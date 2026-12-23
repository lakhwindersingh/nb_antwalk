# Context Engineering and Compression Ordering

## Compression pipeline

1. **AST pruning** (`CAP-03`) — Tree-Sitter skeletonization removes function
   bodies while preserving symbols, signatures, imports, and contracts.
2. **Conversation memory compaction** (`CAP-25`) — rolling summaries preserve
   decisions, open work, and file paths.
3. **Static prefix pinning** — invariants and system prompts stay bit-for-bit
   identical at the prefix so provider cache hits are preserved.

Compression is not optional. Run it before handoff and before sealing.

## Mandatory ordering

```text
heavy task
  → context compression (CAP-03 / CAP-25)
  → rulesync generate (post-compression projection)
  → rulesync check      (drift gate)
  → Merkle seal
```

Regenerating rulesync **before** compression is a contract violation: the
compressed output would never reach the tool surfaces and every tool would
silently diverge from the compressed truth.

## Token FinOps

- Target 60–85% reduction versus raw source context.
- Record savings in `.nb/context/ledger/token_savings_ledger.yaml`.
- Never trade correctness for token savings; contracts and invariants are
  non-negotiable.
