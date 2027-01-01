---
name: ui-design-system
description: Establish, evolve or audit a project's visual design system, semantic tokens, shared component patterns, themes and adaptive layouts. Use for new interfaces, cross-screen consistency, significant visual redesigns or explicit design-system reviews; not for routine isolated UI edits or backend-only changes.
---

# UI design system

Establish one coherent project-owned visual contract across supported platforms and themes. The product's established identity takes precedence over outside references.

## Discover and decide

- Inspect actual design documentation, component library, theme/token sources, icon and typography conventions, supported platforms, density, localization and representative rendered screens. Preserve existing tokens and component APIs unless a scoped change requires otherwise.
- For a new system or a material redesign choose one primary reference that fits the audience and platform. Read relevant [design-system references](references/design-systems.md). Supplemental references can inform a specific gap, not create competing spacing scales, palettes or navigation conventions. Record deliberate exceptions. Never require a framework or install a library just because it appears in a reference.
- Use the existing design contract if present. Otherwise, when establishing a design system, adapt the [DESIGN.md template](references/DESIGN.template.md) to the project root or established documentation location. Populate decisions from evidence and requirements; mark unresolved ones rather than inventing them. For review-only requests report gaps without modifying the project.

## Maintain the contract

- Use semantic tokens (surface, text, accent, border, focus, error) mapped onto the actual theme/configuration. Define palette/theme variants, typography, spacing, radii, elevation, density, adaptive layout and motion values as needed. Keep documented and executable tokens consistent, without duplicate sources of truth or arbitrary per-page variants.
- Define reusable components with keyboard/touch operation and loading, empty, error, disabled, focus and success states. Preserve meaningful hierarchy, readability and equivalent functionality in each supported theme and layout. Treat native iOS/Android conventions as platform-specific, not as rules for unrelated web projects.
- When existing components cannot satisfy a requirement, explain the gap and use the smallest compatible extension before adding a library. Keep business logic, authorization and data representation independent of visual decisions.

## Validate

For significant visual changes compare representative real screens before/after at relevant viewport sizes, supported themes, input methods and zoom/reflow settings. Review alignment, hierarchy, overflow, text truncation, contrast, keyboard focus and interaction states with synthetic/authorized data. Respect reduced-motion preferences. Confirm token usage in source and the actual rendered result; screenshots do not prove a business workflow or accessibility test passed. If runtime/browser/device access is unavailable, state the limitation. Use the existing frontend implementation workflow and `software-quality-gate` for relevant tests. Publication readiness remains a separately requested `web-release-gate` review.

No automatic dependency installation, brand replacement, third-party data transmission, publication or unrelated project-wide redesign.
