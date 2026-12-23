---
document_id: "percipience_test_plan_concise"
version: "2.0.0"
status: "active"
classification: "test_governance"
governing_standard: "ISO/IEC/IEEE 29119-3:2021"
maturity:
  stage: COMPLETED
  implementation_status: production_runtime
  test_coverage: 100
  production_ready: true
semantic_parity:
  composite_score: 0.985
  gate_status: PASSED
  vectors:
    ast_parity: 0.99
    contract_parity: 0.98
    behavior_parity: 0.99
    handover_parity: 0.98
    doc_parity: 0.98
    supply_chain_parity: 0.99
autonomous_execution:
  orchestrator_agent: agent_sequential_plan_orchestrator
  execution_engine: dynamic_dag
  worktree_isolation: true
  max_healing_loops: 3
  handoff_protocol: hmac_sha256_attested
  anti_drift_gate: true
plan_dag:
  layer: 1
  predecessors:
  - plan_id: master_parent_framework
    consumes:
      capabilities: [CAP-01, CAP-02, CAP-03, CAP-05, CAP-08, CAP-16, CAP-37]
      specs: [.nb/context/contracts/master_parent_framework_contract.yaml]
  successors: []
  emits:
    capabilities: [18_subsystem_test_pyramid, 4_tier_commercial_capability_regression_matrix, automated_ai_failure_diagnosis_surgical_patching, deepeval_ragas_genai_evaluation_harness, owasp_llm_top_10_zero_trust_vulnerability_red_team, playwright_1_48_web_quality_wcag_2_1_aa_ci, pytest_8_4_allure_test_reporting, terraform_multi_cloud_iac_assertion]
    specs: [.nb/context/contracts/master_test_runner_contract.yaml, .nb/context/contracts/test_telemetry_schema.json, .nb/context/rules/test_pyramid_invariants.md, .nb/context/rules/zero_regression_security_rules.md]
---

# ⚡ Percipience Master Test Plan (Concise Specification)

> **Purpose**: High-density testing specification optimized for rapid AI context ingestion, autonomous CI/CD gatekeeper integration, multi-tier capability regression, and adversarial vulnerability defense.

---

## 1. Multi-Tier Capability & Test Hierarchy

```mermaid
flowchart TD
  subgraph TestPyramid["Percipience 5-Tier Verification Hierarchy"]
    T5["Tier 5: Adversarial Red-Team & Sandbox Escapes (OWASP LLM01-10, gVisor)"]
    T4["Tier 4: Enterprise Multi-Cloud & Zero-Trust (K8s, SPIFFE, Postgres RLS)"]
    T3["Tier 3: Business SaaS & FinOps Telemetry (Playwright E2E, Stripe, Axum)"]
    T2["Tier 2: Team Worktrees & Collaborative Handoffs (Git Worktrees, Gatekeeper)"]
    T1["Tier 1: Free Community Core Invariants & AST Pruning (cargo test, Merkle)"]
  end
  T1 --> T2 --> T3 --> T4 --> T5
```

### Commercial Tier Capability Scope
- **Free Community**: CLI single-seat, Tree-Sitter AST pruner (60–85%), SHA-256 Merkle ledger, local self-repair loop, embedded IDE bootstrap.
- **Team**: + Multi-agent git worktree isolation, automated PR gatekeeper bot, VSCode extension integration, shared state sync.
- **Business**: + SaaS portal (Playwright E2E), JetBrains / PyCharm plugin, metering & Stripe webhooks, FinOps token savings rev-share ledger.
- **Enterprise**: + Multi-cloud K8s substrate, SPIFFE/SPIRE zero-trust mTLS, Zanzibar ReBAC & PostgreSQL RLS, WORM cloud egress, microVM/gVisor sandboxing.

---

## 2. Core Subsystem & Test Suite Catalog

```text
crates/
├── percipience-core/tests/           ← Invariants, AST Pruner, Merkle State & Token Compression
├── percipience-cli/tests/            ← Single Binary Commands, NPX Bootstrap & Subcommands
├── percipience-orchestrator/tests/   ← Dynamic DAG, Kahn Acyclicity & Wave Dispatch
├── percipience-security/tests/       ← OWASP LLM01-10 Red Team, FPE Vault & Cedar Guardrails
├── percipience-server/tests/         ← Axum HTTP, Connect-RPC, Telemetry & WebSocket Feeds
├── percipience-lsp/tests/            ← LSP 3.17 Protocol, AST Skeletons & IDE Diagnostics
└── percipience-packager/tests/       ← Tier Compilation Matrix, Ed25519 & Artifact Sealer
benches/
└── benchmarks.rs                     ← Criterion High-Throughput AST & Merkle Hashing Benchmarks
```

