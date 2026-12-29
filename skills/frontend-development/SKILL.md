---
name: frontend-development
description: Build or improve user-facing web interfaces, components, interaction states, accessibility and responsive layouts using the project's actual UI stack. Use for frontend implementation and visual refinement; for test-only tasks use the existing browser QA workflow.
---

# Frontend development

Identify the framework, component library, routing, theme tokens, API contracts and actual build/preview commands. Preserve the existing product identity, layout conventions and component system. For a new web project, choose the smallest stack that suits requirements; do not assume React, Next.js, shadcn or Supabase.

Implement the primary user flow plus meaningful loading, empty, error, disabled and successful states. Keep keyboard navigation, labels, contrast, focus, responsive text and touch targets usable. Preserve supported theme variants, localization and accessibility; avoid redesigning unrelated screens. Don't duplicate business rules: client validation improves UX, server authorization remains authoritative.

For React/Next.js and new web surfaces use Build Web Apps skills when installed and relevant; use their frontend testing guidance only where it complements existing project tests. For a supplied Figma design, use the available design-to-code workflow and the actual repo's components. For native/mobile UI, use the applicable platform skills; do not force browser-specific patterns.

Verify the actual rendered change with the dev server/browser at relevant viewports, affected themes and permissions; use `desarrollo-qa-frontend` when available for reproducible browser evidence. Check console/network and the real entry-point interactions; distinguish manual verification from E2E. For visual regressions select representative before/after evidence without revealing sensitive data. If browser or runtime is unavailable, state the limitation. Use `software-quality-gate` for automated tests and `software-security-review` for auth, input/rendering, or external data changes.
