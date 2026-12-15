# Automated tools pass

An acceptance bar: five free tools run on every template, and the checks they test become Required for a project that chooses this bar at scoping, whatever their mark elsewhere. The bar adds no checks of its own.

As of December 2026. Tools change what they test from one release to the next, so record the version each run used. The mappings below were read from each tool's own documentation and rule lists on December 14, 2026.

## What passing means

Run each tool on every template and on each page a core task starts from. Record the tool, its version, the page and the date.

- **Lighthouse** (13.8.0): no failed audit in Accessibility, Best practices and SEO that applies to the page, and the project's budget met in Performance ([PERF-004](../considerations/client-performance.md#perf-004)). An audit that does not apply, or fails for a recorded reason, is reported as such
- **axe DevTools** (axe-core 4.14.1): no violations of rules tagged WCAG A or AA. Each "needs review" result is checked by hand
- **WAVE**: no Errors and no Contrast Errors. Each Alert is reviewed
- **Nu Html Checker**: each error is fixed or recorded with a reason. The checker says it is "not a pass/fail certification mechanism", so its errors are findings to resolve, not a verdict
- **Schema Markup Validator**: no errors in the structured data each template ships

A tool that passes is evidence for the checks below, not their whole test. A check with parts no tool can see, such as keyboard use of a core task, passes only when those parts pass too.

## Checks this bar makes Required

Checks already Required are listed too, because a tool result is evidence for them.

