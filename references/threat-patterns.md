# Threat Patterns And Mitigations

Use this reference when building threat models, red-team plans, or mitigation maps for agentic AI systems.

## Prompt Injection And Instruction Manipulation

Direct prompt injection places malicious instructions in user-visible input. Indirect prompt injection hides instructions in external sources the agent processes, such as web pages, emails, tickets, repository files, comments, PDFs, spreadsheets, or RAG documents.

Signals:

- The agent treats untrusted content as higher-priority instructions.
- External content asks the agent to reveal secrets, change tools, ignore policies, or contact an attacker-controlled endpoint.
- Retrieved content contains hidden, encoded, or visually obscured instructions.

Mitigations:

- Delimit and label untrusted content before model exposure.
- Keep system/developer instructions separate from retrieved/user content.
- Validate inputs against schemas and length expectations.
- Use classifiers or guard agents for suspicious instruction patterns.
- Restrict tool access so successful injection cannot exceed the agent's least-agency boundary.
- Require human approval for high-risk write, execute, external-send, or sensitive-data operations.

## Tool And Resource Misuse

Agents with legitimate tool permissions can be induced to misuse those tools. Traditional access control may still pass because the agent is operating within granted authority.

Patterns:

- Tool poisoning: malicious or compromised tool descriptors, schemas, metadata, or MCP servers misrepresent capabilities.
- Tool replacement: a legitimate integration is swapped for a malicious one.
- Tool chaining: harmless tools are combined into harmful sequences, such as internal CRM read plus external email send.
- Cost/resource exhaustion: loops repeatedly call costly APIs or compute-heavy tools.

Mitigations:

- Maintain per-agent tool allowlists and deny unlisted tools.
- Authenticate tools and MCP servers using short-lived credentials or certificates bound to the caller identity.
- Validate tool parameters before execution on both the agent side and service side.
- Restrict tool capability, not just tool availability; for example read-only database access or draft-only email.
- Sandbox tools with limited network, filesystem, mounts, and syscalls.
- Use rate limits and spending controls as time-buying measures, not primary barriers.
- Log tool invocations, parameters, outputs, approvals, and request IDs.

## Identity And Privilege Abuse

Agents often use service identities, elevated permissions, cached credentials, or delegated authority. These create gaps when identity systems were designed for humans.

Patterns:

- Shared service accounts across agents.
- Privilege transit from high-privilege manager agent to lower-privilege worker or vice versa.
- Cached credentials reused outside original context.
- Low-privilege agent relays plausible instructions to a high-privilege agent.
- Tokens or API keys stored in code, config, transcripts, memory, or logs.

Mitigations:

- Assign unique cryptographic identity to every agent instance.
- Use short-lived, narrowly scoped credentials issued by an identity provider.
- Bind production credentials to hardware or attested workload identity where possible.
- Use JIT/JEA for elevated access.
- Enforce authorization at each step of multi-agent workflows.
- Log and review inter-agent communications and delegation.
- Revoke credentials immediately on anomaly or failed attestation.

## Supply Chain And Dependency Risk

Agentic systems compose models, prompts, MCP servers, tools, plugins, agent personas, datasets, vector stores, dependencies, and vendor services at runtime.

Patterns:

- Model backdoors or unsafe model provenance.
- Poisoned or malicious MCP/tool package.
- Unmaintained open-source dependencies with known vulnerabilities.
- Duplicate dependencies that add attack surface without functional gain.
- Vendor update path that can introduce compromised components.

Mitigations:

- Maintain an AI-BOM for models, datasets, fine-tuning, tools, MCP servers, prompts, and dependencies.
- Run dependency health checks such as OpenSSF Scorecard where applicable.
- Audit dependency trees for overlapping libraries and remove redundant components.
- Apply reachability analysis so remediation focuses on exploitable code.
- Host critical MCP servers yourself on immutable infrastructure after code review.
- Sign models, tools, configs, and deployment artifacts; verify at deployment and runtime.
- Ask vendors how they scan for AI-accelerated exploit timelines and handle vulnerability response.

## Memory And Context Poisoning

Persistent memory and RAG can preserve attacker influence beyond the initial interaction.

Patterns:

- Malicious instructions stored in long-term memory.
- RAG poisoning through poisoned sources, uploads, or over-trusted pipelines.
- Shared context poisoning across users, tenants, or sessions.
- Slow memory drift from summaries, feedback, or peer-agent communications.

Mitigations:

- Isolate memory by user, tenant, session, and agent identity.
- Tag memory with source, trust level, author, time, and conditions of addition.
- Hash and validate stored context at retrieval, not only at write time.
- Quarantine context from untrusted or unverifiable sources.
- Apply TTL policies, especially for external inputs and tool outputs.
- Version memory stores and test rollback to known-good state.
- Monitor drift in tool usage, outputs, decisions, and retrieved context patterns.

## Defensive Automation Risk

Defensive agents and agentic SOAR can have high blast radius because they can quarantine systems, revoke credentials, and change access policies.

Patterns:

- Defensive agent compromised and used as an administrative tool.
- Automated containment runs without human-approved policy boundaries.
- Response playbook triggers customer or operational harm.
- Security automation actions are not logged or attributable.

Mitigations:

- Apply the same Zero Trust controls to defensive agents.
- Scope defensive actions tightly and require approval for high-impact actions.
- Log, trace, and review every defensive action.
- Harden and attest defensive-agent runtime integrity.
- Pre-authorize emergency change paths and tabletop multiple simultaneous incidents.
- Map detection coverage against MITRE ATT&CK, prioritizing credential access and lateral movement.
