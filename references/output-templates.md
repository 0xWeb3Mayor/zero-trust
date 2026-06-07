# Output Templates

Use these templates for concise, evidence-oriented deliverables.

## Executive Summary

```markdown
## Zero Trust Agent Security Summary

Target maturity: Foundation | Enterprise | Advanced
Current maturity: Foundation | Partial Foundation | Below Foundation | Unknown
Overall risk: Critical | High | Medium | Low

Top findings:
1. [Finding] - [impact] - [recommended action]
2. [Finding] - [impact] - [recommended action]
3. [Finding] - [impact] - [recommended action]

Immediate actions:
- [Action within days]
- [Action within days]

Residual risk:
- [Risk that remains after fixes]
```

## Control Matrix

```markdown
| Family | Target | Status | Evidence | Gap | Next Action |
| --- | --- | --- | --- | --- | --- |
| Identity | Enterprise | partial | [config/log/policy] | [missing control] | [specific fix] |
| Credentials | Enterprise | missing | unknown | static/shared secret | replace with short-lived scoped tokens |
| Tool access | Enterprise | partial | settings/tool manifest | no service-side enforcement | add authenticated tool gateway |
```

Status values: `met`, `partial`, `missing`, `unknown`.

## Blast-Radius Analysis

```markdown
## Blast Radius: [Agent Name]

Compromise scenario:
- Agent compromised
- Tool compromised
- Credential stolen
- Memory/RAG poisoned
- Runtime/config tampered

Maximum reachable assets:
- Systems:
- Data:
- External actions:
- Financial/cost impact:
- Human/user impact:

Hard barriers:
- [Controls that remove capability]

Friction-only controls:
- [Rate limits, extra approval hops, monitoring without containment]

Containment improvements:
1. [Change]
2. [Change]
3. [Change]
```

## Tool Capability Matrix

```markdown
| Tool/MCP/API | Agent | Capability | Auth | Parameter Validation | Approval Trigger | Logs |
| --- | --- | --- | --- | --- | --- | --- |
| customer_db | support-summary-agent | read selected fields only | short-lived token | query/schema allowlist | bulk export, sensitive records | request ID + query metadata |
| email | support-draft-agent | draft only | mTLS | recipient/domain validation | external send | request ID + approval ID |
```

## Roadmap

```markdown
## Roadmap

Immediate containment (0-7 days):
- [Disable/restrict high-risk tool]
- [Rotate/revoke exposed credential]
- [Add logging or approval gate]

Foundation baseline (1-4 weeks):
- [Cryptographic identity]
- [Short-lived scoped tokens]
- [Deny-by-default tool allowlist]
- [Trace IDs and rollback]

Enterprise target (1-3 months):
- [ABAC/JIT]
- [Immutable audit trails]
- [Sandboxed execution]
- [Automated baseline learning]

Advanced options:
- [Hardware-backed identity]
- [Continuous authorization]
- [Confidential computing]
- [Full provenance/replay]
```

## Evidence Request

```markdown
Please provide whichever of these are available:
- Agent architecture diagram or README
- Tool/MCP list and permission settings
- IAM roles, service accounts, token lifetime settings
- Secret storage approach
- Agent prompts/configuration files
- RAG/memory configuration and retention settings
- Logs/traces/audit examples
- Deployment pipeline and rollback procedure
- Dependency manifests and vendor/tool inventory
- Governance, acceptable-use, and incident-response policy
```
