---
name: web-release-gate
description: Perform a final release-readiness audit only when the user explicitly intends to publish, go live, or promote a website or web application to its target environment, or explicitly asks for a pre-publication review. Do not select for routine web development, UI changes, local previews, ordinary tests, or non-web releases.
---

# Web release gate

**Activation boundary:** stop if the user is not preparing a web publication/release or requesting its final review. Ordinary development uses the applicable frontend, backend, quality or security skills. This skill reviews readiness; it does not authorize publishing, deployment, remediations, production mutations or external service setup.

## Scope the release

Identify the exact commit/build, target environment, domain/audience and intended workflows. Classify the surface: public site, authenticated web application, or mixed. Confirm which pages should be indexed, data collected, third-party services, and applicable jurisdiction; distinguish facts from unknowns. Use local or authorized staging builds for active testing; avoid touching production data. A release that is not yet reachable cannot pass live TLS, routing or post-deploy checks.

## Review and decide

1. Apply [the release checklist](references/checklist.md). Every relevant item gets an observed result: PASS, FAIL, PENDING (including NOT RUN/inconclusive) or N/A with a reason. Identify release blockers by consequences and acceptance requirements, not by an arbitrary score.
2. Reuse existing project tests, browser tooling, Build Web Apps, the frontend QA workflow and `software-security-review`/`software-quality-gate` where applicable. Do not rerun an equivalent current verified check unnecessarily; state what exact artifact it proved. Verify the actual served build and workflows, not just source or screenshots.
3. Check visual consistency with the existing project design contract (e.g. DESIGN.md and executable token source), if applicable. Reuse evidence from the same build including affected themes, responsive views, accessible interaction states and reduced-motion behavior; do not create a new design contract during release review.
4. For legal/privacy controls, verify the site's real data practices and applicable jurisdiction against current authoritative requirements; no generic legal text, consent tracker, analytics or published policy without approval. Treat unknown material compliance as pending, not passing.
5. Apply the [report format](references/report.md). State **GO**, **NO-GO**, or **CONDITIONAL** (only when non-blocking gaps remain and the decision owner accepts them; otherwise report pending approval). Any failed or unverified release-blocking check means NO-GO for that target. A successful pre-release audit cannot certify security, accessibility or legal compliance exhaustively.

Do not publish or trigger a pipeline merely because the review passes. Fixing findings, deployment and post-release smoke tests are separate authorized actions. Recheck changed evidence after a fix or new build.
