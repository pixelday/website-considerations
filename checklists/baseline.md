# Baseline profile

A profile is a list of checks for one kind of site. This one is the floor for any public site, whatever its tags. It is a place to start, not the whole of what applies: the tags add the rest. A check that carries a tag applies only where that tag holds. Every check in the floor is Required. The checks under "Strongly recommended" are Recommended and still worth doing on every public site. [Profiles](profiles.md) adds a profile for each common kind of site, and [Worked examples](../guides/worked-examples.md) scopes three projects from start to finish.

It does its job:

- Each top task completes on a phone and by keyboard alone ([TASK-002](../considerations/testing.md#task-002))
- Nothing private answers on the live site: no `/.git/HEAD`, `/.env` or backup files ([LNCH-023](../considerations/launch-operate.md#lnch-023))

People can read it and find their way:

- Every page declares its language ([HEAD-001](../considerations/site-basics.md#head-001)) and character set ([HEAD-002](../considerations/site-basics.md#head-002)), sets a viewport that allows zoom ([HEAD-003](../considerations/site-basics.md#head-003)) and has a unique, descriptive title ([HEAD-004](../considerations/site-basics.md#head-004))

Everyone can use it:

- Keyboard access with a skip link ([A11Y-010](../considerations/accessibility.md#a11y-010)), a visible focus ([A11Y-011](../considerations/accessibility.md#a11y-011)) and no traps ([A11Y-012](../considerations/accessibility.md#a11y-012))
- Alt text on images ([A11Y-024](../considerations/accessibility.md#a11y-024)), labels on fields ([A11Y-033](../considerations/accessibility.md#a11y-033)), logical headings ([A11Y-015](../considerations/accessibility.md#a11y-015)) and enough contrast ([A11Y-026](../considerations/accessibility.md#a11y-026))
- Pages reflow at 320 CSS px ([A11Y-029](../considerations/accessibility.md#a11y-029)) and text resizes to 200% ([A11Y-030](../considerations/accessibility.md#a11y-030))
- The core tasks pass with a screen reader, tested by hand ([A11Y-004](../considerations/accessibility.md#a11y-004))

It is safe:

- HTTPS everywhere with automated renewal ([SEC-003](../considerations/security.md#sec-003)), and `http` redirects to `https` on one canonical host ([URL-001](../considerations/infrastructure.md#url-001))
- The baseline response headers ([HDR-001](../considerations/security.md#hdr-001), [HDR-002](../considerations/security.md#hdr-002), [HDR-004](../considerations/security.md#hdr-004)), verified on a page and on the 404 ([HDR-018](../considerations/security.md#hdr-018))
- Every account that runs the site (registrar, DNS, host, CMS, analytics, repository) uses MFA and a password manager ([SEC-005](../considerations/security.md#sec-005)), and its recovery is tested ([SEC-006](../considerations/security.md#sec-006))
- No secrets in the repository, the build output or client-side code ([SEC-007](../considerations/security.md#sec-007))

It respects people and the law:

- A privacy policy, linked from every page ([PAGE-004](../considerations/site-basics.md#page-004)). The data the site collects is inventoried ([PRIV-001](../considerations/privacy-legal.md#priv-001)), and every claim in the policy matches what the served site does ([PRIV-005](../considerations/privacy-legal.md#priv-005))
- Where consent is required, it comes first ([PRIV-009](../considerations/privacy-legal.md#priv-009)). Host features that inject scripts or cookies are off unless a recorded decision turns them on ([PRIV-006](../considerations/privacy-legal.md#priv-006))
- Each image, font, icon and text has a rights basis ([LEGAL-001](../considerations/privacy-legal.md#legal-001))
- The laws that apply are identified by market, sector and audience ([LEGAL-013](../considerations/privacy-legal.md#legal-013))

It stays up, and it stays yours:

- The domain is registered to the owner and renews automatically ([INFRA-001](../considerations/infrastructure.md#infra-001))
- Accounts and billing belong to the organization, not to one person ([GOV-003](../considerations/launch-operate.md#gov-003))
- Backups exist and a restore has been tested ([OPS-006](../considerations/launch-operate.md#ops-006))
- Uptime, certificate and domain expiry are monitored ([OPS-001](../considerations/launch-operate.md#ops-001))

## Strongly recommended

These checks are Recommended, not Required, but every public site should still take them:

- The top tasks are written down, each with an entry point, an expected result and a proof ([TASK-001](../considerations/testing.md#task-001)), and they pass again on the live site with test data, on a schedule ([TASK-004](../considerations/testing.md#task-004))
- A home page that says what the site offers and for whom ([PAGE-001](../considerations/site-basics.md#page-001)), and a custom 404 that answers with a real 404 status ([PAGE-002](../considerations/site-basics.md#page-002))
- Text is proofread ([CONT-001](../considerations/content-design.md#cont-001)), and no placeholder text, sample data or staging address remains ([LNCH-006](../considerations/launch-operate.md#lnch-006))
- An automated accessibility scan on each template ([A11Y-003](../considerations/accessibility.md#a11y-003)), before the screen reader tests
- Where the site claims to need no consent banner, the claim is checked ([PRIV-007](../considerations/privacy-legal.md#priv-007))
- A terms page ([PAGE-005](../considerations/site-basics.md#page-005)) that holds a short accessibility statement ([PAGE-006](../considerations/site-basics.md#page-006)). A fuller statement on a page of its own can follow ([PAGE-012](../considerations/site-basics.md#page-012))
- Images carry `width` and `height` ([PERF-014](../considerations/client-performance.md#perf-014)), the main image is loaded eagerly and with high priority ([PERF-015](../considerations/client-performance.md#perf-015)) and scripts do not block rendering ([PERF-006](../considerations/client-performance.md#perf-006))
- The live site is the intended release ([LNCH-024](../considerations/launch-operate.md#lnch-024)), a rollback is ready ([INFRA-017](../considerations/infrastructure.md#infra-017)) and a test alert has reached its owner ([OPS-010](../considerations/launch-operate.md#ops-010))
