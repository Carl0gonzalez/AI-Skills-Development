# UI tools: informational reference index

[English](UI-TOOL-REFERENCES.md) | [Español](UI-TOOL-REFERENCES.es.md)

**Last initial review: 2027-01-01.** This is a reference index for human research, not an approved list, dependency catalog, skill instruction, installation guide or security certification. No listed tool is required or installed by this pack. Do not load this document for routine frontend work. Consult it only when existing platform features/components cannot meet a concrete requirement.

The entries below link to primary sources. Repository activity, license and initial review scope are observations on the stated date and can change. No runtime or production integration was tested. Items with material unresolved security or provenance concerns were omitted. Tools with limited reviews must not be treated as pre-approved; omitted tools must not be inferred to be safe.

## Initial research candidates

These three have a verified upstream repository and an initial review of released package manifests and archive integrity. Their inspected versions had no matching known advisories in the initial OSV queries. This does not establish security or project-specific compatibility.

| Tool and official source | Use only if needed | License / version examined | Upstream activity at review |
|---|---|---|---|
| [Motion](https://motion.dev/) · [source](https://github.com/motiondivision/motion) | Advanced transitions and gestures beyond native options | MIT / 15.1.0 | [2026-12-31](https://github.com/motiondivision/motion/commit/50300ac431f071ce3cc063a16f4712bcbac0e99f) |
| [dnd kit](https://dndkit.com/) · [source](https://github.com/clauderic/dnd-kit) | Drag-and-drop requiring accessible alternatives | MIT / React 0.5.4 and core 6.3.1 (different API generations) | [2026-12-18](https://github.com/clauderic/dnd-kit/commit/5fb553acf8c1b76812db82f595290903ebd56508) |
| [Bézier Easing](https://github.com/gre/bezier-easing) | Programmatic easing only when native CSS/platform easing is insufficient | MIT / 3.2.0 | [2026-12-19](https://github.com/gre/bezier-easing/commit/687cbdfebba7edb2428c4760e035a6944a03f4d9) |

## Additional sources (component-specific review pending)

For these collections, only selected public samples, associated manifests or licenses were inspected. No collection-wide finding, installation path, registry or MCP service is approved.

| Tool and official source | Potential narrowly scoped use | License / caveat | Upstream activity at review |
|---|---|---|---|
| [Magic UI](https://magicui.design/) · [source](https://github.com/magicuidesign/magicui) | Individual visual/indicator components | MIT repository; verify selected component and all dependencies | [2027-01-01](https://github.com/magicuidesign/magicui/commit/d9bc8c7603c04a8e7a19fdb2573cd33185eec7e8) |
| [Cult UI](https://www.cult-ui.com/) · [source](https://github.com/nolly-studio/cult-ui) | Individual interface patterns | MIT repository; resolve nested registry references | [2026-10-29](https://github.com/nolly-studio/cult-ui/commit/d71b1428b811c2779d46ea41b7ef8c9f9c9991c2) |
| [React Bits](https://reactbits.dev/) · [source](https://github.com/DavidHDev/react-bits) | A chosen presentation effect | [MIT + Commons Clause](https://github.com/DavidHDev/react-bits/blob/4c1952cc331503abf366deb89df63eaca81f74d3/LICENSE.md); redistribution restrictions | [2027-01-01](https://github.com/DavidHDev/react-bits/commit/4c1952cc331503abf366deb89df63eaca81f74d3) |
| [Aceternity UI](https://ui.aceternity.com/) | A chosen presentation component | Free and commercial resources have separate terms; complete public source repository not confirmed | Official site and [registry docs](https://ui.aceternity.com/docs/cli); repository activity unverified |
| [Animate UI](https://animate-ui.com/) · [source](https://github.com/imskyleen/animate-ui) | A chosen compatible animation primitive | [MIT + Commons Clause](https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/LICENSE.md); component and installer review required | [2026-12-21](https://github.com/imskyleen/animate-ui/commit/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb) |
| [affectUI](https://www.affectui.com/) · [source](https://github.com/flohoeller/affectui) | Visual representation of actual agent/task state | MIT repository; source component only, no external MCP connection | [2026-12-31](https://github.com/flohoeller/affectui/commit/5f44064aa6432b45fbe486bc8f8229504fbeec54) |
| [Libraries.dev](https://libraries.dev/) · [source](https://github.com/Jakubantalik/Libraries.dev) | Individual visual-only effect | MIT for reviewed code packages; models and commercial features have distinct terms and are outside this index | [2026-12-24](https://github.com/Jakubantalik/Libraries.dev/commit/3ea7a872c6d1e4ce0176c52925307891dde8d855) |

## Before adopting any external resource

Use the current [interaction guidelines](../skills/frontend-development/references/interaction-patterns.md). Record the concrete unmet need, actual project stack, official source and selected release, license, artifact integrity/provenance, actual dependency tree and advisory results, code/installer and data-access review, performance/accessibility evidence and authorization. Reassess on every version change; do not install from a URL, use a remote registry, activate a third-party agent skill or connect an external MCP solely because an entry appears here. No third-party source or assets are distributed in this documentation.
