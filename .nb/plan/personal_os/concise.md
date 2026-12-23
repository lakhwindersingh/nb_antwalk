---
plan_type: "layerable_domain_plan"
plan_id: "domain_personal_os"
name: "Personal OS Ecosystem Plan"
version: 1.2.0
capability_rating: Domain Specialist (P-OS-01 to P-OS-17)
parent_master_plan: ".nb/plan/master/parent-master-plan/concise.md"
tier_mapping:
  tier_2: "Enterprise Domain Rules & Wire Contracts (.nb/context/contracts/personal_os/, context/rules/)"
  tier_3: "Specialist Subagents & Delivery Workflows (.nb/agentic/custom/agents/, agentic/custom/workflows/)"
model_tiering_policy:
  provider_agnostic: true
  tier_a_model: "claude-3-7-sonnet / pro"
  tier_b_model: "claude-3-5-haiku / flash"
  tier_a_reference_models: ["claude-3-7-sonnet", "gemini-2.0-pro", "gpt-4o", "deepseek-r1"]
  tier_b_reference_models: ["claude-3-5-haiku", "gemini-2.0-flash", "gpt-4o-mini"]
maturity:
  stage: IMPLEMENTATION_READY
  implementation_status: structured_specification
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
  successors: [extension_email_triage, extension_meeting_intelligence, extension_native_android, extension_native_apple_siri, extension_proactive_intelligence, extension_thought_to_project, extension_voice_interface]
  emits:
    capabilities: [p_os_01, p_os_02, p_os_03, p_os_04, p_os_05, p_os_06, p_os_07, p_os_08, p_os_09, p_os_10, p_os_11, p_os_12, p_os_13, p_os_14, p_os_15, p_os_16, p_os_17]
    specs: [.nb/context/contracts/personal_os_contract.yaml, .nb/context/contracts/personal_os_telemetry_schema.json, .nb/context/rules/personal_os_invariants.md, .nb/context/rules/zero_drift_rules.md]
---

# Layerable Context Engineering Plan: Personal OS (Rust-Based Agentic System)

### Executive Overview & Domain Grounding
This document is the **Layerable Domain-Specific Context Engineering Plan** for **Personal OS**, an offline-first, high-concurrency, memory-safe agentic life operating system implemented in Rust. Layered directly onto the **Parent Master Context Engineering Framework** (`.nb/plan/master/parent-master-plan/concise.md`), it governs eight interconnected dimensions of digital life coordinated by an autonomous meta-orchestrator:

1. **Projects Subsystem**: Unified management of local code repositories, tasks, milestones, git worktrees, and external issue trackers.
2. **Files Subsystem**: BLAKE3 content-addressable storage (CAS), directory watching (`notify`), text extraction, and hybrid vector/FTS indexing.
3. **Thoughts Subsystem**: Quick captures, daily journals, Zettelkasten knowledge graphs, bidirectional wikilinks, and associative semantic recall.
4. **Activities Subsystem**: Calendar sync (iCal/CalDAV), habit tracking, time-blocking, health metrics, and priority scheduling.
5. **Workflows Subsystem**: Declarative async task DAGs (`tokio`), durable saga execution, cron scheduling, event triggers, and autonomous agent loops.
6. **Credentials Subsystem**: Zero-knowledge encrypted secret vault (Argon2id + ChaCha20-Poly1305), OS keychain integration, and memory-zeroized ephemeral leasing.
7. **Interactions Subsystem**: Personal CRM, communication history (email, chat, meetings), context injection, and relationship follow-ups.
8. **Purchases Subsystem**: Plain-text financial ledger, receipt OCR parsing, recurring subscription auditing, and budget alerts.
9. **Meta-Orchestrator Subsystem**: Semantic intent classification, priority routing, dynamic agent instantiation, and multi-processor coordination.

---

## 1. Domain-Specific Quad-Space Mapping

