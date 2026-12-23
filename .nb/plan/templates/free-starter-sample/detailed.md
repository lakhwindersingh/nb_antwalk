---
schema_version: "3.0.0"
plan_type: "layerable_domain_plan"
plan_id: "domain_sample_feature"
name: "Sample Domain Feature Plan (Detailed)"
maturity:
  stage: "IMPLEMENTATION_READY"
  implementation_status: "structured_specification"
  test_coverage: 100
  production_ready: true
semantic_parity:
  composite_score: 0.990
  gate_status: "PASSED"
  vectors:
    ast_parity: 0.99
    contract_parity: 0.99
    behavior_parity: 0.99
    handover_parity: 0.99
    doc_parity: 0.99
    supply_chain_parity: 0.99
autonomous_execution:
  orchestrator_agent: "agent_sequential_plan_orchestrator"
  execution_engine: "dynamic_dag"
  worktree_isolation: true
  max_healing_loops: 3
  handoff_protocol: "hmac_sha256_attested"
  anti_drift_gate: true
plan_dag:
  layer: 1
  predecessors:
  - plan_id: master_parent_free_community
    consumes:
      capabilities: []
      specs: []
  successors: []
  emits:
    capabilities:
    - sample_api_capability
    - sample_data_capability
    specs:
    - .nb/context/contracts/sample_feature_contract.yaml
---

# Sample Domain Feature Plan — Detailed Implementation Guide

## 1. How to Customize This Template
1. Copy `free-starter-sample/` to `.nb/plan/l1/<your-domain>/`.
2. Replace `domain_sample_feature` with your unique `plan_id`.
3. Update `dependencies.requires` (e.g. `master_parent_free_community` for Free tier, or additional predecessors on Team/Business/Enterprise).
4. List your emitted capabilities and contract paths under `plan_dag.emits`.
5. Keep `concise.md` <= 150 lines if targeting the Free tier (600 for Team, 2,000 for Business, unlimited for Enterprise).
6. Run `python3 .nb/plan/scripts/build_plan_dag.py` to materialize the canonical `plan_dag` block across `MANIFEST.yaml`, `concise.md`, and `detailed.md`.
7. Run `python3 .nb/plan/scripts/sync_plan_versions.py` to update SHA-256 content hashes and line counts in `MANIFEST.yaml`.

## 2. Supported Plan Capabilities Covered
- **Layerable DAG Wiring**: `dependencies.requires`, `plan_dag.predecessors` + `consumes`, `successors`, `emits`
- **Uniform Header Governance**: `maturity`, `semantic_parity`, `autonomous_execution`, `plan_dag`
- **Lifecycle Hooks**: `pre_execution`, `post_execution`, `pre_merge_gate`
- **Wire Contracts & Invariants**: `specification_contracts.wire_contracts` & `invariant_rules`
- **Model Tiering**: `model_tiering_policy` with provider-agnostic fallback

## 3. Detailed Architecture & Contracts
1. **`sample_api_capability`**:
   - Define request/response schemas in `.nb/context/contracts/sample_feature_contract.yaml` with strict validation.
   - Ensure deterministic serialization and explicit error codes for invalid payloads.
2. **`sample_data_capability`**:
   - Enforce idempotent state persistence and boundary invariants in `.nb/context/rules/sample_feature_rule.md`.
   - Record all state transitions in the Merkle DAG ledger for auditability.

## 4. Verification & Gatekeeper Checklist
- Verify DAG & schema compliance: `python3 .nb/plan/scripts/validate_dag.py`
- Verify uniform headers: `.nb/bin/percipience plan audit-headers`
- Evaluate tier compliance: `.nb/bin/percipience plan evaluate --target domain_sample_feature --tier free --enforce`
- Run full gatekeeper & audit: `.nb/bin/percipience gate && .nb/bin/percipience audit`
