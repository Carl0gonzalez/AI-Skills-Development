---
name: software-architecture
description: Design or review software architecture, service boundaries, data models, contracts and consequential technical decisions across languages and frameworks. Use for new systems, substantial changes or cross-component tradeoffs, not routine localized fixes.
---

# Software architecture

Inspect the actual repository and instructions first: manifests, entry points, existing boundaries, data ownership, tests, deployment configuration and compatibility constraints. Treat an architecture claim as unverified until supported by code or an explicit requirement. Reuse the existing stack and conventions; do not introduce a new framework or service because a plugin can generate it.

For a substantial design, clarify the actor, desired behavior, inputs/outputs, acceptance and constraints that materially change implementation. Identify data ownership, trust boundaries, failure and recovery paths, and the smallest coherent change. Compare alternatives only where the tradeoff matters (correctness, coupling, cost, operational burden, latency, security, migration/reversibility). Default to a modular monolith or existing architecture rather than speculative services.

Produce the level of detail warranted:
- Decision and rationale; alternatives rejected when meaningful.
- Affected components, interfaces, data schema/invariants, permissions and failure behavior.
- Compatibility and rollout/backout plan when contracts or persistent data change.
- Observable acceptance criteria including negative cases; use `software-quality-gate` for verification and `software-security-review` for trust-boundary changes.

For multi-component design, state ownership and dependency order; only delegate independent tasks if authorized. Use existing `desarrollo-flujo` or Superpowers brainstorming/planning if available and the task benefits; don't run parallel planning frameworks. For iDempiere, defer platform-specific choices to the applicable iDempiere skills. A design request does not authorize implementation, commits, network connections or infrastructure changes.
