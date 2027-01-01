# AI Skills for Software Development

![AI Skills for Development: seven technology-agnostic skills for architecture, implementation, interface design, quality and security](docs/assets/ai-skills-development-banner.svg)

[English](README.md) | [Español](README.es.md)

A collection of seven technology-agnostic AI agent skills for software architecture, backend and frontend development, UI design systems, automated testing, code review, and security. Choose the relevant layer based on the real project, not a fixed framework.

## Skills

| Skill | When to use |
|---|---|
| [software-architecture](skills/software-architecture/SKILL.md) | Material design decisions, boundaries, contracts and data ownership |
| [backend-development](skills/backend-development/SKILL.md) | APIs, services, jobs, integrations and persistence |
| [frontend-development](skills/frontend-development/SKILL.md) | User-facing implementation, accessibility, responsive UI and interaction feedback |
| [ui-design-system](skills/ui-design-system/SKILL.md) | Establish or evolve design tokens, identity, adaptive patterns and shared visual contracts |
| [software-quality-gate](skills/software-quality-gate/SKILL.md) | Regressions, unit/integration/E2E tests and evidence |
| [software-security-review](skills/software-security-review/SKILL.md) | Defensive review, local static checks, auth and data protection |
| [web-release-gate](skills/web-release-gate/SKILL.md) | Final web publication readiness only; evidence, blockers, go/no-go |

The skills work without the marketplace plugins. Reuse the existing project's commands and frameworks. If the work specifically concerns iDempiere, use [AI-Skills-Idempiere](https://github.com/Carl0gonzalez/AI-Skills-Idempiere) for platform-specific architecture, dictionary, OSGi and tests.

## Install in Codex

On your development computer, clone the repository and run from its root (Python 3.11+):

```bash
python3 install.py          # preview only
python3 install.py --apply  # link the seven skills to ~/.agents/skills
```

For updates, pull the repository and rerun the same preview/apply commands; existing matching links are retained. Open a new Codex chat. Use `$software-architecture`, for example. The installer rejects conflicting files and duplicate names in the legacy global location; it does not change AGENTS.md, plugin settings, model choices or other projects. Keep this checkout at its installed path; to remove only matching links use `python3 install.py --uninstall --apply`. If you already have coding principles, compare and merge the [optional AGENTS template](AGENTS.template.md) manually.

## Marketplace complements

| Plugin | Usage |
|---|---|
| [Build Web Apps](https://github.com/openai/plugins/tree/main/plugins/build-web-apps) | Frontend builder, browser testing, React/shadcn, databases/payments when relevant |
| [Superpowers](https://github.com/openai/plugins/tree/main/plugins/superpowers) | Focused brainstorming, planning, TDD, systematic debugging and verification |
| [Build Web Data Visualization](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization) | Optional for dashboards, charts, maps |
| [Expo](https://github.com/openai/plugins/tree/main/plugins/expo) and [Test Android Apps](https://github.com/openai/plugins/tree/main/plugins/test-android-apps) | Optional for mobile apps; emulator/SDK requirements must be available |

From the Codex CLI on your local computer, install only the plugins needed:
```bash
codex plugin add build-web-apps@openai-curated
codex plugin add superpowers@openai-curated
# Optional when building data-rich web applications:
codex plugin add build-web-data-visualization@openai-curated
codex plugin list
```
Alternatively select them in Codex's Plugins interface. Availability and plugin versions depend on the configured marketplace/client.

## Choose a workflow

| Task | Suggested skills |
|---|---|
| Service or API | `backend-development`, `software-quality-gate`; architecture/security for meaningful contract or trust-boundary changes |
| Web UI | `frontend-development` and quality checks; Build Web Apps or existing browser QA when available |
| New or substantial shared UI design | `ui-design-system`, implementation and quality skills; preserve existing design contract |
| Mobile, tooling or automation | Applicable implementation and quality skills; optional Expo/Android tools for mobile |
| Sensitive code or data | `software-security-review` and regression evidence; no CI or publication |
| Intended web publication | `web-release-gate` only at the final readiness stage, not ordinary web development |
| iDempiere platform work | [AI-Skills-Idempiere](https://github.com/Carl0gonzalez/AI-Skills-Idempiere) version-specific skills; optional general skills only for a distinct external component or publication review |

## Use proportionately

Start with the existing project instructions and a direct agent for a small change. For complex work use the architecture skill and suitable planning methodology (not two competing plans), the relevant implementation skill, and then the quality/security gates. If `desarrollo-flujo`, `desarrollo-qa-frontend` or existing general development roles are present, reuse them instead of duplicating orchestration. Delegate only when it adds distinct value and is authorized. No automatic external actions, commits, deploys, production tests or monitors are triggered by these skills.

See [local security tools](skills/software-security-review/references/local-tools.md); local scans use installed Gitleaks and Semgrep with focused rules. CodeQL/Codex Security are optional targeted reviews; use appropriate language support and license. No CI changes or result uploads.

**UI design:** use `$ui-design-system` when establishing or materially changing shared visual rules, not for routine UI fixes. Reuse project design documentation or adapt the [DESIGN.md template](skills/ui-design-system/references/DESIGN.template.md); select relevant [official design references](skills/ui-design-system/references/design-systems.md). The [interaction guidelines](skills/frontend-development/references/interaction-patterns.md) cover accessible, responsive motion with no recommended library catalog. Reuse what the project already has; evaluate external alternatives only for a concrete unmet need, including supply-chain security and licensing before adoption. Check real layouts, accessibility and performance, not only screenshots. External code/assets are not bundled. A separate [informational reference index](docs/UI-TOOL-REFERENCES.md) is available for human research only; it is not a recommendation or installation list.

**Web publication:** invoke `$web-release-gate` only for an intended website/web app publication or final readiness audit. Its [26 checks](skills/web-release-gate/references/checklist.md) cover public-site SEO and privacy, accessibility, responsiveness, performance, security, critical workflows and release recovery. Classify public/private/mixed routes and record PASS, FAIL, PENDING or N/A with evidence; release blockers prevent GO. Use the [report format](skills/web-release-gate/references/report.md). Ordinary development does not use this gate, and neither GO nor the skill authorizes deployment.

## Validation

```bash
python3 -m unittest discover -s tests -v
```

Installer tests cover preview, upgrade from five or six to seven, repeat installation, conflicts and uninstall; scanner tests use temporary repositories and synthetic data. Install Gitleaks and Semgrep for scanner tests; missing tools are reported as skipped/incomplete, not passing. Skill format validation and fixture tests do not establish comprehensive security or runtime compatibility with every framework.

## License

This project is distributed under the [MIT License](LICENSE). Original attribution and third-party notices are preserved in [NOTICE.md](NOTICE.md). External tools and marketplace plugins retain their respective licenses.