| Check | Tools that test it |
|---|---|
| [A11Y-003](../considerations/accessibility.md#a11y-003) | All five: the automated scan itself |
| [A11Y-010](../considerations/accessibility.md#a11y-010), [A11Y-014](../considerations/accessibility.md#a11y-014), [A11Y-015](../considerations/accessibility.md#a11y-015), [A11Y-016](../considerations/accessibility.md#a11y-016), [A11Y-017](../considerations/accessibility.md#a11y-017), [A11Y-018](../considerations/accessibility.md#a11y-018), [A11Y-020](../considerations/accessibility.md#a11y-020), [A11Y-024](../considerations/accessibility.md#a11y-024), [A11Y-026](../considerations/accessibility.md#a11y-026), [A11Y-027](../considerations/accessibility.md#a11y-027), [A11Y-028](../considerations/accessibility.md#a11y-028), [A11Y-031](../considerations/accessibility.md#a11y-031), [A11Y-033](../considerations/accessibility.md#a11y-033), [A11Y-038](../considerations/accessibility.md#a11y-038), [A11Y-039](../considerations/accessibility.md#a11y-039), [A11Y-041](../considerations/accessibility.md#a11y-041), [A11Y-042](../considerations/accessibility.md#a11y-042), [A11Y-044](../considerations/accessibility.md#a11y-044) | axe, and Lighthouse Accessibility, which runs axe rules. WAVE for those under its criteria (below) |
| [HEAD-001](../considerations/site-basics.md#head-001) | Lighthouse (`doctype`, `html-has-lang`), axe, WAVE, Nu |
| [HEAD-002](../considerations/site-basics.md#head-002) | Lighthouse (`charset`), Nu |
| [HEAD-003](../considerations/site-basics.md#head-003) | Lighthouse (`meta-viewport`, viewport insight), axe |
| [HEAD-004](../considerations/site-basics.md#head-004) | Lighthouse (`document-title`), axe, WAVE |
| [HEAD-005](../considerations/site-basics.md#head-005) | Lighthouse (`meta-description`) |
| [HEAD-006](../considerations/site-basics.md#head-006) | Lighthouse (`canonical`) |
| [HEAD-009](../considerations/site-basics.md#head-009) | Lighthouse (`hreflang`), where the site has more than one language |
| [SEO-001](../considerations/search-marketing.md#seo-001) | Lighthouse (`crawlable-anchors`) |
| [SEO-010](../considerations/search-marketing.md#seo-010) | Schema Markup Validator, Lighthouse (`structured-data`, a manual audit) |
| [FILE-001](../considerations/site-basics.md#file-001) | Lighthouse (`robots-txt`) |
| [LNCH-019](../considerations/launch-operate.md#lnch-019) | Lighthouse (`is-crawlable`), on pages meant to be indexed |
| [SEC-003](../considerations/security.md#sec-003) | Lighthouse (`is-on-https`) |
| [URL-001](../considerations/infrastructure.md#url-001) | Lighthouse (`redirects-http`) |
| [URL-006](../considerations/infrastructure.md#url-006) | Lighthouse (`redirects`) |
| [HDR-001](../considerations/security.md#hdr-001) | Lighthouse (`csp-xss`, `clickjacking-mitigation`) |
| [HDR-002](../considerations/security.md#hdr-002) | Lighthouse (`has-hsts`) |
| [HDR-007](../considerations/security.md#hdr-007) | Lighthouse (`origin-isolation`) |
| [HDR-009](../considerations/security.md#hdr-009) | Lighthouse (`clickjacking-mitigation`) |
| [UX-008](../considerations/content-design.md#ux-008) | Lighthouse (`geolocation-on-start`, `notification-on-start`) |
| [UX-010](../considerations/content-design.md#ux-010) | Lighthouse (`paste-preventing-inputs`) |
| [CLNT-002](../considerations/client-performance.md#clnt-002) | Lighthouse (`baseline`) |
| [QA-004](../considerations/testing.md#qa-004) | Nu (the HTML part), with axe and Lighthouse for accessibility and performance |
| [QA-009](../considerations/testing.md#qa-009) | Lighthouse (`errors-in-console`, `inspector-issues`) |
| [PERF-004](../considerations/client-performance.md#perf-004) | Lighthouse Performance, against the project's budget |
| [PERF-006](../considerations/client-performance.md#perf-006) | Lighthouse (render-blocking insight) |
| [PERF-012](../considerations/client-performance.md#perf-012), [PERF-013](../considerations/client-performance.md#perf-013) | Lighthouse (image delivery insight, `image-size-responsive`) |
| [PERF-014](../considerations/client-performance.md#perf-014) | Lighthouse (`unsized-images`) |
| [PERF-015](../considerations/client-performance.md#perf-015) | Lighthouse (LCP discovery insight) |
| [PERF-020](../considerations/client-performance.md#perf-020) | Lighthouse (font display insight), where the site loads web fonts |
| [CACHE-001](../considerations/infrastructure.md#cache-001) | Lighthouse (cache insight) |
| [CACHE-005](../considerations/infrastructure.md#cache-005) | Lighthouse (`bf-cache`) |
| [INFRA-007](../considerations/infrastructure.md#infra-007) | Lighthouse (modern HTTP insight) |

## What each tool tests

### Lighthouse

Lighthouse 13.8.0 runs 77 audits in Accessibility, 21 in Best practices, 11 in SEO and 50 in Performance. 51 of the Accessibility audits are axe rules tagged WCAG A or AA, so the table under axe holds for them. Its new Agentic browsing category (`llms-txt`, WebMCP and others) is left out of this bar while those formats settle ([Radar](../reference/radar.md)).

Sources: [GoogleChrome/lighthouse: v13.8.0](https://github.com/GoogleChrome/lighthouse/releases/tag/v13.8.0), its [default configuration](https://github.com/GoogleChrome/lighthouse/blob/v13.8.0/core/config/default-config.js) and [audit titles](https://github.com/GoogleChrome/lighthouse/blob/v13.8.0/shared/localization/locales/en-US.json), [Chrome for Developers: Lighthouse overview](https://developer.chrome.com/docs/lighthouse/overview)

### axe DevTools

axe DevTools runs Deque's axe-core engine. axe-core 4.14.1 has 64 rules tagged WCAG 2.0, 2.1 or 2.2 at Level A or AA. They test these success criteria, which reach these checks through the [WCAG 2.2 crosswalk](../considerations/accessibility.md#wcag-22-crosswalk):

| Criterion | Checks |
|---|---|
| 1.1.1 | [A11Y-024](../considerations/accessibility.md#a11y-024) |
| 1.2.2 | [A11Y-039](../considerations/accessibility.md#a11y-039) |
| 1.3.1 | [A11Y-015](../considerations/accessibility.md#a11y-015), [A11Y-044](../considerations/accessibility.md#a11y-044) |
| 1.3.5 | [A11Y-038](../considerations/accessibility.md#a11y-038) |
| 1.4.1 | [A11Y-027](../considerations/accessibility.md#a11y-027) |
| 1.4.3 | [A11Y-026](../considerations/accessibility.md#a11y-026) |
| 1.4.4 | [HEAD-003](../considerations/site-basics.md#head-003) |
| 1.4.12 | [A11Y-031](../considerations/accessibility.md#a11y-031) |
| 2.2.1 | [A11Y-042](../considerations/accessibility.md#a11y-042) |
| 2.2.2 | [A11Y-041](../considerations/accessibility.md#a11y-041) |
| 2.4.1 | [A11Y-010](../considerations/accessibility.md#a11y-010) |
| 2.4.2 | [A11Y-014](../considerations/accessibility.md#a11y-014), [HEAD-004](../considerations/site-basics.md#head-004) |
| 2.4.4 | [A11Y-028](../considerations/accessibility.md#a11y-028) |
| 2.5.3 | [A11Y-018](../considerations/accessibility.md#a11y-018) |
| 2.5.8 | [A11Y-020](../considerations/accessibility.md#a11y-020) |
| 3.1.1 | [HEAD-001](../considerations/site-basics.md#head-001) |
| 3.1.2 | [A11Y-016](../considerations/accessibility.md#a11y-016) |
| 3.3.2 | [A11Y-033](../considerations/accessibility.md#a11y-033) |
| 4.1.2 | [A11Y-017](../considerations/accessibility.md#a11y-017) |

axe also has rules under 1.4.2, 2.1.1 and 2.1.3. No check here rests on 1.4.2, and keyboard access (2.1.1) is a manual test ([TASK-002](../considerations/testing.md#task-002)), which one automated rule does not pass.

Sources: [dequelabs/axe-core: v4.14.1](https://github.com/dequelabs/axe-core/releases/tag/v4.14.1) and its [rule descriptions](https://github.com/dequelabs/axe-core/blob/v4.14.1/doc/rule-descriptions.md), [Deque: axe DevTools for Web](https://docs.deque.com/devtools-for-web/4/en/welcome-axe-devtools)

### WAVE

WebAIM maps WAVE's Errors to these success criteria: 1.1.1, 1.3.1, 1.4.3, 2.1.1, 2.2.1, 2.2.2, 2.4.1, 2.4.2, 2.4.4, 2.4.6, 3.1.1, 3.3.2 and 4.1.2. The checks are those of the axe table for the same criteria, and [A11Y-015](../considerations/accessibility.md#a11y-015) for 2.4.6. WAVE says itself that it "cannot tell you if your web content is accessible".

Sources: [WebAIM: WAVE Help](https://wave.webaim.org/help), [WebAIM: WAVE documentation](https://wave.webaim.org/api/docs?format=html), [WebAIM: WAVE items mapped to WCAG](https://docs.google.com/spreadsheets/d/1oSyK4QiyHf1zx-xrc4P9M7efYVv0vohNxVWjeHan8Iw/edit)

### Nu Html Checker

The W3C's Nu Html Checker reports where markup does not conform to HTML. It is "intended solely as a checker, not as a pass/fail certification mechanism", and a page with no errors today may show some after the checker adds new ones.

Source: [W3C: About the Nu Html Checker](https://validator.w3.org/nu/about.html)

### Schema Markup Validator

The Schema Markup Validator lists the schema.org objects it finds on a page, with the errors and warnings for each. It checks the vocabulary, not whether a search engine shows a rich result.

Source: [Schema.org: Schema Markup Validator](https://validator.schema.org/)