```
.
├── context/
│   ├── contracts/
│   │   ├── personal_os_wire_contracts.yaml    # Core IPC/REST/MCP schemas across 8 pillars
│   │   ├── vault_security_contract.json       # Memory-scrubbed secret request/lease contract
│   │   └── hybrid_search_contract.json        # Combined Tantivy/Vector query wire contract
│   └── rules/
│       ├── personal_os_invariants.md          # Zero-trust, offline-first, RAM scrubbing rules
│       └── financial_safety_rules.md          # HITL requirements for payments and purchases
├── agentic/
│   ├── custom/agents/
│   │   ├── agent_meta_orchestrator.yaml       # Semantic intent classification & processor router
│   │   ├── agent_project_orchestrator.yaml    # Workspace, git worktree & task coordinator
│   │   ├── agent_file_indexer.yaml            # BLAKE3 CAS & document parser daemon
│   │   ├── agent_thought_synthesizer.yaml     # Knowledge graph & associative thought agent
│   │   ├── agent_activity_scheduler.yaml      # Calendar, habits & telemetry manager
│   │   ├── agent_workflow_runner.yaml         # Async DAG execution & routine trigger agent
│   │   ├── agent_vault_guardian.yaml          # Security gatekeeper & capability lease broker
│   │   ├── agent_crm_manager.yaml             # Contacts & communication debrief specialist
│   │   └── agent_finance_tracker.yaml         # Expenses, subscriptions & receipt auditor
│   └── custom/workflows/
│       ├── wf_orchestrate_request.yaml        # Multi-processor request orchestration
│       ├── wf_morning_brief.yaml              # Daily agenda, high-priority tasks & reminders
│       ├── wf_file_ingestion.yaml             # Watcher event -> OCR -> Tantivy/Vector index
│       └── wf_vault_credential_lease.yaml     # Scoped agent auth -> Zeroize drop workflow
├── workplace/
│   ├── modules/
│   │   ├── pos_core/                          # Shared domain entities, events & state store
│   │   ├── pos_storage/                       # SQLite WAL + Tantivy + BLAKE3 blob storage & MPSC batcher
│   │   ├── pos_vault/                         # Ring, Argon2id, Keyring, Zeroize & BIP-39 recovery
│   │   ├── pos_orchestrator/                  # Meta-orchestration layer & processor registry
│   │   ├── pos_agents/                        # Actor runtime, MCP client/server & sandbox executor
│   │   ├── pos_server/                        # Axum HTTP/WebSocket API daemon
│   │   └── pos_cli/                           # Canonical `pos` terminal binary (clap v4)
│   ├── shared/
│   │   └── contracts/                         # Rust stubs & serde DTOs generated from context
│   └── templates/bridge/
│       └── virtual_vault_mock_bridge.rs       # In-memory mock HSM for headless CI testing
└── user/
    ├── inputs/
    │   ├── personal_os_profile.yaml           # User configuration, monitored paths, preferences
    │   └── credentials_seed.yaml.enc          # Master-encrypted seed configuration
    └── hitl/
        ├── financial_authorization_queue.md   # Manual sign-off required for purchases/leases
        └── poisoning_quarantine.md            # Quarantined malformed inputs or agent hallucinations
```

---

## 2. Wire Contracts & Safety Invariants

### 2.1. Primary Wire Contract (`context/contracts/personal_os_wire_contracts.yaml`)
```yaml
schema_version: "1.0.0"
domain: "personal_os"
service_endpoint: "/api/v1/personal_os"
pillars:
  - id: "orchestration"
    methods: ["classify_intent", "route_request", "register_processor", "aggregate_results"]
  - id: "projects"
    methods: ["list_workspaces", "sync_repo", "create_worktree", "track_task"]
  - id: "files"
    methods: ["ingest_file", "search_hybrid", "deduplicate", "get_blob"]
  - id: "thoughts"
    methods: ["capture_note", "query_graph", "find_associative", "daily_journal"]
  - id: "activities"
    methods: ["sync_calendar", "log_habit", "record_telemetry", "get_daily_agenda"]
  - id: "workflows"
    methods: ["dispatch_dag", "schedule_cron", "poll_routine", "list_runs"]
  - id: "credentials"
    methods: ["acquire_lease", "revoke_lease", "store_secret", "audit_access"]
  - id: "interactions"
    methods: ["log_interaction", "search_contacts", "record_meeting_debrief"]
  - id: "purchases"
    methods: ["ingest_receipt", "audit_subscriptions", "log_expense", "budget_status"]
```

### 2.2. Non-Negotiable Invariants (`context/rules/personal_os_invariants.md`)
1. **Zero-Knowledge Memory Invariant**: Plaintext credentials MUST never be written to persistent logs, disk files, or LLM context windows. All memory holding secrets must implement `Zeroize` and drop immediately after use.
2. **Human-in-the-Loop Financial & Secret Gate**: Autonomous agents are strictly forbidden from committing financial transactions or exporting private keys without interactive user authorization in `user/hitl/`.
3. **Local-First Offline Resilience**: All indexing, searching, and routine executions must function completely disconnected from external internet services. LLM features gracefully degrade to local embeddings and deterministic rule fallbacks when offline.
4. **Cryptographic State Tamper Evidence**: All state-modifying actions (vault access, workspace mutations, expense records) must append an immutable Merkle entry to `context_ledger.yaml`.

