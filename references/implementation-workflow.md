# Agent Implementation Workflow

Use this workflow when designing, migrating, or hardening an agent deployment.

## Phase 1: Identify Requirements

Capture:

- Business goal, user population, owner, and operating environment.
- Regulatory requirements and data classes.
- Autonomy level and expected human review points.
- Operational constraints, uptime needs, latency budget, and cost controls.
- Stakeholders: security, legal, compliance, business owner, engineering, operations.

Deliverable: requirements summary and target maturity tier.

## Phase 2: Manage Supply Chain Risks

Create or update an AI-BOM covering:

- Model/provider, model version, fine-tuning lineage, datasets, prompts, and guardrails.
- MCP servers, APIs, tools, plugins, sub-agents, personas, and external services.
- Code dependencies, containers/images, infrastructure modules, and CI/CD components.

Actions:

- Score dependency health and remove unmaintained or redundant dependencies.
- Review tool/MCP provider security before adoption.
- Prefer self-hosting critical MCP servers after code review.
- Sign and verify model/tool/config/deployment artifacts.
- Use runtime verification where feasible, not only deployment-time checks.

Deliverable: supply-chain risk register and remediation plan.

## Phase 3: Define Agent Boundaries

For each agent:

- Assign a unique cryptographic identity.
- Document approved and prohibited actions.
- Define escalation triggers for sensitive data, external communications, writes, executes, transactions, bulk export, privilege elevation, and unusual behavior.
- Define scope limits: systems, data, tools, network, filesystem, rate/cost boundaries.
- Identify blast radius if the agent, tool, credential, memory store, or runtime is compromised.

Apply the hard-barrier test: if containment depends on the attacker getting tired, treat it as failed.

Deliverable: boundary specification and blast-radius analysis.

## Phase 4: Defend Against Prompt Injection

Actions:

- Treat all natural-language input and retrieved content as untrusted.
- Separate system/developer instructions from user, web, document, email, ticket, repo, and RAG content.
- Use clear delimiters and source labels for untrusted content.
- Validate schema, length, encoding, and suspicious instruction patterns before model exposure.
- Use classifiers/guardrails for high-risk flows.
- Reduce attack surface by limiting who/what can interact with the agent.

Deliverable: input trust policy and prompt-injection control plan.

## Phase 5: Secure Tool Access

Actions:

- Build a per-agent allowlist of tools and MCP servers.
- Deny unlisted tools at the agent boundary and service/tool boundary.
- Authenticate tools with certificates or short-lived tokens bound to agent identity.
- Restrict capabilities inside tools: read vs write, query vs schema changes, draft vs send.
- Validate tool parameters before execution on both sides.
- Sandbox tool execution and restrict network, filesystem, mounts, syscalls, and process access.
- Add circuit breakers for loops, cost spikes, and abnormal tool sequences.
- Require approval for high-risk tool invocations and log decisions.

Deliverable: tool allowlist, capability matrix, and approval policy.

## Phase 6: Protect Agent Credentials

Actions:

- Replace static API keys and shared service-account passwords.
- Issue short-lived scoped tokens or certificates from an identity provider.
- Store credentials outside code/config using a secrets manager or OS credential store.
- Use per-agent credentials; never reuse credentials after compartmentalizing agents.
- Bind sensitive production credentials to hardware or attested workload identity where possible.
- Apply JIT access for elevated operations.
- Use ABAC for context-aware decisions where risk warrants it.
- Revoke credentials automatically on failed attestation, suspicious behavior, or incident response.

Deliverable: credential architecture and revocation plan.

## Phase 7: Safeguard Agent Memory

Actions:

- Isolate memory by user, tenant, session, and agent.
- Tag stored context with source, author, timestamp, trust level, and addition conditions.
- Hash and validate context before retrieval.
- Apply retention/TTL policies, especially to external or unverifiable content.
- Quarantine suspect context and alert security on validation failure.
- Version memory stores and test rollback.
- Define criteria for targeted deletion vs full purge.

Deliverable: memory policy, poisoning response, and rollback procedure.

## Phase 8: Measure What Matters

Instrument:

- Dwell time: anomaly occurrence to human awareness.
- Coverage: fraction of alerts investigated.
- Explainability: whether each action can be traced to triggering input and rationale/evidence.
- Behavioral conformance: variance in tools, outputs, data volume, decisions, and access patterns.
- Detection speed for critical systems, with a target measured in minutes or under one hour where risk demands it.

Deliverable: security telemetry plan and operating metrics.

## Defensive Operations

Use agents to accelerate security operations without surrendering decisions:

- Put a read-only triage model in front of noisy alerts and compare to human review before expanding.
- Automate evidence collection, enrichment, correlation, notes, and draft postmortems.
- Keep containment, disclosure, and customer communications as human decisions.
- Map detection coverage against MITRE ATT&CK, emphasizing credential access and lateral movement.
- Run tabletops for five simultaneous incidents, not only one.
- Establish emergency change procedures before incidents occur.
- Apply Zero Trust controls to defensive agents, including identity, least privilege, sandboxing, logging, traceability, and approval boundaries.
