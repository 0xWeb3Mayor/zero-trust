#!/usr/bin/env python3
"""Generate a Zero Trust AI agent assessment from an inventory JSON file."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


FOUNDATION = "foundation"
ENTERPRISE = "enterprise"
ADVANCED = "advanced"

TIER_ORDER = {FOUNDATION: 1, ENTERPRISE: 2, ADVANCED: 3}

CONTROL_CATALOG: dict[str, dict[str, list[str]]] = {
    "identity": {
        FOUNDATION: ["unique_cryptographic_identity"],
        ENTERPRISE: ["certificate_lifecycle"],
        ADVANCED: ["hardware_attestation"],
    },
    "credentials": {
        FOUNDATION: ["short_lived_scoped_tokens", "no_embedded_static_secrets"],
        ENTERPRISE: [],
        ADVANCED: ["hardware_bound_credentials"],
    },
    "access": {
        FOUNDATION: ["deny_by_default", "tool_allowlist", "least_privilege_roles"],
        ENTERPRISE: ["abac"],
        ADVANCED: ["jit_access"],
    },
    "isolation": {
        FOUNDATION: ["identity_based_isolation"],
        ENTERPRISE: ["sandboxed_execution"],
        ADVANCED: ["confidential_computing"],
    },
    "observability": {
        FOUNDATION: ["logs_tool_data_external", "request_trace_ids"],
        ENTERPRISE: ["immutable_audit_trails", "distributed_tracing"],
        ADVANCED: ["siem_streaming"],
    },
    "monitoring": {
        FOUNDATION: ["manual_behavior_baseline", "automated_first_pass_triage"],
        ENTERPRISE: ["statistical_anomaly_detection", "automatic_containment"],
        ADVANCED: [],
    },
    "input_output": {
        FOUNDATION: [
            "input_schema_and_length_validation",
            "untrusted_content_delimiting",
            "sensitive_output_filtering",
        ],
        ENTERPRISE: ["prompt_injection_pattern_filtering"],
        ADVANCED: ["human_approval_high_risk"],
    },
    "integrity_recovery": {
        FOUNDATION: ["version_controlled_config", "documented_rollback"],
        ENTERPRISE: ["signed_config", "automated_rollback"],
        ADVANCED: [],
    },
    "memory": {
        FOUNDATION: ["memory_isolation", "retention_ttl"],
        ENTERPRISE: ["source_attribution", "context_integrity_validation", "rollback_or_quarantine"],
        ADVANCED: [],
    },
    "governance": {
        FOUNDATION: ["acceptable_use_policy", "agent_incident_response"],
        ENTERPRISE: ["cross_functional_review"],
        ADVANCED: ["pipeline_policy_checks"],
    },
}

LABELS = {
    "unique_cryptographic_identity": "Unique cryptographic identity per agent",
    "certificate_lifecycle": "Certificate lifecycle management",
    "hardware_attestation": "Hardware-backed identity and attestation",
    "short_lived_scoped_tokens": "Short-lived scoped tokens",
    "no_embedded_static_secrets": "No embedded static secrets",
    "hardware_bound_credentials": "Hardware-bound credentials",
    "deny_by_default": "Deny-by-default authorization",
    "tool_allowlist": "Explicit tool allowlist",
    "least_privilege_roles": "Least-privilege roles",
    "abac": "Attribute-based access control",
    "jit_access": "JIT/JEA access",
    "identity_based_isolation": "Identity-based isolation",
    "sandboxed_execution": "Sandboxed execution",
    "confidential_computing": "Confidential computing or hardware isolation",
    "logs_tool_data_external": "Logs for tool calls, data access, and external communications",
    "request_trace_ids": "Request IDs/traces across agent actions",
    "immutable_audit_trails": "Immutable audit trails",
    "distributed_tracing": "Distributed tracing",
    "siem_streaming": "SIEM streaming/correlation",
    "manual_behavior_baseline": "Documented expected behavior baseline",
    "automated_first_pass_triage": "Automated first-pass alert triage",
    "statistical_anomaly_detection": "Statistical anomaly detection",
    "automatic_containment": "Automatic containment for high-confidence threats",
    "input_schema_and_length_validation": "Input schema and length validation",
    "prompt_injection_pattern_filtering": "Prompt-injection pattern filtering",
    "untrusted_content_delimiting": "Untrusted-content delimiting/spotlighting",
    "sensitive_output_filtering": "Sensitive-output filtering",
    "human_approval_high_risk": "Human approval for high-risk actions",
    "version_controlled_config": "Version-controlled agent configuration",
    "signed_config": "Signed configuration/deployment verification",
    "documented_rollback": "Documented rollback",
    "automated_rollback": "Automated rollback with health checks",
    "memory_isolation": "Memory isolation",
    "source_attribution": "Memory/RAG source attribution",
    "context_integrity_validation": "Context integrity validation",
    "retention_ttl": "Retention/TTL policy",
    "rollback_or_quarantine": "Memory rollback or quarantine",
    "acceptable_use_policy": "Acceptable-use policy",
    "agent_incident_response": "Agent incident-response procedure",
    "cross_functional_review": "Cross-functional governance review",
    "pipeline_policy_checks": "Automated policy checks in pipelines",
}


def normalize_tier(value: str | None) -> str:
    if not value:
        return ENTERPRISE
    value = value.strip().lower()
    if value not in TIER_ORDER:
        raise ValueError(f"Unknown tier {value!r}. Expected foundation, enterprise, or advanced.")
    return value


def required_controls_for_tier(family: str, tier: str) -> list[str]:
    required: list[str] = []
    for candidate, rank in TIER_ORDER.items():
        if rank <= TIER_ORDER[tier]:
            required.extend(CONTROL_CATALOG[family].get(candidate, []))
    return required


def control_state(value: Any) -> str:
    if value is True:
        return "met"
    if value is False:
        return "missing"
    if value in (None, "", [], {}):
        return "unknown"
    if isinstance(value, str) and value.lower() in {"partial", "planned", "in_progress"}:
        return "partial"
    return "met" if bool(value) else "unknown"


def assess_family(controls: dict[str, Any], family: str, tier: str) -> dict[str, Any]:
    family_values = controls.get(family, {})
    required = required_controls_for_tier(family, tier)
    rows = []
    counts = {"met": 0, "partial": 0, "missing": 0, "unknown": 0}
    for key in required:
        state = control_state(family_values.get(key))
        counts[state] += 1
        rows.append({"control": key, "label": LABELS.get(key, key), "status": state})

    if counts["missing"]:
        status = "missing"
    elif counts["unknown"] or counts["partial"]:
        status = "partial"
    else:
        status = "met"

    return {"family": family, "status": status, "counts": counts, "rows": rows}


def load_inventory(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("Inventory must be a JSON object.")
    if "controls" not in data or not isinstance(data["controls"], dict):
        raise ValueError("Inventory must contain a controls object.")
    return data


def risk_level(results: list[dict[str, Any]], target_tier: str, regulated_data: list[str]) -> str:
    missing_foundation = 0
    missing_total = 0
    for result in results:
        for row in result["rows"]:
            if row["status"] == "missing":
                missing_total += 1
                if row["control"] in required_controls_for_tier(result["family"], FOUNDATION):
                    missing_foundation += 1
    if missing_foundation >= 3 or (regulated_data and missing_foundation):
        return "High"
    if missing_total >= 5 or target_tier == ADVANCED:
        return "Medium"
    return "Low"


def markdown_report(inventory: dict[str, Any]) -> str:
    target_tier = normalize_tier(inventory.get("target_tier"))
    controls = inventory["controls"]
    regulated_data = inventory.get("regulated_data") or []
    if not isinstance(regulated_data, list):
        regulated_data = [str(regulated_data)]

    results = [assess_family(controls, family, target_tier) for family in CONTROL_CATALOG]
    risk = risk_level(results, target_tier, regulated_data)
    agent_name = inventory.get("name", "Unnamed agent")

    lines: list[str] = []
    lines.append(f"# Zero Trust AI Agent Assessment: {agent_name}")
    lines.append("")
    lines.append(f"- Target maturity: {target_tier.title()}")
    lines.append(f"- Environment: {inventory.get('environment', 'unknown')}")
    lines.append(f"- Regulated data: {', '.join(regulated_data) if regulated_data else 'not declared'}")
    lines.append(f"- Overall risk: {risk}")
    lines.append("")

    lines.append("## Control Matrix")
    lines.append("")
    lines.append("| Family | Status | Missing | Partial | Unknown |")
    lines.append("| --- | --- | ---: | ---: | ---: |")
    for result in results:
        counts = result["counts"]
        lines.append(
            f"| {result['family']} | {result['status']} | "
            f"{counts['missing']} | {counts['partial']} | {counts['unknown']} |"
        )
    lines.append("")

    findings = []
    for result in results:
        for row in result["rows"]:
            if row["status"] in {"missing", "partial", "unknown"}:
                findings.append((row["status"], result["family"], row["label"]))

    lines.append("## Highest-Risk Gaps")
    lines.append("")
    if findings:
        for status, family, label in findings[:12]:
            lines.append(f"- {status}: {family} - {label}")
    else:
        lines.append("- No required gaps found for the declared target tier.")
    lines.append("")

    lines.append("## Immediate Actions")
    lines.append("")
    immediate = [
        label
        for status, family, label in findings
        if status == "missing"
        and any(
            key in required_controls_for_tier(family, FOUNDATION)
            for key, known_label in LABELS.items()
            if known_label == label
        )
    ]
    if immediate:
        for label in immediate[:8]:
            lines.append(f"- Implement or verify: {label}.")
    else:
        lines.append("- Validate evidence for all partial or unknown controls before relying on this assessment.")
    lines.append("")

    notes = inventory.get("notes") or []
    if notes:
        lines.append("## Notes")
        lines.append("")
        for note in notes:
            lines.append(f"- {note}")
        lines.append("")

    lines.append("## Residual Risk")
    lines.append("")
    lines.append(
        "- This report is an engineering assessment, not a compliance certification. "
        "Verify claims against logs, IAM settings, configs, deployment pipelines, and incident procedures."
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path, help="Path to inventory JSON")
    parser.add_argument("--out", type=Path, help="Write Markdown report to this path")
    args = parser.parse_args()

    inventory = load_inventory(args.inventory)
    report = markdown_report(inventory)
    if args.out:
        args.out.write_text(report, encoding="utf-8")
    else:
        print(report)


if __name__ == "__main__":
    main()
