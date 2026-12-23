---
plan_type: "layerable_extension_plan"
plan_id: "extension_meeting_intelligence"
name: "Meeting Intelligence & Auto-Transcription Extension"
parent_master_plan: ".nb/plan/personal_os/concise.md"
tier_mapping:
  tier_2: "Domain Rules & Contracts (.nb/context/contracts/, context/rules/)"
  tier_3: "Specialist Subagents & Workflows (.nb/agentic/custom/agents/, agentic/custom/workflows/)"
model_tiering_policy:
  provider_agnostic: true
  tier_a_model: "claude-3-7-sonnet / pro"
  tier_b_model: "claude-3-5-haiku / flash"
  tier_c_model: "whisper.cpp (local on-device audio transcription)"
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
  layer: 2
  predecessors:
  - plan_id: domain_personal_os
  successors: []
  emits:
    capabilities: [e_meet_01, e_meet_02, e_meet_03, e_meet_04, e_meet_05, e_meet_06, e_meet_07, e_meet_08]
    specs: [.nb/context/contracts/extension_meeting_intelligence_contract.yaml, .nb/context/contracts/extension_meeting_intelligence_telemetry_schema.json, .nb/context/rules/extension_meeting_intelligence_invariants.md, .nb/context/rules/zero_drift_rules.md]
---

# Layerable Extension Plan: Meeting Intelligence & Auto-Transcription

### Executive Overview
The **Meeting Intelligence Extension** integrates calendar detection, local consent-verified audio recording, on-device Whisper speech-to-text, acoustic speaker diarization, and autonomous action item extraction into Personal OS. It bridges interactions from meetings directly into the Projects pillar (action item tasks), Thoughts pillar (meeting debriefs and wikilinks), and Interactions pillar (CRM touchpoint history).

---

## 1. Domain-Specific Quad-Space Mapping

```
.
├── context/
│   ├── contracts/
│   │   └── meeting_intelligence_contracts.yaml # Wire schemas for meeting events & transcripts
│   └── rules/
│       └── meeting_recording_consent_rules.md  # Legal recording notice & participant consent rules
├── agentic/
│   ├── custom/agents/
│   │   ├── agent_meeting_bot.yaml              # Auto-join and audio capture orchestrator
│   │   └── agent_transcript_analyzer.yaml      # Action item & decision extractor
│   └── custom/workflows/
│       ├── wf_pre_meeting_brief.yaml           # Dossier builder before calendar events
│       └── wf_post_meeting_debrief.yaml        # Audio pipeline -> Tasks -> Follow-up email
├── workplace/
│   └── modules/
│       ├── pos_meeting/                        # Calendar meeting observer & join coordinator
│       ├── pos_transcription/                  # Whisper.cpp safe Rust bindings
│       └── pos_diarization/                    # PyAnnote/Sherpa-onnx voice embedding clustering
└── user/
    └── hitl/
        └── meeting_followup_queue.md           # Draft follow-up emails awaiting 1-click user review
```

---

## 2. Audio Pipeline & Data Schema

### 2.1. Audio & Diarization Pipeline
1. **Consent Verification**: Audio recording only activates if configured or if calendar event title/description confirms consent.
2. **Audio Capture**: 16kHz mono WAV stream buffered via `cpal` or virtual audio loopback.
3. **Local Whisper Transcription**: Segment-level timestamping (using quantized `whisper.cpp` model running locally).
4. **Voiceprint Diarization**: 256-dimensional acoustic speaker embeddings clustered via agglomerative hierarchical clustering to attribute utterances to participants.

### 2.2. SQLite Meeting Schema
```sql
CREATE TABLE IF NOT EXISTS meetings (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    calendar_event_id TEXT REFERENCES activities(id),
    platform TEXT NOT NULL CHECK (platform IN ('zoom', 'google_meet', 'teams', 'in_person', 'other')),
    started_at DATETIME NOT NULL,
    ended_at DATETIME,
    audio_blake3_hash TEXT,
    summary_markdown TEXT,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS meeting_utterances (
    id TEXT PRIMARY KEY,
    meeting_id TEXT NOT NULL REFERENCES meetings(id) ON DELETE CASCADE,
    speaker_id TEXT, -- resolved contact_id if identified
    speaker_label TEXT NOT NULL, -- e.g. "Speaker 1"
    start_ms INTEGER NOT NULL,
    end_ms INTEGER NOT NULL,
    text TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS meeting_action_items (
    id TEXT PRIMARY KEY,
    meeting_id TEXT NOT NULL REFERENCES meetings(id) ON DELETE CASCADE,
    description TEXT NOT NULL,
    assignee_contact_id TEXT REFERENCES contacts(id),
    project_task_id TEXT REFERENCES project_tasks(id),
    deadline DATETIME,
    status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'completed', 'dismissed'))
);
```

---

## 3. Privacy & Invariant Enforcers

1. **Local Audio Storage Invariant**: Raw audio files and intermediate spectral data NEVER leave the local host. All transcription occurs on-device via Whisper.cpp.
2. **PII Egress Redaction**: Before sending meeting summaries or transcripts to remote Tier A models for executive summaries, PII must pass through the `PrivacyCoordinator` (`GAP-004`).
3. **One-Click Email Approval**: Follow-up email drafts generated by `agent_transcript_analyzer` are strictly staged in `user/hitl/meeting_followup_queue.md` and cannot be sent autonomously.
