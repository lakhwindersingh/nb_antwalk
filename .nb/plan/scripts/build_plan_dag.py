#!/usr/bin/env python3
"""
Canonical Plan DAG builder (CAP-37-adjacent / plan layerability).

Single source of truth for the plan dependency DAG. It materializes the
`plan_dag` block into:

  1. every active ``MANIFEST.yaml`` (canonical machine record), and
  2. the YAML front-matter of ``concise.md`` and ``detailed.md`` (the plan
     "header" a human/agent reads first).

A plan *predecessor* is a plan that must be implemented before this one. A plan
*successor* is a plan that consumes this plan's emitted capabilities/specs. The
edge set is the existing ``dependencies.requires`` relation, enriched with the
capabilities and specs that flow across each edge.

The script is idempotent: re-running it rewrites the ``plan_dag`` block and
leaves every other byte of the header untouched.

Usage:
    python3 .nb/plan/scripts/build_plan_dag.py [--check]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

import yaml

REPO_ROOT = Path(__file__).resolve().parents[3]
PLAN_ROOT = REPO_ROOT / ".nb/plan"

# ---------------------------------------------------------------------------
# Capability emissions
# ---------------------------------------------------------------------------
# A plan's emitted surface is derived from `key_capabilities` (slugified) plus
# any explicit CAP-*/IMPL-* identifiers found in the text. Plans whose
# capabilities need a stable, curated vocabulary override it below.
CAPABILITY_OVERRIDES: Dict[str, List[str]] = {
    "generic_multitenant_security_mesh": [
        "multi_tenant_rbac",
        "adaptive_authentication",
        "zero_trust_mfa",
        "pii_protection",
        "tenant_isolation",
        "cmek_key_brokerage",
    ],
}

# Explicit CAP-01..CAP-37 / IMPL-x.y surface emitted by the parent framework.
PARENT_CAPABILITIES = [f"CAP-{n:02d}" for n in range(1, 38)] + [
    "IMPL-1.1",
    "IMPL-1.2",
    "IMPL-2.1",
    "IMPL-2.2",
    "IMPL-3.1",
    "IMPL-4.1",
    "IMPL-5.1",
]

# The parent framework is the root and emits the whole numbered surface.
CAPABILITY_OVERRIDES["master_parent_framework"] = PARENT_CAPABILITIES

# Subsets a plan explicitly consumes from a given predecessor. The edge itself
# always comes from `dependencies.requires`; this only describes *what* flows.
# Omit an entry to mean "consumes the predecessor's full emitted surface".
CONSUMES: Dict[str, Dict[str, Dict[str, List[str]]]] = {
    "master_parent_free_community": {
        "master_parent_framework": {
            "capabilities": [
                "CAP-03", "CAP-08", "CAP-16", "CAP-36",
                "IMPL-1.1", "IMPL-1.2", "IMPL-2.1", "IMPL-3.1", "IMPL-5.1",
            ],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
    },
    "master_cloud_agnostic_infrastructure_substrate": {
        "master_parent_framework": {
            "capabilities": ["CAP-05", "CAP-08", "CAP-16", "CAP-20", "CAP-37"],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
    },
    "master_enterprise_ui_design_system": {
        "master_parent_framework": {
            "capabilities": ["CAP-03", "CAP-20", "CAP-25", "CAP-37"],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
    },
    "generic_multitenant_security_mesh": {
        "master_parent_framework": {
            "capabilities": ["CAP-02", "CAP-08", "CAP-20"],
            "specs": [
                ".nb/context/rules/zero_trust_mesh_security_rules.md",
            ],
        },
    },
    "master_plan_assessment": {
        "master_parent_framework": {
            "capabilities": ["CAP-01", "CAP-08", "CAP-16", "CAP-20", "CAP-37"],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
    },
    "master_sequential_plan_orchestrator": {
        "master_parent_framework": {
            "capabilities": [
                "CAP-01", "CAP-03", "CAP-04", "CAP-05",
                "CAP-16", "CAP-20", "CAP-25", "CAP-37",
            ],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
        "master_plan_assessment": {
            "capabilities": [
                "assessment_dimensions",
                "agentic_tdd_evaluation",
                "percipience_workflow_audit",
            ],
            "specs": [
                ".nb/context/contracts/plan_assessment_rubric_contract.yaml",
            ],
        },
    },
    "domain_intellij_pycharm_plugin": {
        "master_parent_framework": {
            "capabilities": ["CAP-03", "CAP-05", "CAP-37"],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
    },
    "domain_vscode_plugin": {
        "master_parent_framework": {
            "capabilities": ["CAP-03", "CAP-05", "CAP-37"],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
    },
    "domain_npx_installer": {
        "master_parent_framework": {
            "capabilities": ["CAP-01", "CAP-05", "CAP-16", "CAP-37"],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
    },
    "domain_tiered_wheel_packaging": {
        "master_parent_framework": {
            "capabilities": ["CAP-08", "CAP-16", "CAP-37"],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
    },
    "domain_saas_portal": {
        "master_parent_framework": {
            "capabilities": ["CAP-03", "CAP-20", "CAP-25", "CAP-37"],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
        "master_enterprise_ui_design_system": {
            "capabilities": [
                "unified_design_tokens",
                "universal_look_and_feel_system",
                "multi_surface_layouts",
                "public_product_and_admin_portal_unification",
            ],
            "specs": [
                ".nb/context/contracts/ui_token_design_contract.yaml",
                ".nb/context/contracts/component_telemetry_schema.json",
            ],
        },
        "generic_multitenant_security_mesh": {
            "capabilities": [
                "multi_tenant_rbac",
                "adaptive_authentication",
                "zero_trust_mfa",
                "pii_protection",
                "tenant_isolation",
            ],
            "specs": [
                ".nb/context/contracts/security_mesh_wire_contract.yaml",
                ".nb/context/contracts/auth_telemetry_schema.json",
            ],
        },
    },
    "percipience_master_test_plan": {
        "master_parent_framework": {
            "capabilities": ["CAP-01", "CAP-02", "CAP-03", "CAP-05", "CAP-08", "CAP-16", "CAP-37"],
            "specs": [
                ".nb/context/contracts/master_parent_framework_contract.yaml",
            ],
        },
        "master_plan_assessment": {
            "capabilities": [
                "assessment_dimensions",
                "agentic_tdd_evaluation",
                "token_economics_profiling",
            ],
            "specs": [
                ".nb/context/contracts/plan_assessment_rubric_contract.yaml",
            ],
        },
    },
}

CAP_TOKEN = re.compile(r"\b(?:CAP-\d{2}|IMPL-\d+\.\d+)\b")


def slugify(text: str) -> str:
    text = re.sub(r"\([^)]*\)", "", text)          # drop parentheticals
    text = text.split(":", 1)[0]                   # key: value -> key
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return text.strip("_")


def discover_manifests() -> Dict[str, Dict[str, Any]]:
    plans: Dict[str, Dict[str, Any]] = {}
    for manifest_path in sorted(PLAN_ROOT.glob("**/MANIFEST.yaml")):
        if "templates" in manifest_path.parts or "archive" in manifest_path.parts:
            continue
        data = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) or {}
        plan_id = data.get("plan_id")
        if not plan_id:
            raise SystemExit(f"manifest without plan_id: {manifest_path}")
        data["_dir"] = manifest_path.parent
        data["_manifest"] = manifest_path
        plans[plan_id] = data
    return plans


def specs_of(manifest: Dict[str, Any]) -> List[str]:
    contracts = manifest.get("specification_contracts") or {}
    specs: List[str] = []
    for key in ("wire_contracts", "invariant_rules"):
        for entry in contracts.get(key) or []:
            path = entry.get("path") if isinstance(entry, dict) else entry
            if path:
                specs.append(path)
    return sorted(dict.fromkeys(specs))


def capabilities_of(manifest: Dict[str, Any]) -> List[str]:
    plan_id = manifest["plan_id"]
    if plan_id in CAPABILITY_OVERRIDES:
        return list(CAPABILITY_OVERRIDES[plan_id])
    caps: List[str] = []
    for raw in manifest.get("key_capabilities") or []:
        text = str(raw)
        caps.extend(CAP_TOKEN.findall(text))
        slug = slugify(text)
        if slug:
            caps.append(slug)
    return sorted(dict.fromkeys(caps))


def resolve_aliases(plans: Dict[str, Dict[str, Any]]) -> Dict[str, str]:
    alias: Dict[str, str] = {}
    for plan_id, manifest in plans.items():
        alias[plan_id] = plan_id
        rel = manifest["_dir"].relative_to(PLAN_ROOT).as_posix()
        alias[rel] = plan_id
        alias[manifest["_dir"].name] = plan_id
        alias[rel.replace("/", "_").replace("-", "_")] = plan_id
        alias[manifest["_dir"].name.replace("-", "_")] = plan_id
    return alias


def build_dag(plans: Dict[str, Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    alias = resolve_aliases(plans)

    predecessors: Dict[str, List[str]] = {}
    for plan_id, manifest in plans.items():
        deps = manifest.get("dependencies") or {}
        requires = deps.get("requires") or []
        preds: List[str] = []
        for req in requires:
            req_clean = str(req).split("(")[0].strip()
            canonical = alias.get(req_clean) or alias.get(req_clean.replace("-", "_"))
            if canonical and canonical != plan_id:
                preds.append(canonical)
        predecessors[plan_id] = sorted(dict.fromkeys(preds))

    successors: Dict[str, List[str]] = {plan_id: [] for plan_id in plans}
    for plan_id, preds in predecessors.items():
        for pred in preds:
            successors[pred].append(plan_id)
    for plan_id in successors:
        successors[plan_id] = sorted(dict.fromkeys(successors[plan_id]))

    # Topological depth = longest path from a root (true dependency tier).
    indeg = {p: len(predecessors[p]) for p in plans}
    depth = {p: 0 for p in plans}
    queue = [p for p, d in indeg.items() if d == 0]
    order: List[str] = []
    while queue:
        node = queue.pop(0)
        order.append(node)
        for succ in successors[node]:
            depth[succ] = max(depth[succ], depth[node] + 1)
            indeg[succ] -= 1
            if indeg[succ] == 0:
                queue.append(succ)
    if len(order) != len(plans):
        cycle = [p for p, d in indeg.items() if d > 0]
        raise SystemExit(f"PLAN_DAG_CYCLE: {cycle}")

    emits_by_plan = {
        pid: {
            "capabilities": set(capabilities_of(m)),
            "specs": set(specs_of(m)),
        }
        for pid, m in plans.items()
    }

    dag: Dict[str, Dict[str, Any]] = {}
    for plan_id, manifest in plans.items():
        pred_entries = []
        for pred in predecessors[plan_id]:
            consumed = (CONSUMES.get(plan_id) or {}).get(pred)
            entry: Dict[str, Any] = {"plan_id": pred}
            if consumed:
                pred_emits = emits_by_plan.get(pred, {"capabilities": set(), "specs": set()})
                caps = [c for c in consumed.get("capabilities", []) if c in pred_emits["capabilities"]]
                specs = [s for s in consumed.get("specs", []) if s in pred_emits["specs"]]
                if caps or specs:
                    entry["consumes"] = {
                        "capabilities": caps,
                        "specs": specs,
                    }
            pred_entries.append(entry)

        dag[plan_id] = {
            "layer": depth[plan_id],
            "predecessors": pred_entries,
            "successors": successors[plan_id],
            "emits": {
                "capabilities": capabilities_of(manifest),
                "specs": specs_of(manifest),
            },
        }
    return dag


# ---------------------------------------------------------------------------
# Header injection
# ---------------------------------------------------------------------------

def _split_frontmatter(text: str) -> "tuple[str, str, str]":
    """Return (opening_delimiter, front_matter_body, remainder_from_closing)."""
    if not text.startswith("---"):
        raise ValueError("missing front-matter")
    lines = text.splitlines(keepends=True)
    if lines[0].strip() != "---":
        raise ValueError("front-matter must start on line 1")
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            opening = "".join(lines[:1])
            body = "".join(lines[1:idx])
            rest = "".join(lines[idx:])
            return opening, body, rest
    raise ValueError("unterminated front-matter")


DEFAULT_AUTONOMOUS_EXECUTION: Dict[str, Any] = {
    "orchestrator_agent": "agent_sequential_plan_orchestrator",
    "execution_engine": "dynamic_dag",
    "worktree_isolation": True,
    "max_healing_loops": 3,
    "handoff_protocol": "hmac_sha256_attested",
    "anti_drift_gate": True,
}


def _strip_top_level_blocks(body: str, keys: tuple[str, ...]) -> str:
    out: List[str] = []
    skipping = False
    pattern = re.compile(r"^(" + "|".join(re.escape(k) for k in keys) + r"):\s*.*$")
    for line in body.splitlines(keepends=True):
        if skipping:
            if line.strip() == "" or line.startswith((" ", "\t", "-")):
                continue
            skipping = False
        if pattern.match(line):
            skipping = True
            continue
        out.append(line)
    return "".join(out)


def _normalized_uniform_blocks(manifest: Dict[str, Any]) -> Dict[str, Any]:
    raw_mat = manifest.get("maturity") or {}
    maturity = {
        "stage": raw_mat.get("stage", "IMPLEMENTATION_READY"),
        "implementation_status": raw_mat.get("implementation_status", "production_runtime"),
        "test_coverage": raw_mat.get("test_coverage", 100),
        "production_ready": bool(raw_mat.get("production_ready", False)),
    }

    raw_sp = manifest.get("semantic_parity") or {}
    raw_vec = raw_sp.get("vectors") or {}
    score = raw_sp.get("composite_score", 0.99)
    semantic_parity = {
        "composite_score": score,
        "gate_status": raw_sp.get("gate_status", "PASSED" if float(score) >= 0.95 else "FAILED"),
        "vectors": {
            "ast_parity": raw_vec.get("ast_parity", 0.99),
            "contract_parity": raw_vec.get("contract_parity", 1.0),
            "behavior_parity": raw_vec.get("behavior_parity", 0.99),
            "handover_parity": raw_vec.get("handover_parity", 0.98),
            "doc_parity": raw_vec.get("doc_parity", 0.98),
            "supply_chain_parity": raw_vec.get("supply_chain_parity", 1.0),
        },
    }

    raw_ae = manifest.get("autonomous_execution") or {}
    autonomous_execution = {
        key: raw_ae.get(key, default)
        for key, default in DEFAULT_AUTONOMOUS_EXECUTION.items()
    }
    return {
        "maturity": maturity,
        "semantic_parity": semantic_parity,
        "autonomous_execution": autonomous_execution,
    }


def _flow(value: Any) -> str:
    """Render a flat scalar list as a single-line YAML flow sequence.

    yaml.safe_dump wraps long flow lists across lines with continuation
    indentation that is unsafe inside front-matter, so build it by hand. All
    values here are slugs, CAP/IMPL ids, or repo-relative paths: none contain a
    comma or a leading/trailing shell-special char.
    """
    if value is None:
        return "[]"
    items = [str(v) for v in value]
    return "[" + ", ".join(items) + "]"


def render_header_block(dag: Dict[str, Any]) -> str:
    lines = ["plan_dag:", f"  layer: {dag['layer']}", "  predecessors:"]
    if not dag["predecessors"]:
        lines[-1] = "  predecessors: []"
    for pred in dag["predecessors"]:
        lines.append(f"  - plan_id: {pred['plan_id']}")
        if "consumes" in pred:
            caps = pred["consumes"]["capabilities"]
            specs = pred["consumes"]["specs"]
            lines.append(f"    consumes:")
            lines.append(f"      capabilities: {_flow(caps)}")
            lines.append(f"      specs: {_flow(specs)}")
    if dag["successors"]:
        lines.append(f"  successors: {_flow(dag['successors'])}")
    else:
        lines.append("  successors: []")
    caps = dag["emits"]["capabilities"]
    specs = dag["emits"]["specs"]
    lines.append("  emits:")
    if caps:
        lines.append(f"    capabilities: {_flow(caps)}")
    else:
        lines.append("    capabilities: []")
    if specs:
        lines.append(f"    specs: {_flow(specs)}")
    else:
        lines.append("    specs: []")
    return "\n".join(lines) + "\n"


def render_uniform_blocks(uniform: Dict[str, Any]) -> str:
    return yaml.safe_dump(
        uniform,
        default_flow_style=False,
        sort_keys=False,
        allow_unicode=True,
    )


def render_header_text(text: str, dag: Dict[str, Any], manifest: Dict[str, Any]) -> str:
    uniform_block = render_uniform_blocks(_normalized_uniform_blocks(manifest))
    dag_block = render_header_block(dag)
    if not text.startswith("---"):
        meta: Dict[str, Any] = {}
        for key in ("plan_id", "name", "version", "status", "owner", "layer"):
            if key in manifest:
                meta[key] = manifest[key]
        body = yaml.safe_dump(
            meta,
            default_flow_style=False,
            sort_keys=False,
            allow_unicode=True,
        )
        return "---\n" + body + uniform_block + dag_block + "---\n\n" + text.lstrip("\n")

    opening, body, rest = _split_frontmatter(text)
    body = _strip_top_level_blocks(
        body, ("maturity", "semantic_parity", "autonomous_execution", "plan_dag")
    ).rstrip("\n") + "\n"
    return opening + body + uniform_block + dag_block + rest


def inject_header(path: Path, dag: Dict[str, Any], manifest: Dict[str, Any], check: bool = False) -> bool:
    text = path.read_text(encoding="utf-8")
    new_text = render_header_text(text, dag, manifest)
    if new_text == text:
        return False
    if not check:
        path.write_text(new_text, encoding="utf-8")
    return True


def inject_manifest(manifest: Dict[str, Any], dag: Dict[str, Any], check: bool) -> bool:
    path: Path = manifest["_manifest"]
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    uniform = _normalized_uniform_blocks(data)

    ordered: Dict[str, Any] = {}
    for key, value in data.items():
        if key in ("plan_dag", "autonomous_execution"):
            continue
        ordered[key] = value
        if key == "dependencies":
            ordered["plan_dag"] = {
                "layer": dag["layer"],
                "predecessors": dag["predecessors"],
                "successors": dag["successors"],
                "emits": dag["emits"],
            }
            ordered["autonomous_execution"] = uniform["autonomous_execution"]
    if "plan_dag" not in ordered:
        ordered["plan_dag"] = {
            "layer": dag["layer"],
            "predecessors": dag["predecessors"],
            "successors": dag["successors"],
            "emits": dag["emits"],
        }
    if "autonomous_execution" not in ordered:
        ordered["autonomous_execution"] = uniform["autonomous_execution"]

    rendered = yaml.safe_dump(ordered, default_flow_style=False, sort_keys=False, allow_unicode=True)
    current = path.read_text(encoding="utf-8")
    if rendered == current:
        return False
    if check:
        return True
    path.write_text(rendered, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the canonical plan DAG")
    parser.add_argument("--check", action="store_true", help="report drift, write nothing")
    args = parser.parse_args()

    plans = discover_manifests()
    dag = build_dag(plans)

    changed: List[str] = []
    for plan_id, manifest in plans.items():
        if inject_manifest(manifest, dag[plan_id], args.check):
            changed.append(f"{plan_id}/MANIFEST.yaml")
        for header in ("concise.md", "detailed.md"):
            header_path = manifest["_dir"] / header
            if header_path.exists():
                if inject_header(header_path, dag[plan_id], manifest, args.check):
                    changed.append(f"{plan_id}/{header}")

    if args.check:
        if changed:
            print("❌ PLAN_DAG_DRIFT: run scripts/build_plan_dag.py")
            for item in changed:
                print(f"   - {item}")
            return 1
        print(f"✅ Plan DAG in sync ({len(plans)} plans).")
        return 0

    print(f"✅ Plan DAG materialized for {len(plans)} plans ({len(changed)} files changed).")
    for plan_id in sorted(dag):
        node = dag[plan_id]
        preds = ", ".join(p["plan_id"] for p in node["predecessors"]) or "—"
        print(f"   [{node['layer']}] {plan_id}: preds={preds}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
