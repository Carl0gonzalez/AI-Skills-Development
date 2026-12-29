---
name: backend-development
description: Implement or repair backend services, HTTP APIs, database access, jobs and integrations using the repository's actual Java, JavaScript, Python, Go or other stack. Use for server-side behavior and data contracts, not UI-only or framework-specific ERP dictionary changes.
---

# Backend development

Identify the concrete runtime, package/build tool, framework, migration mechanism, auth model and persistence layer from checked-in files and nearby code. Use the project's dependency versions and commands; do not replace libraries or set up a new runtime without a demonstrated need. Read [stack and verification guidance](references/stack.md) if the repo's commands are unclear.

## Implementation

- Define contract: input validation at the boundary, response/error semantics and compatibility with existing clients. Do not expose internal exceptions, secrets or personal data.
- Enforce authorization at the server for every resource and operation; distinguish authentication from object/tenant access. Use verified context, not user-provided ownership IDs.
- Parameterize database values, allowlist dynamic identifiers, scope reads and writes. Define transaction ownership, rollback and concurrency behavior; use migrations for schema changes, not production hot edits.
- For external calls/jobs, set appropriate timeouts, limits, retry policy, idempotency and failure visibility. Never blindly retry a non-idempotent write; verify destination and credentials without exercising production.
- Keep business rules in the existing service/domain boundary so alternate entry points cannot bypass them.

Use local/synthetic fixtures to verify success, invalid input, unauthorized/foreign objects, data integrity and replay/rollback where relevant. Test the real route or job entry point, not just mocks of the service. Use `software-quality-gate` and `software-security-review` when applicable. For complex API design, compose `software-architecture`; for iDempiere REST use its platform-specific skill. Keep deployment, publication and external mutation out of scope unless requested.
