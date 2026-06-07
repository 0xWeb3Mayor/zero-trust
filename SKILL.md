---
name: zero-trust-ai-agents
description: Assess, threat model, design, and harden autonomous AI agent systems using Zero Trust, Least Agency, tiered controls, prompt-injection defenses, MCP/tool security, credential and memory safeguards, observability, governance, and defensive operations. Use when reviewing an agent architecture, securing agent code or configuration, evaluating tool access, preparing an AI security/compliance roadmap, or producing a Zero Trust implementation plan for AI agents.
---

# Zero Trust AI Agents

## Core Posture

Treat every agent deployment as already exposed to AI-accelerated offense. Verify every agent action, grant only the minimum agency required, and contain damage when compromise occurs.

Use the design test throughout: does a control make abuse impossible, or merely tedious? Prefer hard barriers such as cryptographic identity, short-lived tokens, signed configuration, explicit deny-by-default policies, isolated execution, and non-existent network paths over friction such as rate limits, extra hops, hidden endpoints, or long-lived rotating secrets.

Do not claim legal, regulatory, or security assurance. Produce engineering guidance, gaps, residual risk, and evidence needed for the user's compliance/security team.

## Quick Workflow

1. Identify the agent's purpose, owners, users, tools, data classes, autonomy level, deployment environment, and human approval points.
2. Map threats across prompt injection, tool/resource misuse, identity abuse, supply chain risk, memory/context poisoning, and defensive-ops failure.
3. Assess controls against Foundation, Enterprise, and Advanced maturity.
4. Flag gaps that violate the new Foundation floor: unique cryptographic agent identity, short-lived scoped credentials, deny-by-default tool access, identity-based isolation, comprehensive logs/traces, rollback, and automated first-pass triage.
5. Recommend a prioritized roadmap: immediate containment, Foundation baseline, Enterprise target, then Advanced controls for high-risk or regulated environments.
6. Produce evidence-oriented outputs: control matrix, blast-radius analysis, tool allowlist, credential plan, memory policy, observability plan, and incident/runbook updates.

## Resource Selection

- For a maturity assessment or security review, read `references/control-catalog.md` and `references/output-templates.md`.
- For threat modeling, red-team planning, or mitigation mapping, read `references/threat-patterns.md`.
- For implementation planning, migration work, or architecture hardening, read `references/implementation-workflow.md`.
- For repeatable report generation from an inventory JSON file, run `scripts/zt_agent_assessment.py`.

## Assessment Procedure

Ask for missing details only when they change risk materially. If details are unavailable, state assumptions and mark evidence as `unknown`.

Minimum facts to collect:

- Agent name, business function, owners, deployment stage, and environment.
- Tools/MCP servers/APIs/databases/filesystems the agent can use.
- Data classes handled, including PII, PHI, financial data, secrets, source code, customer data, or regulated records.
- Authentication method, token lifetime, credential storage, and whether credentials are per-agent or shared.
- Approved actions, prohibited actions, escalation triggers, tool parameter validation, and output filtering.
- Memory/context behavior: persistence, RAG sources, source attribution, retention, rollback, and poisoning response.
- Observability: action logs, trace IDs, distributed tracing, immutable audit trail, SIEM/SOAR integration, dwell-time and coverage metrics.
- Supply chain posture: model/provider provenance, dependency health, MCP/tool hosting, signing, runtime verification, and vendor review.

## Maturity Rules

Use these tiers consistently:

- `Foundation`: minimum viable controls. Suitable only for small/initial deployments unless risk is very low. Long-lived API keys, shared service accounts, plain labels instead of cryptographic identity, and unlogged tool calls do not meet Foundation.
- `Enterprise`: normal target for organizations with meaningful business impact, multiple deployments, regulated data, or production tool access.
- `Advanced`: baseline for high-risk, highly regulated, national-security, critical operations, high-volume external autonomy, or sophisticated-adversary environments.

When the user asks "what should we aim for?", default to Enterprise unless the deployment is explicitly small and low risk. For regulated or safety-critical systems, default to Advanced for identity, credential, observability, and recovery controls.

## Output Standards

Lead with findings and concrete actions. Avoid generic security education unless the user asks for it.

Every review should include:

- `Target maturity`: Foundation, Enterprise, or Advanced, with rationale.
- `Current maturity`: per control family, using `met`, `partial`, `missing`, or `unknown`.
- `Highest-risk gaps`: ordered by blast radius and exploitability.
- `Immediate actions`: controls to reduce risk in days.
- `Roadmap`: Foundation fixes, Enterprise upgrades, Advanced options.
- `Evidence needed`: logs, configs, policy files, diagrams, IAM roles, token settings, dependency manifests, or screenshots required to verify.
- `Residual risk`: what remains even after recommended controls.

## Implementation Bias

Prefer changes that remove standing capability:

- Split broad agents into narrower agents with separate identities and credentials.
- Replace shared or static credentials with short-lived, scoped, identity-provider-issued tokens.
- Require explicit tool allowlists and deny unlisted tools at both agent and service boundaries.
- Validate tool parameters on the agent side and the tool side.
- Isolate agents that process untrusted web pages, emails, documents, code, or RAG content.
- Store configuration in version control; require review; sign configurations for production.
- Add request IDs and traces that link user request, agent reasoning/steps, tool calls, sub-agent activity, outputs, approvals, and rollback events.
- Automate evidence collection and triage, while keeping humans responsible for containment, disclosure, and customer-communication decisions.

## Script Usage

Use the bundled script when the user provides or wants a structured inventory:

```bash
python scripts/zt_agent_assessment.py examples/agent-inventory.example.json --out report.md
```

The script intentionally uses only the Python standard library so it can run in constrained agent environments.
