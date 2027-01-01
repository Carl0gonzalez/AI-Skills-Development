# Optional development guidance

Merge rather than replace existing project or user instructions.

- Think first: clarify consequential ambiguities and identify the actual stack and contract before editing.
- Keep changes minimal: use the project's existing components, dependencies and conventions.
- Preserve unrelated work; verify the final diff.
- Use observable acceptance criteria and execute the appropriate tests. Report evidence and unverified steps separately.
- For trust-boundary, authentication, data, credentials, SQL, or transaction changes, use the appropriate security review and local regression tests before an authorized commit. No automatic deployment or publication.
- For ordinary edits prefer one agent; use specialized plugins or delegation proportionately. Never run both a generic and framework-specific workflow just to satisfy a checklist.
- Preserve the established design system for UI work. Use `ui-design-system` for shared visual decisions or a new design system; verify significant visual changes in the actual rendered application.
- Select `web-release-gate` only when a web publication or its final readiness review is explicitly requested; it never publishes automatically.
