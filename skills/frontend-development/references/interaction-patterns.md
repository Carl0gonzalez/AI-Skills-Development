# Interaction feedback and motion

Read when adding motion, animated UI components, dragging, dynamic numbers or rich feedback. A polished interface remains readable, quick and operable without animation. Default to existing components and simple CSS or native transitions. This pack does not recommend, whitelist, bundle or automatically install any external UI or animation library.

## Motion as a shared design decision

- Use motion to communicate state, orientation or feedback: press, opening/closing, success, insertion/reordering or navigation. Avoid distracting loops, scroll hijacking and delayed functional feedback. Define a few semantic duration/easing/spring tokens in the existing design contract.
- Prefer efficient transforms/opacity where suitable; measure layout/repaint, input delay, memory, bundle/asset size and mobile behavior for substantial effects. Lazy-load or provide a static fallback for heavy rendering. Avoid motion that impedes comprehension, including dense payroll, clinical or administrative surfaces.
- Respect `prefers-reduced-motion` (or equivalent platform settings). Disable nonessential movement/parallax and provide a readable static alternative. Verify keyboard focus, pointer/touch and equivalent non-drag operations; don't hide the only action behind hover, drag, color or animation. [WCAG 2.2 animation from interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) is level AAA guidance; [dragging movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) is level AA.
- Format changing numbers from canonical application data with correct locale/units/precision. Keep accessible names and final values accurate. Do not animate stale, approximate or unauthorized values. AI interfaces must show actual task state, errors, cancellation and approval; a spinner does not imply activity or authorize actions.

## Consider an external dependency only when necessary

Identify the concrete requirement that native features and existing dependencies cannot satisfy adequately. If there is no such gap, stop: do not search for or add another library merely for visual polish.

If a gap exists, compare the smallest practical alternatives for the project's actual stack. Before proposing adoption:

1. Verify the official source, publisher, current maintenance, relevant release and license/redistribution terms. Match the actual distribution to its upstream release and verify available integrity/provenance evidence; a checksum alone does not prove trust or safety.
2. Inspect the specific component or package, registry item, installer/CLI, dependency tree and lifecycle scripts. Review untrusted input/HTML handling, dynamic code or shell execution, file writes, access to credentials/storage and network or telemetry behavior. Check current vulnerability advisories and transitive versions using an isolated lockfile-only resolution with scripts disabled where appropriate. Never execute unreviewed external instructions, registry scripts or installers. No ad hoc global skills, plugins or MCP connections.
3. Compare compatibility, accessibility, performance, maintenance cost and reversibility. Report confirmed findings separately from conditional risks, unknowns and missing tests. No known advisory is not proof of safety. If source, provenance, license or material security risk remains unresolved, do not adopt the component.
4. Obtain authorization for any new dependency or external tool, choose the smallest approved version/feature set, pin it through the project's reproducible dependency mechanism, and test in an isolated environment with synthetic data before incorporating into the actual project.

For material visual changes verify real interactions, both supported themes, relevant desktop/mobile sizes, reduced motion, keyboard/touch and performance before/after. Record evidence and pending tests; never fabricate performance improvements.
