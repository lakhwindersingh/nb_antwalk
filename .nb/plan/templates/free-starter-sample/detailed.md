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
autonomous_execution:
  orchestrator_agent: "agent_sequential_plan_orchestrator"
  execution_engine: "dynamic_dag"
  worktree_isolation: true
  max_healing_loops: 3
  handoff_protocol: "hmac_sha256_attested"
  anti_drift_gate: true
---

# Sample Domain Feature Plan — Detailed Implementation Guide

## 1. How to Customize This Template
1. Copy `free-starter-sample/` to `.nb/plan/l1/<your-domain>/`.
2. Replace `domain_sample_feature` with your unique `plan_id`.
3. Update `dependencies.requires` (e.g. `master_parent_free_community` for Free tier, or additional predecessors on Team/Business/Enterprise).
4. List your emitted capabilities and contract paths under `plan_dag.emits`.
5. Keep `concise.md` <= 150 lines if targeting the Free tier (600 for Team, 2,000 for Business, unlimited for Enterprise).

## 2. Supported Plan Capabilities Covered
- **Layerable DAG Wiring**: `dependencies.requires`, `plan_dag.predecessors` + `consumes`, `successors`, `emits`
- **Uniform Header Governance**: `maturity`, `semantic_parity`, `autonomous_execution`, `plan_dag`
- **Lifecycle Hooks**: `pre_execution`, `post_execution`, `pre_merge_gate`
- **Wire Contracts & Invariants**: `specification_contracts.wire_contracts` & `invariant_rules`
- **Model Tiering**: `model_tiering_policy` with provider-agnostic fallback
