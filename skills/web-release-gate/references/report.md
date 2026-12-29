# Release evidence and decision

Record the following in the user's preferred format. A compact table is sufficient; include all 20 W-items plus the relevant R-items. Every omitted item needs a justified N/A, not a silent omission.

- **Release:** project, commit/build, date, reviewer, target environment/domain, site type (public/authenticated/mixed), routes/roles covered.
- **Evidence:** checklist ID, PASS/FAIL/PENDING/N/A, blocking yes/no, observed result and source (command/version, route, captured measurement, approved document or current test report). Redact sensitive information. For N/A explain why it does not apply; for PENDING explain what is missing.
- **Decision:** GO when all applicable release-blocking items pass and no outstanding material risk; NO-GO for any failed or pending blocker; CONDITIONAL only for non-blocking gaps that the decision owner explicitly accepts. Unknown applicability for a potentially binding requirement stays pending and is evaluated as a blocker until resolved.
- **Actions:** prioritized findings, proposed remediation and required retest; owner or approval if known. State whether this is only readiness for staging versus readiness for the publication target. Do not authorize or perform publication. Provide a separate post-publication smoke checklist with statuses still pending until actually tested.

Example evidence row:

| ID | Status | Blocker | Evidence / reason |
|---|---|---|---|
| W09 | N/A | No | Authenticated internal dashboard, no indexable public routes; private API authorization separately tested under R01. |
| W04 | PENDING | Yes | Review build served only on localhost HTTP; target domain/certificate not available. |

In that example the verdict for the publication target is NO-GO, not a successful release.