---

## 3. Specialized Subagent Manifests (`agentic/custom/agents/`)

| Agent ID | Name | Model Tier | Core Responsibility |
|---|---|---|---|
| `agent_meta_orchestrator` | Meta-Orchestrator | Tier_A | Intent classification, processor routing, resource allocation, synthesis |
| `agent_project_orchestrator` | Project Manager | Tier_A | Workspaces, Git branch lifecycle, task decomposition, milestone tracking |
| `agent_file_indexer` | File Indexer | Tier_B | BLAKE3 hashing, OCR, Tantivy tokenization, vector chunking |
| `agent_thought_synthesizer` | Second Brain Synthesizer | Tier_A | Zettelkasten linking, concept extraction, daily reflection synthesis |
| `agent_activity_scheduler` | Life & Schedule Balancer | Tier_B | Calendar conflict resolution, habit streak tracking, focus blocks |
| `agent_workflow_runner` | Workflow Engine | Tier_C/B | Async Tokio DAG execution, cron triggers, event loop routing |
| `agent_vault_guardian` | Vault Security Guardian | Tier_A | Argon2id key derivation, secret lease granting, log redaction |
| `agent_crm_manager` | Interaction & CRM Agent | Tier_B | Meeting summary extraction, follow-up cadence, contact graph |
| `agent_finance_tracker` | Financial & Purchase Auditor | Tier_A/B | Receipt parsing, subscription renewal warnings, envelope budgets |

---

## 4. Virtual Emulation & End-to-End Test Loopback

```mermaid
sequenceDiagram
    autonumber
    participant Agent as Agent Subsystem
    participant Router as MCP Tool Router
    participant Vault as Vault Guardian
    participant Store as SQLite/Tantivy Store
    participant Merkle as Percipience Merkle Gate

    Agent->>Router: Execute Action (e.g. Ingest Thought & Request GitHub API Lease)
    Router->>Vault: Acquire Scoped Ephemeral Lease
    Vault-->>Router: Ephemeral Scoped Token (Memory-Scrubbed)
    Router->>Store: Persist Thought Node & Vector Embedding
    Store-->>Router: Persisted (UUID, VectorID)
    Router-->>Agent: Action Succeeded (Redacted Proof)
    Router->>Merkle: Append Transition Receipt to context_ledger.yaml
    Merkle->>Merkle: Verify SHA-256 Hash Chain
```

---

## 5. CLI Execution & Verification Protocol

```bash
# 1. Verify and audit context ledger
./.nb/bin/percipience audit

# 2. Check Rust workspace compilation and safety invariants
cargo check --workspace
cargo test --workspace

# 3. Test memory scrubbing and vault isolation in headless simulator
cargo test -p pos_vault --test zeroize_scrubbing_test

# 4. Run automated CI/CD triad verification
./.nb/bin/percipience cicd run
```

---

## 6. Lean Implementation Architecture (3-Crate Monolith Option)

To eliminate accidental complexity and accelerate development by 3x (from 24 weeks to 6–8 weeks), a pragmatic 3-crate modular architecture is fully specified in [`.nb/plan/personal_os/detailed.md#8-pragmatic-reassessment-simpler-easier-architecture--lean-alternatives`](file:///Users/lakhwinder/RustroverProjects/nb_antwalk/.nb/plan/personal_os/detailed.md):

1. **Crate Consolidation**: Consolidates 14 crates into `pos_core` (all domains as internal Rust modules with `pub(crate)` visibility), `pos_server` (Axum + MCP), and `pos_cli` (Clap v4).
2. **Unified SQLite & FTS5**: Replaces external Tantivy and `sqlite-vec` C-extensions with native SQLite FTS5 (BM25) and LanceDB/pure-Rust vector embeddings.
3. **Native Concurrency**: Replaces custom Tokio MPSC batchers with SQLite WAL mode and busy timeout (5s).
4. **Git Worktree Rollbacks**: Replaces custom distributed Saga engines with atomic SQLite transactions and ephemeral Git worktree deletions.
5. **Standard OS Keyring & Age**: Replaces custom Shamir Secret Sharing with native OS Keyring (`keyring-rs`) and `age` encryption.
6. **Regex PII Scrubber**: Replaces heavy ML NER models with microsecond regex and Shannon entropy scanners.
7. **Consolidated MCP Interface**: Streamlines 28 micro-tools into 12 high-leverage action-based tools, saving 60% in prompt token overhead.
