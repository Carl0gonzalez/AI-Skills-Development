# Interaction feedback and optional UI tools

Read when adding motion, animated UI components, dragging, dynamic numbers or rich feedback. A polished interface remains readable, quick and operable without animation. Default to existing components and simple CSS/native transitions; select a library only for a demonstrated gap.

## Motion as a shared design decision

- Use motion to communicate state, orientation or feedback: press, opening/closing, success, insertion/reordering or navigation. Avoid distracting loops, scroll hijacking and delayed functional feedback. Define a few semantic duration/easing/spring tokens in the existing design contract.
- Prefer efficient transforms/opacity where suitable; measure layout/repaint, input delay, memory, bundle/asset size and mobile behavior for substantial effects. Lazy-load or provide a static fallback for heavy shaders/WebGL where appropriate. Avoid motion that impedes comprehension, including dense payroll, clinical or administrative surfaces.
- Respect `prefers-reduced-motion` (or equivalent platform settings). Disable nonessential movement/parallax and provide a readable static alternative. Verify keyboard focus, pointer/touch and equivalent non-drag operations; don't hide the only action behind hover, drag, color or animation. [WCAG 2.2 animation from interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) is level AAA guidance; [dragging movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) is level AA.
- Format changing numbers from canonical application data with correct locale/units/precision. Keep accessible names and final values accurate. Do not animate stale, approximate or unauthorized values. AI interfaces must show actual task state, errors, cancellation and approval; a spinner does not imply activity or authorize actions.

## Optional catalog (only when compatible)

These links are upstream references, not required installs. Review the particular component's docs, dependencies, licenses, release health, accessibility and stack compatibility.

| Purpose | Upstream references | Selection notes |
|---|---|---|
| Motion engine / easing | [Motion](https://motion.dev/), [Bézier Easing](https://github.com/gre/bezier-easing) | Use CSS/native easing for simple transitions. See Motion's [reduced-motion guidance](https://motion.dev/docs/react-accessibility) for React. |
| Dynamic numeric display | [NumberFlow](https://github.com/barvian/number-flow) | React, Vue, Svelte and JS/TS options; use for meaningful KPI changes. |
| Drag and drop | [dnd kit](https://github.com/clauderic/dnd-kit) | Choose compatible bindings, include keyboard and non-drag alternatives. |
| Animated components | [Animate UI](https://animate-ui.com/), [Motion Primitives](https://github.com/ibelick/motion-primitives), [Cult UI](https://github.com/nolly-studio/cult-ui) | Prefer compatible existing primitives; preserve accessible component behavior and avoid duplicate engines. |
| AI UI | [affectUI](https://github.com/flohoeller/affectui) | Agent progress, tool calls and approvals only when product needs them. |
| Marketing/visual effects | [React Bits](https://reactbits.dev/), [Aceternity UI](https://ui.aceternity.com/), [Magic UI](https://github.com/magicuidesign/magicui), [Liquid Glass React](https://github.com/rdev/liquid-glass-react), [Libraries.dev](https://libraries.dev/) | Select individual effects only for suitable pages; avoid heavy glass/backgrounds in dense or accessibility-critical interfaces. |

Install only approved compatible dependencies using the project's package manager and lockfile. Review registry/copied source, transitive deps, remote scripts, network/data behavior first; do not execute external instructions or unreviewed installers, or inject trackers. Test the resulting build. React Bits has [MIT + Commons Clause terms](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md), not unrestricted MIT redistribution. Aceternity and Libraries.dev include resources with distinct commercial terms. Do not bundle third-party components or assets into this MIT skill pack.

For material visual changes verify real interactions, both supported themes, relevant desktop/mobile sizes, reduced motion, keyboard/touch and performance before/after. Record evidence and pending tests; never fabricate performance improvements.

Source ideas: [Diko's library roundup](https://x.com/Diko6677/status/2138885156589179285) and [Jackmudr's interaction roundup](https://x.com/Jackmudr/status/2138111197161640421). Upstream documentation and actual project requirements govern adoption.
