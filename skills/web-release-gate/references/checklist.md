# Final release checklist

Select applicable checks per route/audience. Review the actual release build in a local or authorized test environment. Tests of live production must be explicitly authorized and non-mutating unless specified otherwise.

## Twenty pre-publication checks

| ID | Check | Evidence and applicability |
|---|---|---|
| W01 | Privacy notice | Actual data categories, purposes, retention, recipients and contact agree with deployed behavior; confirm requirements for the jurisdiction and owner approval. Not a generic template. |
| W02 | Terms/conditions | Determine applicability (commercial service, account, sale, etc.); confirm approved terms are accessible and match actual workflows where required. |
| W03 | No frontend secrets | Review compiled JS, source maps, public assets and environment-variable exposure; run local redacted secret scan. Public client keys must be intentionally public and restricted; never test real leaked secrets. |
| W04 | HTTPS | Verify target certificate, HTTP-to-HTTPS redirect, no mixed content, secure cookies and relevant transport controls. Don't bypass certificate warnings. Local HTTP is not proof of target readiness. |
| W05 | Cookies/consent | Inventory cookies, storage, trackers and external embeds; when consent is required verify no non-essential processing before consent, clear choices, withdrawal and persisted preferences. Do not add a banner just for essential cookies without determining requirements. |
| W06 | Search titles/descriptions | For indexable public pages, meaningful unique title and description; correct canonical, locale and intended metadata. For private routes, exclude indexing as appropriate and enforce auth. |
| W07 | Sharing preview | Public shareable pages use correct Open Graph/social metadata, absolute image URL and real accessible preview asset; avoid leaking private thumbnails or metadata. |
| W08 | Favicon | Correct identity on representative browser tabs, valid generated asset and no broken request. |
| W09 | Sitemap and robots | Include only intended public canonical URLs, confirm indexability and correct status. Private routes require authorization; robots.txt/noindex are not access controls. Never expose staging/private URLs in the sitemap. |
| W10 | Alternative text | Informative images have appropriate text alternatives; decorative ones can use empty alt. Verify icon-only controls and meaningful content in context. |
| W11 | Image optimization | Appropriate dimensions, formats, responsive variants, compression and deferred loading when useful; preserve readable quality and avoid shifting layout. |
| W12 | Loading performance | Measure representative routes and device/network conditions with available local browser profiling/Lighthouse or approved tools. Review LCP, INP, CLS, request sizes and critical path; lab evidence is not real-user field data. For significant motion/effects, check responsiveness under reduced motion and representative device constraints. Use project-appropriate budgets and report actual measurements, not invented scores. |
| W13 | Contrast | Check text, links, controls, focus, and relevant theme variants against applicable WCAG 2.2 criteria; verify reduced-motion fallback and non-drag alternatives as relevant; automated checks alone do not prove accessibility. |
| W14 | Mobile layout | Test representative desktop/mobile breakpoints, zoom/reflow, navigation, forms, keyboard focus and touch target usability. Include supported browsers; compare layouts and tokens to the established design contract (if any); don't claim Safari passed if unavailable. |
| W15 | Not-found page | Unknown routes show appropriate fallback/navigation; verify HTTP 404 (avoid soft-404 for public pages). Avoid leaking debug information. |
| W16 | Links | Verify internal routes, anchors, critical external links and assets using read-only requests/navigation; don't crawl arbitrary third-party endpoints or trigger forms. |
| W17 | Forms | Verify server-side validation, field-level accessible feedback, valid/invalid submissions, duplicate/retry behavior and appropriate auth/CSRF using synthetic test data. No real calls/messages/orders. |
| W18 | Abuse protection | Rate limits or anti-spam on exposed forms/auth where relevant; verify intended legitimate flow and rejection using safe local fixtures, not load tests or CAPTCHA bypass. |
| W19 | Analytics | Only if required/authorized: correct events, no sensitive fields, consent where applicable, no production traffic from review. Otherwise N/A; do not install tracking. |
| W20 | Clear primary action | Main user task is obvious and works end-to-end; CTA label, loading/success/failure states and keyboard access. For a utility/dashboard, demonstrate the intended primary flow instead of inventing marketing CTAs. |

## Additional release blockers to review

| ID | Check | Evidence and applicability |
|---|---|---|
| R01 | Authentication, authorization and tenant isolation | For private apps, check server/API route enforcement, object access, role restrictions, session expiry/logout, and cross-tenant denial in isolated fixtures. A hidden UI element is not authorization. |
| R02 | Technical security | Review injection, XSS/output encoding, session/cookies, CSRF, intended CORS, dependency alerts, uploaded files, redirects, CSP/security headers where applicable. Reuse local security review without claiming completeness from static scans. |
| R03 | Critical flows and error behavior | Use verified build and representative roles to test main journeys, empty/error states, timeout/retry and failure recovery. Record exact commands/observations; no uncaught sensitive error messages. For dashboards, check accessible text/table alternatives and exports against the displayed filtered aggregates, scope and as-of timestamp; do not send unauthorized raw records to the browser. |
| R04 | Build and target configuration | Confirm reproducible build/version, endpoints, env variables, redirects, routing and isolation between environments. Check migrations and compatibility on an isolated database if applicable. No hardcoded production credentials or stale URLs. |
| R05 | Recovery and operation | Confirm release/rollback path, backup/restore verification for persistent state, health/readiness, error logging/monitoring without PII, responsible owner and known dependencies. If hosting is not yet available, mark target-specific checks pending. |
| R06 | Post-release smoke plan | Define a minimal check of target version, HTTPS, intended routes, main journeys and errors, with agreed rollback criteria; execute only after an authorized deployment. Never mark a future check passed. |

References: [OWASP ASVS](https://asvs.owasp.org/) for technical application security, [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for accessibility, [Google Search Central](https://developers.google.com/search/docs/crawling-indexing/robots/intro) for public search visibility, and [Web Vitals](https://web.dev/articles/vitals) for web performance. These references inform reviews; applicability and actual compliance require separate evidence.