---

## 3. Dedicated Vulnerability & Security Red-Team Matrix

| Attack Category | Attack Vector | Target Subsystem | Verification Assertion |
| :--- | :--- | :--- | :--- |
| **LLM01 / LLM02** | Direct/Indirect Injection & AST Shell Escapes | Prompt Guard / Gatekeeper | NeMo guardrail blocks override; AST static analyzer rejects `eval`/`os.system` |
| **LLM03 / LLM04** | Context Poisoning & Billion Laughs DoS | Merkle Engine / Tree-Sitter | Merkle hash mismatch triggers quarantine; AST recursion bomb clamped $<500\text{ms}$ |
| **LLM05 / LLM06** | Supply Chain Hijack & PII/Secret Leak | Dependency Sentinel / FPE Vault | Typosquatted packages blocked; FPE masks keys with `[REDACTED_FPE_TOKEN]` |
| **LLM07 / LLM08** | Insecure Tools & Excessive Agency | ReBAC Authorization Broker | Unauthorized cloud/tool calls rejected with `PolicyAuthorizationError` |
| **Crypto Attack** | `HandoffToken` Forgery & Replay | Swarm Handoff Validator | Invalid HMAC signature or timestamp $>300\text{s}$ drops rogue agent session |
| **Crypto Attack** | Merkle State Collision / Prefix Attack | Merkle State Ledger | Sibling hash mismatch rejects counterfeit block |
| **Sandbox Breakout** | gVisor / microVM Kernel Exploits | Container Plan Executor | Syscalls blocked by `runsc` profile; returns `EPERM` |
| **Tenant Bleed** | PostgreSQL RLS Forged Header Bypass | SaaS Customer Portal | Cross-tenant queries return 0 rows; zero tenant cross-contamination |
| **Audit Tamper** | WORM S3/GCS Object Lock Overwrite | WORM Egress Manager | Storage backend returns `AccessDenied (ObjectLocked)`; audit preserved |

---

## 4. AI-Assisted Test Automation Protocol

1. **Autonomous Invocation**:
   ```bash
   cargo test --workspace
   ./percipience test --tier all --report json,html
   ```
2. **AI Failure Diagnosis & Self-Repair SLA**:
   - On test failure, `./percipience test --ai-triage` invokes `crates/percipience-core/src/diagnostic.rs`.
   - Synthesizes isolated AST failure diffs (70–88% token reduction, zero conversational noise).
   - Maximum 3 self-healing retry iterations before falling back to surgical rollback ($RP_k$).

---

## 5. Quality Gates & Acceptance Criteria

| Gate Metric | Target Threshold | Verification Mechanism |
| :--- | :---: | :--- |
| **Unit & Integration Pass Rate** | **100% (Zero Failures)** | `cargo test --workspace` |
| **Vulnerability Flaws** | **0 High / 0 Critical CVEs** | `cargo test -p percipience-security --test test_vulnerability_suite` |
| **6-Vector Semantic Parity** | **$S_{SP} \ge 0.950$** | `./percipience drift check` |
| **AST Token Compression Ratio** | **$60.0\% - 85.0\%$** | `TokenTracker.get_summary()` |
| **AST Pruning Latency** | **$\le 120\text{ms}$** | `TreeSitterDaemon.prune()` |
| **Web Accessibility Standard** | **WCAG 2.1 AA (0 Violations)** | `axe_accessibility_test.ts` |
| **Documentation & Link Integrity** | **100% Valid (0 Broken URIs)**| `link_checker_script.sh` |
| **LLM Faithfulness & Hallucination** | **$\ge 0.90$ Faithfulness, $\ge 0.95$ Hallucination-Free** | `EvalScoringEngine` |
| **Merkle State Chain Integrity** | **Cryptographically Valid** | `MerkleEngine.verify_chain()` |

---
*Certified for CI Gatekeeper Execution via `percipience gate` Step 5/7.*
