---
schema_version: "3.0.0"
plan_type: "layerable_domain_plan"
plan_id: "domain_sample_feature"
name: "Sample Domain Feature Plan (Concise)"
parent_master_plan: ".nb/plan/master/parent-master-free-plan/concise.md"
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

# Sample Domain Feature Plan (Free-Tier Compatible, <= 150 Lines)

## 1. Goal & Scope
Define a minimal, domain-agnostic feature plan that layers cleanly onto `master_parent_free_community` (2 integrated plans total, <= 150 lines in `concise.md`).

## 2. Capabilities & Contracts
1. **`sample_api_capability`**: Public request/response interface defined in `.nb/context/contracts/sample_feature_contract.yaml`.
2. **`sample_data_capability`**: Idempotent state persistence and validation invariants in `.nb/context/rules/sample_feature_rule.md`.

## 3. Execution Flow
```mermaid
flowchart LR
    A[Formal Request] --> B[Contract Check]
    B --> C[Implement Feature]
    C --> D[Tests & Gatekeeper]
```

## 4. Verification & Acceptance
- Run `.nb/bin/percipience plan evaluate --target domain_sample_feature --tier free --enforce`
- Run `.nb/bin/percipience gate` and `.nb/bin/percipience audit`
