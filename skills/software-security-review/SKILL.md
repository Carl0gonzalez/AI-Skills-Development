---
name: software-security-review
description: Review security-sensitive changes or repositories across technology stacks, including authentication, object and tenant authorization, input handling, secrets, dependencies and storage. Use for defensive audits and local pre-commit checks; not a substitute for framework-specific security or production penetration testing.
---

# Software security review

Confirm target checkout, revision, diff, trust boundaries, actors and protected data. Stay within authorized local sources and isolated test fixtures. Never try live credentials, probe unrelated services, publish findings or rewrite history automatically. Redact secrets and personal data even when reporting failures.

Trace entry points to sensitive actions:
- access: authenticate and authorize every resource, tenant, object and action server-side; test least privilege and cross-object requests;
- input/output: parameterized SQL; command and path allowlists, canonical file containment; correct output encoding and safe parsing; CSRF where relevant;
- integration: validate destinations, TLS, redirects, timeouts, request/response size, malformed data and idempotency; SSRF and webhook authenticity;
- data: minimum privileges, secret manager or restricted environment, no hardcoded credentials, safe logs, secure session/token lifecycle;
- state: transaction scope, concurrency, replay, rollback, dependency and migration effects; inspect permissions and supply chain.

Follow the actual framework's security controls, not a generic checklist alone. Use `idempiere-security-review` instead for iDempiere-specific dictionary/tenant and OSGi workflows.

Run the local scan if available: `python3 scripts/local_review.py /path/to/git-root` (script relative to this skill). Add `--history` only for an authorized historical audit. See [local tools and limits](references/local-tools.md). Gitleaks and Semgrep are candidate detectors; do not interpret an empty report as proof of security. No pipeline, hook, remote monitoring or upload is installed.

For each finding state severity, file/line, precondition, effect, evidence (redacted), minimal remediation, and positive/negative verification. Distinguish confirmed vulnerability, conditional risk, false positive and untested path. Use the quality gate and independently review critical fixes before an authorized commit; don't conceal tool failure. Use native Codex Security local UI or licensed CodeQL when appropriate and explicitly authorized for deeper analysis.
