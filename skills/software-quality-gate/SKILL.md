---
name: software-quality-gate
description: Define and execute proportionate automated tests, regressions, integration and entry-point verification for software changes across stacks. Use for quality assurance, debugging and pre-commit review; distinguish real results from static inspection.
---

# Software quality gate

Start from the requested behavior, current diff, actual runtime, test configuration and project instructions. Establish a reproducible acceptance case and relevant failure case before editing when possible. For a bug, reproduce the failure against the prior behavior; for a new feature, verify the contract. If reproduction is not possible, state what evidence is missing instead of manufacturing a failing test.

Use the project's existing tools and fixtures. Prefer a focused regression plus relevant existing suites; expand to integration/E2E where interfaces, persistence, auth, concurrency or business-critical logic are affected. Check other consumers and old data when changing contracts. Examples:
- pure logic: boundary values, invalid inputs, deterministic assertions;
- service/API: positive, auth/object isolation, malformed input and error/status contract;
- persistence: real isolated database, constraints, transaction rollback, repeated execution;
- UI: browser flow, empty/error/loading states and relevant viewports; automation where supported.

For substantial UI changes compare representative before/after renderings against the established design system or `DESIGN.md` if present. Test relevant desktop/mobile sizes, supported themes, zoom/reflow, keyboard and touch; for animation verify reduced-motion fallback and non-drag alternatives as applicable. Measure performance where motion, assets or rendering cost materially changes; screenshots do not substitute for functional or accessibility checks.

Use Superpowers test-driven-development, systematic-debugging or verification-before-completion selectively when available; don't duplicate an existing workflow or force a subagent for a routine fix. Prefer direct investigation for a small reversible change. For critical changes involve independent review only when authorized.

Run the relevant checks with the exact command/version and capture status: PASS, FAIL, NOT RUN or INCONCLUSIVE. A successful build/lint is not a passing integration test. Investigate failures; distinguish new defects from pre-existing failures by comparing the baseline when possible. Never test against production or use credentials/records not authorized for the task. Avoid changing the test solely to make it pass.

Review the final diff for unrelated edits, generated files, secrets, compatibility and test coverage of the requirement. For trust-boundary changes apply `software-security-review`. Report residual risk and unverified paths before a requested commit; do not silently publish or deploy. For iDempiere use the corresponding release-specific quality/testing skill.
