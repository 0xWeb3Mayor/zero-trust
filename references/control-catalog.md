# Zero Trust Control Catalog

Use this catalog to assess agentic AI deployments. Treat each higher tier as cumulative.

## Tier Summary

| Tier | Use For | Expected Posture |
| --- | --- | --- |
| Foundation | Initial or low-risk deployments | Minimum viable hard barriers: cryptographic identity, short-lived credentials, deny-by-default access, basic isolation, logs, trace IDs, rollback, governance. |
| Enterprise | Most production organizations | Context-aware access, immutable audit trails, distributed tracing, sandboxed execution, statistical monitoring, signed config, automated rollback. |
| Advanced | Regulated, critical, or high-adversary environments | Hardware-backed identity, continuous authorization, confidential computing, full provenance, ML behavioral analysis, immutable infrastructure, self-healing. |

## Identity And Authentication

| Control | Foundation | Enterprise | Advanced |
| --- | --- | --- | --- |
| Agent identity | Unique cryptographic ID per agent instance; lifecycle tracked from creation to retirement. | X.509 or equivalent certificate authentication with rotation and revocation. | Hardware-backed identity with remote attestation before access. |
| Service authentication | Short-lived, scoped tokens from an identity provider; automatic refresh; no embedded secrets. | Mutual TLS with certificate pinning and transparency monitoring. | Hardware-bound credentials with attested issuance for service-to-service calls. |

Red flags: shared service accounts, API keys in code/config, token lifetime measured in days, labels without cryptographic proof, credentials reused across compartmentalized agents.

## Access Control And Privilege

| Control | Foundation | Enterprise | Advanced |
| --- | --- | --- | --- |
| Permission model | RBAC matching agent function; deny by default. | ABAC using request context such as sensitivity, time, source, risk score, and behavior. | Continuous authorization at each action; immediate revocation when risk changes. |
| Privilege scoping | Static least-privilege roles per agent function, periodically reviewed. | Dynamic elevation only for specific tasks, then return to baseline. | JIT/JEA access scoped to resource, action, and duration with automatic expiration. |
| Resource boundaries | Identity-based isolation, backed by network segmentation. | Per-agent sandboxing with restricted capabilities, mounts, syscalls, and network. | Hardware isolation, microVMs, or confidential computing with attestation. |

Red flags: tool access based only on prompt instructions, broad "helpful assistant" roles, standing write/admin access, shared credentials after splitting agents, network-only segmentation treated as the primary boundary.

## Observability And Audit

| Control | Foundation | Enterprise | Advanced |
| --- | --- | --- | --- |
| Action logging | Log tool calls, data access, external communications, identity, request context, timestamps. | Append-only/immutable audit trails with integrity verification and replication. | Real-time SIEM streaming and correlation across agent and security events. |
| Traceability | Request IDs link triggering user request to all resulting agent actions. | Distributed tracing across multi-agent workflows, timing, dependencies, and boundaries. | Full provenance from input to output, including retrieved context, tool outputs, approvals, and intermediate steps where policy allows. |

Track two operational metrics early: dwell time from anomaly to human awareness, and coverage as the fraction of alerts that receive investigation.

## Behavioral Monitoring And Response

| Control | Foundation | Enterprise | Advanced |
| --- | --- | --- | --- |
| Baselines | Manual definition of expected tools, access patterns, data volumes, outputs, and escalation boundaries. | Automated baseline learning from normal operations. | Continuous baseline refinement with drift detection for slow poisoning or supply-chain compromise. |
| Anomaly detection | Threshold alerts for obvious deviations plus automated first-pass triage. | Statistical anomaly detection with tunable sensitivity and correlation. | ML behavioral analysis with contextual awareness. |
| Response | Security-team alerting with model-drafted triage context. | Automated containment for high-confidence threats: terminate session, revoke credentials, reduce privileges. | SOAR/agentic playbooks with graduated escalation and coordinated containment. |

Automate evidence collection, enrichment, notes, and draft postmortems. Keep humans responsible for containment, disclosure, and customer communications.

## Input And Output Controls

| Control | Foundation | Enterprise | Advanced |
| --- | --- | --- | --- |
| Input validation | Schema checks, length limits, reject malformed input. | Pattern detection for known prompt-injection and encoded payloads. | Multi-layer validation using classifiers, isolation, and spotlighting/delimiting untrusted content. |
| Output filtering | Scan and redact PII, credentials, and sensitive business data. | Semantic output analysis to detect encoded leakage or social-engineering enablement. | Human approval for high-risk actions and outputs with audit logging. |

Prompt-injection controls must cover direct user input and indirect external content such as web pages, documents, emails, tickets, repository files, and retrieved RAG material.

## Integrity, Recovery, And Governance

| Control | Foundation | Enterprise | Advanced |
| --- | --- | --- | --- |
| Configuration integrity | Version-controlled agent configs, review history, deployment approval. | Signed configurations and deployment-time signature verification. | Immutable agent images and infrastructure attestation. |
| Recovery | Documented rollback procedures, tested periodically. | Automated rollback with health checks and deployment history. | Self-healing with circuit breakers, replacement provisioning, and isolation of failing components. |
| Governance | Acceptable-use and incident-response policies for AI agents; deployment approvers defined. | Cross-functional governance with security, legal, compliance, and business stakeholders. | Continuous policy enforcement in pipelines with automated compliance checks and metrics. |

Shadow AI is a governance failure mode: employees using LLMs or agents outside approved systems bypass every technical control.

## Minimum Foundation Floor

If any of these are missing in a production agent, mark Foundation as incomplete:

- Unique cryptographic identity per agent instance.
- Short-lived scoped tokens or certificates; no embedded static credentials.
- Deny-by-default permissions and explicit tool allowlists.
- Identity-based isolation, not just network locality.
- Logs for tool calls, data access, external communications, and approvals.
- Request/trace IDs linking input, decisions, tool calls, outputs, and approvals.
- Input isolation/validation for untrusted natural language and external content.
- Output filtering for sensitive data and high-risk actions.
- Version-controlled configuration and tested rollback.
- Documented governance, incident response, and escalation ownership.
