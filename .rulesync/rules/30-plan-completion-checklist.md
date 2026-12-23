# Mandatory Plan Extraction & Internal Checklist Protocol

Agents MUST NOT assume or declare a plan complete prematurely after finishing only a subset of tasks. Every plan implementation runs as a single continuous, checklist-verified workflow:

1. **Extract the Full Internal Checklist First**:
   ```bash
   percipience plan checklist --target <plan_id> --init
   ```
   This extracts every requirement from `MANIFEST.yaml` (`key_capabilities`, `plan_dag.emits`), `concise.md`, and `detailed.md` into `.nb/context/ledger/plan_checklists/<plan_id>.json`.

2. **Execute Continuously & Check Off Each Item with Evidence**:
   After implementing and verifying each deliverable, mark it complete:
   ```bash
   percipience plan check-item --target <plan_id> --item CHK-001 --evidence "<file/test>"
   ```

3. **Block Premature Completion (`--strict`)**:
   Before concluding a run or sealing Merkle state, verify 100% completion:
   ```bash
   percipience plan verify-completion --target <plan_id> --strict
   ```
   If any `CHK-*` item remains pending, `verify-completion --strict` exits non-zero and lists the exact remaining items to finish before stopping.
