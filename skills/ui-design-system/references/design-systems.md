# Choose design references intentionally

Select the reference that fits the actual platform and audience; an established system may not need an external reference. Consult relevant official sections for the target version, then document the project's own decisions. These are references, not bundled component libraries or universal rules.

| Reference (official) | Useful starting point | What to derive |
|---|---|---|
| [Apple Human Interface Guidelines: layout](https://developer.apple.com/design/human-interface-guidelines/layout) | Apple-platform experiences | Native layout, safe areas, adaptable hierarchy, platform expectations |
| [Material Design 3: layout](https://m3.material.io/foundations/layout/layout-overview) and [canonical examples](https://m3.material.io/foundations/layout/canonical-examples/overview) | Android or adaptive applications | Compact/expanded layouts, navigation and content panes |
| [Microsoft Fluent 2: layout](https://fluent2.microsoft.design/layout) | Enterprise/productivity interfaces | Alignment, grouping, spacing tokens and responsive grids |
| [IBM Carbon: spacing](https://carbondesignsystem.com/building-blocks/foundations/spacing/overview) | Information-dense enterprise surfaces | Density, spacing and hierarchy |
| [Atlassian Design System: spacing](https://atlassian.design/foundations/spacing/) | Collaboration and multi-screen product suites | Consistent spatial relationships and reusable tokens |
| [Ant Design: layout](https://ant.design/docs/spec/layout/) | Web administration, dashboards and SaaS | Structured grids and content hierarchy |

Native Apple or Android guidance is most appropriate on its intended platform; a responsive web app can selectively learn without recreating native controls or copying branding. Preserve established colors, logos and typography. No universal pixel scale or breakpoint is mandated: choose one coherent scale and document rationale, adapting to actual units and density.

## Cross-platform checks

- Prefer semantic tokens over raw color/spacing literals. Names, values and storage must fit the existing stack.
- Use applicable [WCAG 2.2](https://www.w3.org/TR/WCAG22/) criteria for web content; test keyboard, contrast, focus, zoom/reflow and real usage. It is not a substitute for native platform testing or legal certification.
- Honor reduced motion, high contrast and larger text where supported. Preserve equivalent actions on compact views.
- Do not copy official documentation, visual assets, trademarks, icons or third-party code into this skill pack. Link primary sources and review licensing before reuse in a particular project.

Source idea: [Jackmudr's design-system discussion](https://x.com/Jackmudr/status/2136139188940710142). The selection workflow and project contract are original guidance informed by the official references above.
