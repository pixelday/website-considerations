# Website considerations

This is a general reference for planning, building and auditing websites on any tech stack. The [Scoping questions](#scoping-questions) determine what applies. Add project-specific considerations and turn applicable items into acceptance criteria. No finite checklist covers every project. Laws, standards, browser support and service policies change. Verify applicable versions and deadlines against authoritative sources at project start and before release, recording the source and review date.

**Notice**: This reference is general information, published free and as is. It is not legal, security, accessibility or compliance advice, and it does not replace a qualified professional where you operate. It may be wrong, incomplete or out of date. Marks are the authors' recommendations. A row states a legal requirement only where it names a law, and only as far as that law applies to you. Configuration values are examples: test them on your own systems first, because some (HSTS, DNSSEC, DMARC enforcement, `CAA`, permanent redirects) are slow or impossible to undo. A completed checklist does not establish security, accessibility or legal compliance. To the extent the law allows, the authors and contributors accept no liability for loss arising from its use. Nothing here limits liability that the law does not allow to be limited.

**First principles**: A website is a set of related resources (such as hypertext and images) and interactions reached through web addresses, usually over HTTP(S). It may be public, authenticated, private, local or embedded in an app. A site can publish content, provide a product or service, market an offering, serve as a topic hub or support a wider, multi-surface strategy.

## Table of contents

- [Categories](#categories)
   - [Development process](#development-process)
   - [Function](#function)
   - [Ethics](#ethics)
   - [Content](#content)
   - [Usability & UX](#usability--ux)
   - [Accessibility](#accessibility)
   - [Aesthetics](#aesthetics)
   - [Brand adherence](#brand-adherence)
   - [Client agnosticism & resilience](#client-agnosticism--resilience)
   - [Internationalization & localization](#internationalization--localization)
   - [Security](#security)
   - [Privacy & data protection](#privacy--data-protection)
   - [Legal & compliance](#legal--compliance)
   - [Infrastructure & services](#infrastructure--services)
   - [Application & data](#application--data)
   - [Maintainability & scalability](#maintainability--scalability)
   - [Content management](#content-management)
   - [Performance & optimization](#performance--optimization)
   - [Sustainability](#sustainability)
   - [Search & discoverability](#search--discoverability)
   - [AI & agents](#ai--agents)
   - [Marketing & distribution](#marketing--distribution)
   - [Forms & transactional email](#forms--transactional-email)
   - [Third-party services & embeds](#third-party-services--embeds)
   - [Analytics & measurement](#analytics--measurement)
   - [Quality assurance & testing](#quality-assurance--testing)
   - [Launch strategy](#launch-strategy)
   - [Monitoring & operations](#monitoring--operations)
   - [Maintenance, governance & handover](#maintenance-governance--handover)
   - [Conditional features](#conditional-features)
- [Detailed checklist](#detailed-checklist)
   - [How to use this checklist](#how-to-use-this-checklist)
   - [Scoping questions](#scoping-questions)
   - [Regulations and standards](#regulations-and-standards)
   - [Core tasks](#core-tasks)
   - [1. Required pages](#1-required-pages)
   - [2. Root and `/.well-known/` files](#2-root-and-well-known-files)
   - [3. Icons and manifest](#3-icons-and-manifest)
   - [4. Every page's `<head>`](#4-every-pages-head)
   - [5. Share / social tags](#5-share--social-tags)
   - [6. Structured data (JSON-LD)](#6-structured-data-json-ld)
   - [7. HTTP headers (pages, 404 and assets)](#7-http-headers-pages-404-and-assets)
   - [8. Caching and cache busting](#8-caching-and-cache-busting)
   - [9. Redirects and URL policy](#9-redirects-and-url-policy)
   - [10. DNS and email authentication](#10-dns-and-email-authentication)
   - [11. Build / production optimizations](#11-build--production-optimizations)
   - [12. Accessibility checks](#12-accessibility-checks)
   - [13. Privacy and consent checks](#13-privacy-and-consent-checks)
   - [14. Pre-launch](#14-pre-launch)
   - [15. Launch day](#15-launch-day)
   - [16. Post-launch (first 4–8 weeks)](#16-post-launch-first-48-weeks)
   - [17. Recurring maintenance](#17-recurring-maintenance)
- [Future / on the radar](#future--on-the-radar)
- [Deliberately skipped](#deliberately-skipped)
- [Caveats](#caveats)
- [Sources](#sources)

---

## Categories

Category sections state principles and the [Detailed checklist](#detailed-checklist) supplies specific checks. Audit applicable category bullets as well as table rows. A table does not exhaust its category.

### Development process

- Discovery comes first: users, stakeholders, competitors, existing content (inventory/audit) and technical constraints are understood
- Goals, budget, timeline, skills and decision-makers are identified. The budget covers running costs (domain, hosting, licenses, services, maintenance) as well as the build. One person may fill every role. Larger projects name relevant reviewers across communications, marketing, design, engineering, operations, security, privacy and legal. A responsibility model such as RACI is used when useful
- A definition of done, acceptance criteria and a browser support policy exist before build starts
- Decisions that are costly to reverse are made first and recorded: URL structure, rendering model, content model and CMS, identity provider, hosting region and data residency, locale URL strategy and the accessibility target
- Practices are chosen for user needs, risk, browser support and maintainability, using current standards and official documentation. Novelty alone does not justify a tool
- The stack is a recorded decision: the simplest option that meets the content and interactivity needs (plain HTML, a static generator, a content or application framework, a CMS, a hosted builder), weighed for JavaScript shipped by default, hosting portability, security record and who will maintain it. An AI tool's first choice of stack is weighed like any other option. The framework's own production and security checklists apply on top of this document
- What to do in-house, license, commission or generate is decided. Specialist help may cover copywriting/editing, localization, photography/video, illustration, graphic/UX design, design engineering or 3D art. Portfolios and sample work are matched to the brief
- Commissioned work has an agreed brief, fee, schedule, revisions, acceptance criteria, usage rights and editable source deliverables. Responsibility for releases, attribution, accessibility, localization and future updates is recorded
- The work then loops: set up architecture (web hosting, build system, frameworks), write text and produce media, design then build page elements, enter data and content, test, deploy, analyze usage data for effectiveness, repeat

### Function

- The site has clearly defined core business, product, design and technical goals
- The site achieves these goals, measured against the KPIs in [Analytics](#analytics--measurement)
- The site's primary type is identified (brochure, publication, documentation, store, booking, community, portal, web app, public service), along with whether its content is static, dynamic or user-generated
- Primary audiences and their top tasks are named
- The revenue model is a decision (none, direct sales, subscriptions, bookings, lead generation, ads, affiliate links, sponsorship, membership, donations, paywall). Each brings obligations (see [Conditional features](#conditional-features))
- The site's role among the organization's other properties (apps, other sites, marketplaces, social profiles) is named, with one source of truth for shared content, accounts, legal documents and design tokens

### Ethics

- **Social responsibility**: People this work could affect negatively are identified, along with how that impact is assessed
- **Diversity and inclusion**: The needs of a diverse range of people are considered, and anyone who might be excluded from the benefits of this work is identified (see [Accessibility](#accessibility))
- **Transparency and accountability**: How the system works is communicated clearly, and someone is accountable for the errors it makes
- **Honest design**: No dark patterns (confirmshaming, pre-ticked boxes, hidden costs, hard cancellation, fake urgency). No hidden instructions aimed at visitors' AI agents
- **Safety of users at risk**: Where a visit could endanger someone (abuse, health, immigration or legal trouble), pages offer a quick exit, messages and notifications reveal nothing in a subject line or preview, and an essential service keeps a route that needs no website
- **AI and provenance**: AI-generated content and any AI feature on the site are disclosed where it matters
- See also [Privacy & data protection](#privacy--data-protection) and [Sustainability](#sustainability)

### Content

- Content is truthful, informative and useful
- Text is correctly spelled, grammatical and concise, in a consistent voice
- Image, video and audio content is clear and purposeful and meets the agreed quality and audience-fit criteria
- Assets are sourced deliberately: original work, commissions, stock media, open resources or generated material. Examples include [Unsplash](https://unsplash.com/license), [Pexels](https://www.pexels.com/license/), [Adobe Stock](https://helpx.adobe.com/stock/web/common-questions/usage-licensing.html), [Google Fonts](https://fonts.google.com/faq) and [Lucide icons](https://lucide.dev/license). Each asset's terms are checked. Free access does not establish unrestricted rights
- **Plain language**: Reading level suits the audience, jargon is explained and inclusive language is used
- **Information architecture**: Well-structured, user-focused content hierarchies and flows that anticipate users' needs and attention spans
- **Trust signals**: Clear ownership, about and contact information, authorship and dates where relevant. Material corrections are noted where they are made
- A support or feedback route is named, with the response time people can expect
- **Governance**: Every page has an owner and a review date, and outdated content is updated, redirected or removed
- Empty, loading, zero-result, error and success states are written, not left to defaults
- Markdown content has a defined dialect, extensions and raw HTML policy. A specimen page tests default styles for headings 1–6, paragraphs, links, emphasis, nested lists, blockquotes, images, inline/fenced code and thematic breaks, plus supported tables, task lists, footnotes, math and other extensions. Long content, narrow screens, themes and interactive states are checked. Untrusted rendered HTML is sanitized

### Usability & UX

- Users achieve their goals efficiently and painlessly
- Views and navigation are intuitive and use familiar patterns
- Functional UI looks and feels smooth, solid and snappy
- Error messages exist for likely edge cases, explain what happened and say how to recover
- Non-sensitive state worth sharing (search, filters, tabs, page) lives in the URL. Unsaved input survives errors and expired sessions. Destructive actions ask for confirmation or offer undo
- Direct links and refresh open the intended view. Back and Forward restore state and scroll position, and links can be opened in a new tab. Client-side navigation updates the title, moves focus to the new content and announces the change
- Users can always find their way: clear navigation, breadcrumbs where deep, search where large, a helpful 404
- Permission prompts (notifications, location, camera) appear only after a related user action. Nothing covers content on arrival except a notice the law requires (consent, age check)
- Browser behavior is left alone: no scroll-jacking, and text selection, copy, paste, zoom and the context menu keep working
- User feels safe, confident and well taken care of
- User is delighted. Fun stuff and easter eggs (budget-permitting) never get in the way

### Accessibility

- Accessibility target and applicable legal or contractual requirements are recorded, with WCAG 2.2 Level AA as the default build target
- Content is usable with screen readers, keyboard-only input, voice control, zoom and captions
- Downloadable documents (PDF, office files) are accessible too, or have an HTML equivalent
- Semantic HTML first, with native `<dialog>`, `popover` and `<details>` before custom widgets. ARIA only when native elements cannot do the job
- Color, contrast, text size, spacing and motion respect user needs and OS preferences
- Accessibility is tested manually with real assistive technology, not only automated tools
- No accessibility overlays
- Third-party components and embeds meet the same standard, and the editing interface works for editors with disabilities (ATAG 2.0). Vendors are asked for an ACR before adoption, and contracts name the target
- A public accessibility statement exists and offers a feedback route
- An Accessibility Conformance Report (ACR, on the VPAT template) is kept current where buyers ask for one

### Aesthetics

- Presentation supports the purpose, audience and brand
- Design is simple and clean and applies graphic design principles (e.g. grids, color, typography, negative space)
- Subtle interactions and transition animations enhance (but do not overpower) the experience and respect reduced-motion preferences
- Repeated UI uses consistent components and states, with reusable design tokens for color, type, spacing and motion where useful. Light and dark themes are deliberate if offered
- Quality is judged independently of production method. Filler, incoherence, visual artifacts and generic styling that undermines the purpose are rejected. Near-human faces, voices or motion may evoke an uncanny-valley response. Audience sensitivity varies, so intended users review the result

### Brand adherence

- Any existing brand, marketing and design style guidelines are followed
- Brand assets are consistent across favicon, manifest, social profiles and structured data
- A brand guide defines identity and voice, an editorial style guide defines language, and a design guide defines visual and interaction rules. A tone-of-voice guide shows how tone shifts by situation (errors, payments, bad news, legal notices), with wording to use and to avoid that writers and AI tools can follow. A design system connects rules, tokens, reusable components and documented behavior. A small site may need one short guide and a specimen page. Larger systems need ownership, versioning and an update process

### Client agnosticism & resilience

- The site is agnostic to device, input method (touch, mouse, keyboard, voice) and browser, including the in-app browsers of social and messaging apps
- The site is responsive and adapts to any screen size, orientation and zoom level
- A written browser support policy exists (e.g. Baseline Widely available plus named exceptions)
- Progressive enhancement: core content works without JavaScript where feasible, and enhancements are feature-detected. Tasks that require JavaScript have a clear capability message and an accessible alternative where needed
- The site degrades gracefully on older browsers and on slow, flaky or offline connections
- Third-party failure leaves unrelated content usable and provides a recovery path for dependent tasks without losing recoverable input
- A script error in one component does not blank the page: the failure is contained, reported and offers a way to recover
- User preferences are respected: reduced motion, contrast, color scheme, forced colors and reduced transparency. A reduced-data preference is honored where the browser sends one (`Save-Data`)
- Features the browser brings keep working: page translation, reader mode, find-in-page, password managers and autofill
- Print styles exist where pages are likely to be printed

### Internationalization & localization

- Target languages and regions are decided, along with who translates, who reviews and how updates propagate
- Internationalization engineering, translation, cultural adaptation (transcreation) and in-context review by fluent reviewers are budgeted separately. In-house, freelance or localization-service translators share a glossary, locale style guidance and update ownership
- Every page declares its language and direction, and language changes within a page are marked
- URL strategy per locale is chosen (subdirectory, subdomain or ccTLD) and alternates are linked with `hreflang`
- Users choose their language explicitly, and the choice is remembered. The site never auto-redirects solely on IP or `Accept-Language`. The switcher names each language in that language and lands on the equivalent page
- Language is separate from country, currency and delivery region: no flags for languages and no customer in the EU blocked from a store or redirected without consent because of nationality or place of residence (EU Geo-blocking Regulation)
- Layouts survive text expansion, RTL scripts and long words (logical CSS properties)
- Dates, numbers, currencies, plurals, sorting and time zones are formatted per locale (`Intl` APIs)
- Forms do not assume one culture's names, addresses, postal codes or phone formats
- Interface strings are externalized whole, alt text, metadata, emails and error messages included. No sentence is built by joining fragments, and plurals, gender and word order go through a message format (ICU MessageFormat)
- Text input works with input method editors: Enter during composition does not submit a form or search, and suggestions wait for the composed text
- Untranslated content has a stated fallback, and mixed-language pages stay out of the index
- Identifiers people type (usernames, email addresses, codes) are normalized (Unicode NFC, case folding) before comparison and uniqueness checks
- Fonts cover every script used
- Metadata, alt text, share tags, structured data, legal pages, forms and imagery are localized and culturally appropriate
- Machine translation is reviewed by a human and disclosed where appropriate
- Pseudo-localization is used to test before real translations arrive

### Security

- A brief threat model (assets, likely attackers, abuse cases) sets how deep the controls below go
- Sensitive data is protected in transit and at rest
- The architecture minimizes attack surface (e.g. SSG)
- HTTPS everywhere (TLS 1.2 minimum, 1.3 preferred) with automated certificate renewal, and security headers are set
- Third-party code is minimized, pinned, audited and integrity-checked
- All accounts (registrar, DNS, host, CMS, analytics, repo) use MFA, least privilege and a shared password manager
- Account recovery is set up and tested before it is needed: recovery codes are kept offline, and no account's recovery mailbox depends on the domain or DNS that account controls
- No secrets in the repository, the build output or client-side code. Secret scanning is on, and deploy tokens are scoped and can be rotated
- Production has debug modes, default credentials, directory listings and unused endpoints off. Admin interfaces are restricted (SSO, MFA or an allowlist)
- Domains and subdomains cannot be taken over (no dangling DNS), and platform hostnames redirect to the custom domain or carry `noindex`. A DNS record is removed before the resource it points at is released
- Forms are protected from abuse without punishing humans (see [Forms](#forms--transactional-email))
- Endpoints that run code (forms, functions, APIs, logins) are rate limited and sit behind DDoS protection, with a WAF where the host offers one. An origin behind a CDN or WAF accepts traffic only from it
- Endpoints that spend money or reputation per request (payment attempts, SMS and email sends, AI calls, on-demand image transforms) have per-visitor and per-destination limits, a challenge after repeated failures and billing alerts. Card testing and SMS pumping target these endpoints. Image transforms accept only listed sources and sizes
- The build pipeline resists supply-chain attacks: dependency install scripts run only when reviewed, new package versions wait out a cooldown, CI actions and base images are pinned by commit or digest, CI tokens are least-privilege, builds triggered by untrusted pull requests get no secrets and cannot write shared caches, and provenance is checked where available. Packages an AI tool suggests are confirmed to be the intended, established project (publisher, source repository, age and usage) before install (slopsquatting). A software bill of materials (SPDX or CycloneDX) is produced where buyers or regulation ask for one
- Security advisories have a named owner and fix deadlines set by severity, exposure and known exploitation. Urgent fixes or mitigations skip the update cycle and the dependency cooldown, and the fix is confirmed on the deployed site
- Vulnerabilities can be reported (`security.txt`) and there is an incident plan

### Privacy & data protection

- Data collected is inventoried and minimized: what, why, lawful basis, where stored, who processes it, how long it is kept
- The inventory includes what the host and CDN log in order to serve each request (IP addresses), even when the site itself collects nothing
- Data sent server to server (conversion APIs, server-side tagging, CRM and audience uploads, hashed identifiers) is in the inventory and follows the same consent and opt-out state as browser tags. Browser inspection cannot see it, so it is verified from configuration and vendor logs
- Users understand how their data is used, in plain language
- Every claim in the privacy policy matches what the served site does (e.g. "no cookies" is checked against real responses), and the policy changes in the same release as the behavior
- Consent is obtained before non-essential storage or tracking (EU/UK) and is as easy to withdraw as to give. No banner is needed if there is no non-essential storage, device access or tracking
- Anything stored on the device (localStorage, IndexedDB, caches) is disclosed and can be cleared by the user, and the site still works when storage is blocked. It is never the only copy of something the user would miss: browsers evict it, and Safari deletes script-written storage after seven days of use without interaction with the site
- Opt-out preference signals (Global Privacy Control) are honored where law requires
- Sensitive data (health, biometrics, finances, children, precise location) is avoided or specially handled. A page URL or title sent to an analytics or ad vendor can itself reveal it (a condition, a debt, a legal problem)
- Published and uploaded files carry no unintended metadata: location and device data are removed from images (color profiles kept, rights fields and Content Credentials kept on purpose), and documents ship without tracked changes, comments, hidden layers, author data or redactions that can be undone
- Vendors have data-processing agreements, and international transfers have a legal basis
- Data-subject requests can be fulfilled within legal deadlines, and there is a breach-response plan
- Retention limits allow for legal retention duties and holds. Scheduled deletion enforces them and reaches processors, logs and, on rotation, backups
- High-risk processing gets a data protection impact assessment, and a DPO or EU/UK representative is appointed where the law requires one

### Legal & compliance

- Each asset has a rights basis, such as ownership, a compatible license or public-domain status. Model and property releases are obtained where needed
- Usage of third-party code, fonts, icons and media is compatible with their licenses, and attribution requirements are met. Copyleft terms (GPL, AGPL) in dependencies are checked before adoption. A rights register records source, creator, license/version, receipt, permitted uses, modifications, attribution, releases and expiry. Webfont embedding, self-hosting/subsetting, redistribution and commercial or editorial restrictions are checked
- Content is not defamatory and does not infringe on anyone's rights (copyright, trademark). The site name, domain and handles are cleared for trademark conflicts first
- Material complies with local law, including consumer protection and advertising rules. Claims about price, environment, health, performance or competitors are substantiated before publication
- The accessibility and privacy laws that apply are identified by market, sector and audience (see [Regulations and standards](#regulations-and-standards)), not only the WCAG target
- Regulated sectors (health, finance, legal services, gambling, alcohol, education, public sector, political content) bring their own disclosures and approvals. Age-restricted content or goods bring age assurance, and several regimes no longer accept a self-declared age
- Sanctions and export controls decide whether and how any country, person or product must be refused. Where business customers ask, security attestations (SOC 2, ISO 27001) and a published subprocessor list with notice of changes are ready
- Regulated or legally required wording (disclosures, disclaimers, license numbers) is stored once, reviewed by a named person and kept as dated versions. It is used verbatim, never reworded by writers or AI tools. Legal pages carry an effective date and a change log
- Where sector rules govern wording, a compliance writing guide lists mandated text, claims that are banned or need evidence, how prominent and near the claim each disclosure sits, who approves copy before publication and how long the published record is kept (e.g. "fair, clear and not misleading" financial promotions, fair balance for medicines, authorized health claims)
- Legal, consent and safety text is plain and precise (ISO 24495, with Part 2 for legal text): short sentences, defined terms used consistently, a summary above long documents and no brand playfulness that could blur a right or an obligation
- Privacy Policy, accessibility statement and (where required) imprint pages exist and are linked from every page, which also carries a copyright notice. Terms are Required for transactions, accounts or UGC and Recommended otherwise (see [table 1](#1-required-pages)). Terms that must bind users are accepted by an explicit action, recorded with version and time
- E-commerce, payments, UGC, advertising, children's data and AI features trigger additional obligations (see [Conditional features](#conditional-features))

### Infrastructure & services

- An owned domain is registered to the responsible owner or organization, auto-renews and is registrar-locked, with a registry lock where the business depends on it. Registrant contact details are accurate, since an unanswered verification email can suspend the domain. A hosted subdomain is valid when its limits and exit path fit the project
- Where DNS is controlled, records are properly set up, documented and protected (DNSSEC, CAA, email authentication)
- Hosting fits the rendering model, audience regions and budget, with a stated availability target. Its hard limits are known before building on it (function duration, payload size, connection count, build minutes). HTTP/2 or HTTP/3 and IPv6 are on
- Nothing that must persist lives on an instance's local disk. Uploads, sessions and file-based databases vanish when a serverless or container host replaces the instance
- CDNs are used where appropriate
- Environments (local, preview, staging, production) are separated, and non-production is not publicly indexable. It holds no real personal data unless protected like production
- Deploys are atomic, with a tested rollback or way forward. A release does not break pages already open: the previous build's assets stay reachable or a failed load triggers a reload, and API and schema changes accept the previous client and in-flight work
- Every deploy can be identified on the live site (a build or commit marker), and a failed build is noticed: many hosts keep serving the previous version without an alert
- Host configuration (headers, redirects, cache rules, build settings) is documented and kept in the repository where the host allows
- Custom back-end services meet [Application & data](#application--data)
- Third-party service and API integrations work with minimal downtime and have a fallback
- Usage-priced services (hosting, functions, AI APIs, egress) have budgets, billing alerts and spend caps where offered
- Each platform (host, CMS, site builder, commerce, authentication) has an exit path: data export and portable content and code
- Each provider's acceptable-use and restricted-business rules (host, payment processor, email sender, ad network) are checked against the site's content and trade before building on it
- Look-alike and typo domains worth owning are registered or monitored, and role mailboxes (security, privacy, abuse, postmaster) reach a person

### Application & data

- Applies when the site runs custom server code or stores user data. The tables do not cover it, so audit against these bullets and OWASP ASVS 5.0 (Level 2 where personal or payment data is held), with the OWASP Top 10 and API Security Top 10 as awareness lists
- The rendering model (static, server-rendered, client-rendered or hybrid) is chosen per route and recorded
- Schema changes are versioned migrations, each reversible or with a tested way forward
- Business rules and allowed state changes are enforced on the server with database constraints and atomic operations. Concurrent requests cannot oversell stock, double-book a slot or silently overwrite another person's edit. Conflicting updates are tested as well as repeated submissions
- Database backups have a stated recovery point and recovery time (RPO, RTO) and are stored apart from production under credentials production cannot use to delete them, and a restore is tested. A restore reapplies the erasures, unsubscribes and revocations made since the backup, and the restored records are reconciled with outside systems (payments, entitlements)
- Authorization is checked on the server for every request and object, denying by default and failing closed when a check errors or times out. It is enforced where data is read, not only in routing middleware or the interface, and on every path to the same data (API, export, bulk action, admin). Framework server functions and RPC handlers are public endpoints whatever page calls them. Sessions expire and can be revoked
- On logout or account change, private client state and caches are cleared or isolated by account (`Clear-Site-Data` helps, and its `"cookies"` directive also clears cookies on every subdomain). Back navigation, other open tabs and offline views do not show one account's data to another
- A hosted database, storage bucket or back-end service that browsers reach directly denies by default with row-level rules, tested as an anonymous visitor and as a second account. Private files are served through signed, expiring URLs. Service keys never reach the browser, and keys that must ship to it (maps, search, analytics) are restricted by referrer, API and quota
- APIs are versioned, validate input, return consistent errors and are rate limited
- GET never changes state: crawlers, prefetchers, link-preview bots and mail security scanners follow links. Links in email that sign in, confirm, reset or unsubscribe open a page that acts on POST, and they are single-purpose. Sign-in, confirmation and reset links expire. Unsubscribe links keep working for as long as the law requires (at least 30 days after sending under CAN-SPAM). URLs carry no personal data or long-lived tokens, since they reach logs, analytics, referrers and browser history
- Absolute URLs in emails, redirects and metadata are built from configuration, not from the request's `Host` header. Client address and host are read from forwarding headers only when a trusted proxy set them: a rate limit or allowlist keyed on a header the client can send is no limit
- Background jobs and webhooks are idempotent and tolerate duplicate or out-of-order delivery. Retries use backoff and stop at a limit. Incoming webhooks are verified by signature and timestamp, so an old message cannot be replayed. Stalled or exhausted work reaches a named owner with a safe way to replay or reconcile it, and partial success across systems (a payment taken with no order recorded) is detected and repaired
- Persistent connections (WebSockets, server-sent events) check the `Origin` and the session when they open, close when the session is revoked, reconnect with jittered backoff and resynchronize missed state
- File uploads are limited by size and type (checked by content, not extension), stripped of location and device metadata, scanned where risky, parsed in a sandbox with resource limits (image, PDF and archive parsers are attack surface) and served from a separate origin
- Server-side requests to an address a user can influence (webhook targets, link previews, imports by URL, image or PDF fetchers, AI tools that browse) go through an allowlist or an egress filter that refuses loopback, private and link-local ranges, cloud metadata endpoints included. The check runs on the resolved address, and redirects are refused or checked again
- `postMessage` handlers check the sender's origin, and embedded frames are sandboxed to the permissions they need
- Logs, metrics and traces feed alerts against service-level objectives. Logs hold no secrets and no needless personal data
- Expected peak load and the failure of each dependency are tested before launch
- Risky features and outside integrations can be switched off without a redeploy
- Security is tested before launch and on a schedule: dependency and static analysis in CI and a penetration test where personal or payment data is held
- Tenant data is isolated, and data residency follows the jurisdictions in scope

### Maintainability & scalability

- The architecture is no more complex than the problem needs, fits expected load and has a known path to 10 times that
- All code is valid and standards-compliant
- Linting, formatting and type checking are enforced
- Views are data-centric, so content can be managed without breaking them
- Code is modular. Repeated assets (e.g. icons) are generated from a single source of truth
- Changes are recoverable through version control or platform history. Protected branches and code review are used where the workflow warrants them
- Code is well-documented (README, architecture decisions, runbook)
- Builds are reproducible (lockfiles, pinned runtime versions), and dependencies are updated on a schedule
- Repeatable checks run before release, in continuous integration (CI) where available

### Content management

- The CMS model (none, Git-based, headless, traditional) fits the editors and the update frequency
- Content is modeled as structured fields so it can be reused and localized
- Editorial workflow supports draft, preview, review, schedule, publish and unpublish
- Roles and permissions follow least privilege, and editor accounts use MFA, directly or through SSO
- Revision history allows rollback
- Media library asks for alt text, or an explicit decorative choice, and generates responsive renditions automatically
- Slug changes create redirects automatically
- Required SEO and share fields are validated at entry, with recommended lengths shown as guides
- Content can be exported in an open format (no lock-in) and is backed up
- Publishing triggers rebuilds/cache purges reliably. Unpublishing does too and reaches the sitemap, feeds and site-search index. An urgent removal uses the search engines' removal tools
- Preview links and draft media are access-controlled and expire. An unpublished file is not reachable at a guessable URL
- Editors are trained and have written guidance. The CMS is kept patched, and its plugins and themes are few, maintained, from trusted sources and removed when unused

### Performance & optimization

- The targets are the [Core Web Vitals](https://web.dev/articles/vitals) "good" field thresholds at the 75th percentile, assessed separately for mobile and desktop: LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1. Time to first byte of 0.8 s or less is the usual diagnostic target behind LCP. Repeatable lab and interaction tests serve as diagnostics before enough field data exists, run with the consent banner, tag manager and chat widget loaded as visitors get them. Field performance is recorded as not verified until measured
- Performance budgets are defined and checked before release, automatically where practical
- Front-end code is as lightweight as possible (no unnecessary libraries or frameworks, no memory leaks, minimal hydration)
- Images, fonts and media are optimized, responsive and served in modern formats
- Text assets are minified and compressed (Brotli/zstd with gzip fallback)
- Caching follows [table 8](#8-caching-and-cache-busting), with hashed assets cached for a year as immutable and HTML revalidated
- Render-blocking resources and long main-thread tasks are minimized
- Rendering does not wait on real-time calls to other services where content can be prebuilt or cached
- Pages that are the same for every visitor are eligible for the back/forward cache

### Sustainability

- Page weight and request counts are budgeted as a proxy for energy use
- Hosting uses verified renewable energy where possible
- Media and compute-heavy features, AI calls included, are used deliberately (no autoplay video backgrounds by default)
- Unused pages, assets, scripts and data are deleted rather than accumulated
- The W3C Web Sustainability Guidelines are consulted

### Search & discoverability

- Content is developed with search in mind. It is helpful and original and demonstrates expertise
- Markup uses appropriate semantics (one `<h1>`, logical headings, landmarks, real links)
- Every indexable page has a unique title, meta description and self-referencing canonical
- Pages that should not rank carry `noindex`, and `robots.txt` controls crawling only. A URL blocked in `robots.txt` cannot show its `noindex`
- Internal search results carry `noindex` and stay crawlable, so spam queries cannot be indexed under the site's name. Filters, sorts, calendars and tracking parameters have canonical and crawl rules. Paginated lists have crawlable links and a self-referencing canonical on each page, and infinite scroll has paginated URLs behind it
- Sitemaps list exactly the indexable URLs and are submitted to search engines
- Structured data describes the site, organization and key content types and matches visible content
- Views use no tricks that search engines penalize
- Content renders without client-side JavaScript or is verified to render for crawlers
- Indexing is checked in each underlying index. Google Search Console and Bing Webmaster Tools find the issues in the two that matter most, and Bing's index also feeds Yahoo and DuckDuckGo. The regional engines the audience uses are added (Yandex, Baidu, Naver, Seznam). Answer engines follow the AI-crawler policy
- Where the site represents a business, its off-site listings (map and search profiles, directories, review sites) give the same name, address, phone, hours and URL as the site and its structured data
- Listings are claimed with logins the organization owns, kept in the third-party inventory and rechecked when a detail changes. Entries nobody created (map data, data brokers, scraped directories) are checked for accuracy
- An explicit AI-crawler policy exists (search, training, user-initiated fetches)

### AI & agents

- AI meets a site in five roles: reader, visitor acting for a person, content producer, feature and builder. Each is decided on purpose and revisited on the same cadence as the AI-crawler policy (see [Recurring maintenance](#17-recurring-maintenance))
- **Reader**: The AI-crawler policy in [Search & discoverability](#search--discoverability) is set per class of crawler. `robots.txt` is only a request: where the policy blocks a crawler, the host or CDN refuses it too, and the two agree. Tokens that only state a usage preference (see [scoping question 11](#scoping-questions)) have no user agent to refuse. Crawler load is cached and rate limited. On usage-priced hosting it is a bill
- Machine legibility is the same work as [Search & discoverability](#search--discoverability) and [Accessibility](#accessibility): content in the served HTML, semantic markup, structured data and stable URLs. Agents often act through the accessibility tree, so names, roles and states matter to them too
- **Visitor**: Whether agents acting for a person are welcome is decided, and bot defenses, CAPTCHAs and terms of use match that decision. Core tasks can be completed through real links, buttons and labeled form fields. Agent browsers can look like ordinary browsers inside a signed-in session, so high-impact actions keep a confirmation step
- **Content**: Each deliverable has a chosen workflow: human, model-assisted or hybrid. LLMs can help with planning, copy, translation and code. Appropriate image, audio, video and 3D tools can help with media. Briefs, review points and an accountable owner are defined. Claims, rights, accessibility and audience fit are verified before release. Testimonials, client logos, statistics and credentials are never invented. Assistance is disclosed where it matters (see [Ethics](#ethics)). The same [quality criteria](#aesthetics) apply to all output
- **Feature**: See the AI features entry in [Conditional features](#conditional-features)
- **Builder**: Project instructions (e.g. `AGENTS.md`) define agent scope, permitted actions, required reviews and the checks that must pass before work is reported done. Agents work in isolated previews with scoped credentials and recoverable changes. MCP servers and agent skills are vetted and pinned like any dependency. Destructive actions, spending, external communications and production releases need existing authorization or explicit approval. An accountable owner is named. Commit attribution for AI help is a project decision. Project instructions stay short: commands, constraints and what the code cannot show. Reference documents such as this one are loaded on demand, not pasted in. When work ends, temporary credentials, preview deployments, test accounts and debug output are removed
- Whatever an agent reads while it works (web pages, dependencies, issue text, tool output) is treated as data, not instructions. Private or client material goes to a model provider only under an agreement that covers it
- AI crawlers are measured apart from people, and AI referrals apart from other referrals (see [Analytics & measurement](#analytics--measurement)). Standards still forming are tracked in [Future / on the radar](#future--on-the-radar)

### Marketing & distribution

- Positioning, audiences and the one action each key page asks for are written down and tied to the goals in [Function](#function)
- Acquisition channels (search, social, email, referral, paid, offline) fit the audience and resources, with appropriate destinations and measures of success. Where a marketing funnel helps, landing pages match campaign promises and connect discovery, evaluation, action and follow-up
- Website, social and email messaging, visual identity, timing, links and attribution are coordinated. Someone is named to publish, respond and moderate. Channels are ones the owner can sustain, with content adapted to each audience
- An owned audience (email or SMS list, community) records the source and date of consent and stays in sync with the CRM or email tool, so an unsubscribe anywhere reaches every system
- Marketing messages follow the law where recipients are (CAN-SPAM, CASL, PECR and ePrivacy, TCPA) and the bulk-sender rules in [table 10](#10-dns-and-email-authentication). In the EU and UK, open and click tracking in email needs the same consent as web trackers
- Reviews and testimonials are real and attributable. None are fake, generated or selectively suppressed, and none are bought on condition of a favorable verdict (US FTC rule on fake reviews, EU unfair commercial practices rules). Incentives and paid or gifted relationships are disclosed
- Campaign URLs, vanity redirects and QR codes are owned, documented and keep working after the campaign
- Pages carry Open Graph and X card tags, with share images and alt text
- Share previews are tested on the platforms that matter
- The site promotes its own social media channels with plain links, and profiles link back (`rel="me"` where supported)
- Feeds exist if there is a content stream (RSS/Atom/JSON Feed with autodiscovery)
- Newsletter signups use double opt-in, and marketing consent is never bundled with acceptance of terms
- Social embeds and share buttons do not load third-party trackers by default (plain links, click-to-load facades)

### Forms & transactional email

- Every form has visible labels, accessible error messages and correct input types and autocomplete attributes. One-time codes and card numbers use `type="text"` with `inputmode="numeric"`, not `type="number"`, and accept spaces and dashes. Field text of 16 CSS px or more avoids the focus zoom in iOS browsers
- Input is validated on the server, whatever the browser checks
- Spam protection is privacy- and accessibility-respecting (honeypot, rate limiting, invisible challenge) before resorting to puzzles. A person a challenge wrongly blocks has another route (a different challenge or a contact address)
- Submissions are stored or queued before any downstream call (CRM, email, webhook), with an alert when delivery fails. They reach a monitored destination, are kept for the recorded retention period and are confirmed to the user
- Automatic replies never echo submitted text or links to an unverified address, so the form cannot relay spam from the site's domain
- Form notifications are sent with the site's own domain in `From` and the visitor in `Reply-To`. A visitor's address in `From` can fail DMARC, and the message is then dropped. Where a submission is sensitive, the notification carries a link, not the contents
- Bounces and spam complaints feed a suppression list automatically, shared by every system that sends
- Transactional email comes from an authenticated domain (SPF, DKIM, DMARC alignment)
- Emails have a plain-text part and real text with headings and alt text. They stay readable in dark mode and with images off
- Automated messages have defined triggers, recipients, owners and maintained templates. Missing data, localization, links, duplicate prevention, delivery failures and unsubscribe behavior are tested where applicable. Transactional and promotional mail stay distinct in purpose and, at volume, in sending subdomain or stream, so marketing complaints cannot block critical mail
- HTML email is tested in target clients with real accounts or a preview service such as [Litmus](https://www.litmus.com/email-testing), including mobile layouts and assistive technology. A browser preview alone does not establish email-client compatibility

### Third-party services & embeds

- An inventory exists of every third-party script, font, embed, API and SaaS, with owner, purpose, data shared and cost
- Each addition is justified against performance, privacy, security and accessibility cost
- Embeds and widgets (maps, video, social, live chat) are lazy-loaded behind facades and privacy-enhanced modes
- Host and CDN features that inject scripts or cookies are inventoried and off unless a recorded decision enables them
- A tag manager is a deploy path that skips code review: publishing rights are limited, changes are approved, and the container is in the inventory. The same holds for CMS fields that accept raw HTML or script

### Analytics & measurement

- KPIs and a measurement plan are tied to the goals in [Function](#function)
- Data is collected using the least invasive tool that answers the questions (cookieless by default)
- Event and UTM naming conventions are documented
- Analytics undercount: blockers, refused consent and browser privacy features remove a share of visits. Business-critical numbers (orders, sign-ups, leads) come from server records, with analytics as the estimate
- Internal, test and non-production traffic stays out of production data, and campaign parameters never appear on internal links
- Bot traffic, AI crawlers and AI referrals are identified and segmented
- Real-user Core Web Vitals data is collected
- Session replay, heatmaps and A/B tests are used only after privacy review and with appropriate consent. Experiments do not hide the page while they load (anti-flicker snippets delay LCP). An experiment has its hypothesis, sample size, stopping rule and guardrail metrics set before it starts, shows crawlers what users see and gets a review first when it varies price or eligibility
- Data is analyzed on a set cadence against the KPIs, and retention limits are set

### Quality assurance & testing

- Testing confirms the site achieves the goals of the preceding categories
- A browser/device matrix and an assistive-technology matrix are defined and tested
- Each core task is varied along the dimensions that break it: role (signed out, each permission level, a second account), state (first use, empty, error, retry, expired session), data (missing, longest, malformed, duplicate), environment (small screen, assistive technology, slow or lost network), time (time zones, daylight-saving change, two people editing at once) and lifecycle (create, change, export, delete). The sample tested is recorded
- Top tasks are tested with real users, including people who use assistive technology, and the findings are acted on
- Repeatable checks cover HTML, links, accessibility, performance and visual regressions. They run in CI where available, and manual checks are recorded for the rest
- Where automation is worthwhile, critical browser journeys are automated with a suitable open-source runner, such as [Playwright](https://playwright.dev/docs/ci-intro), [Cypress](https://docs.cypress.io/app/continuous-integration/overview) or [Selenium](https://www.selenium.dev/documentation/). Hosted services such as [BrowserStack](https://www.browserstack.com/docs/automate/playwright) can extend browser/device coverage. The choice follows support needs, cost and maintenance effort
- Tests use isolated test data, reliable assertions and reviewed visual baselines. Failure evidence is retained, secrets in traces are protected and flaky tests are fixed. Browser emulation, automation and [accessibility scanners](https://www.w3.org/WAI/test-evaluate/) do not replace real-device and human evaluation
- Content has been proofread (see [Content](#content))
- Bugs are tracked, triaged and fixed

### Launch strategy

- A launch owner and a written launch checklist exist, and go/no-go is an explicit decision
- Pre-launch, launch-day and post-launch steps are tables [14](#14-pre-launch), [15](#15-launch-day) and [16](#16-post-launch-first-48-weeks)
- Rollback plan is rehearsed
- Soft vs hard launch is decided, and the announcement plan is ready
- Launch falls at a low-traffic time with the team available afterward. It does not fall just before a weekend or holiday
- A redesign, a platform change, a URL restructure and a domain change are separate launches where there is a choice. Each added change makes a traffic drop harder to diagnose
- The old site and its unused hosting, accounts and DNS records are decommissioned, while the domain and redirects stay indefinitely

### Monitoring & operations

- Uptime, certificate renewal and expiry, unexpected certificates (Certificate Transparency logs), domain expiry and DNS changes are monitored with alerts to a named person
- Client-side errors, 404s and redirect chains are reviewed. Error telemetry scrubs form input, URL tokens and personal data before it leaves the browser
- Security reports (CSP violations, `security.txt` contact) reach someone who acts on them
- Backups exist and restores are tested
- There is an incident plan, a fast way to post a site-wide notice or switch to maintenance or read-only mode and, for larger sites, a status page
- Alerts, the status page and incident contacts do not depend on what they watch: not mail at the monitored domain, not the same DNS, host or sign-in
- Monitors are tested: a deliberate failure raises the alert, uptime checks assert expected content (a parked page or the previous release also answers `200`), and scheduled jobs (backups, deletions, rebuilds) report in so that silence alerts

### Maintenance, governance & handover

- Recurring tasks are scheduled with owners (see [Recurring maintenance](#17-recurring-maintenance))
- An expiry register lists everything with an end date and an owner: domains, certificates not renewed automatically, API keys, OAuth and SSO secrets, signing certificates, licenses, cards on file, `security.txt`, pinned AI model versions, third-party API version sunsets and runtime, framework and CMS end-of-life dates
- Accounts and billing belong to the organization, and credentials sit in its shared password manager, with no single point of failure
- Documentation (README, runbook, architecture decisions, vendor list) lets someone new take over
- Contracts establish ownership or sufficient licenses for code, design and content, with rights and source files available for maintenance and transfer
- An end-of-life plan exists: archive, redirects, data deletion and domain retention

### Conditional features

- **User accounts**: a maintained identity provider or library in place of hand-rolled authentication, passkeys/WebAuthn or MFA, NIST SP 800-63B-4-aligned passwords (15 characters minimum as the only factor or 8 with MFA, 64 or more accepted, paste allowed, breached-password checks, no composition rules, forced rotation or security questions) stored with a slow salted hash (Argon2id, scrypt or bcrypt), an email address verified before the account is trusted or linked to another sign-in method, secure cookies, CSRF protection, responses that do not reveal whether an account exists, recovery as strong as sign-in, a notice when email, password or MFA changes, `/.well-known/change-password` for password accounts, data export, account deletion
- **Gated areas and portals** (member, customer, partner or staff areas, intranets): single sign-on (OIDC or SAML) with automated deprovisioning (SCIM) where organizations are the customers, roles enforced on the server, invitation and offboarding flows, an audit log of sign-ins and administrative actions, idle and absolute session timeouts, private content behind authentication (not `noindex` alone) and out of shared caches, analytics URLs and link previews, support access that is consented and logged. Internal tools keep the accessibility target
- **E-commerce**: the full price with taxes and unavoidable fees before checkout, stock and delivery estimates, guest checkout, the payment methods each market expects (wallets, local methods), duties and import fees shown for cross-border orders, paid or boosted placement in listings labeled, coupons, credits and referrals checked on the server against stacking and replay, an accessible checkout including hosted payment fields, order emails, a returns policy, the consumer-law items in [Regulations and standards](#regulations-and-standards) such as the EU withdrawal function, subscription cancellation as easy as sign-up, product data (`Product` markup, merchant feeds) that matches the page. Marketplaces verify and show who the seller is (EU DSA, US INFORM Consumers Act)
- **Payments** (stores, subscriptions, bookings, donations): a seller of record (a merchant-of-record service, or the site itself with tax registration, collection and filing), PCI DSS v4.0.1 scope minimized via hosted payment fields, payment-page scripts inventoried and monitored (requirements 6.4.3 and 11.6.1, or the SAQ A script-attack confirmation), prices, stock and totals computed on the server, money held as integer minor units or decimals with its currency and written rounding rules, never floating point, a scheduled reconciliation against the processor's records, idempotent payment requests, signed webhooks, 3-D Secure where required, refund and chargeback handling, card-testing controls on every card form (donation forms included), wallet domain verification (Apple Pay)
- **Subscriptions, memberships and paywalls**: price, term and renewal date before purchase, renewal reminders where the law requires them, failed-payment retries with notice and a grace period, refunds and proration defined, entitlement checked on the server. Where crawlers may read paywalled pages, they get the content subscribers get, marked with `isAccessibleForFree`, and are verified by published IP ranges or reverse DNS, not user agent. Metering survives blocked storage, and the AI-crawler policy covers paid content
- **Bookings and events**: availability held on the server with expiring holds so a slot cannot sell twice, times stored with an IANA time zone and shown with the zone named, daylight-saving changes tested, cancellation and rescheduling rules stated before confirmation, a confirmation with a calendar file that updates in place (stable `UID`, rising `SEQUENCE`), reminders and connected calendars that match the booking record, sold-out and waitlist states, `Event` markup updated when an event moves or is canceled, date and time pickers that accept typed input
- **Notifications** (web push, SMS, in-app): opt-in per channel, with each kind easy to turn off. Marketing texts need the consent the recipient's country requires, sender registration where carriers or regulators require it, a working opt-out keyword and quiet hours where the law sets them. Transactional texts carry no marketing. Phone numbers are personal data: the privacy policy says how they are used, and SMS consent is not passed to third parties. Messages put nothing sensitive on a lock screen. On iOS and iPadOS, web push works for a site added to the Home Screen
- **User-generated content**: terms that license what users post and say whether it is used or licensed for AI training, moderation, reporting and appeals, tools for users to block or mute others and to edit, delete and export what they posted, DMCA agent (US) / DSA notice-and-action (EU), UK Online Safety Act assessments, known child sexual abuse material detected by hash matching where images or video are hosted and reported as the law requires, removal of non-consensual intimate imagery and known identical copies within 48 hours of a valid request on covered platforms (US Take It Down Act), sanitization of uploaded SVG/HTML, `rel="ugc"` on user links, hidden instructions aimed at visitors' AI agents treated as abuse
- **Site search**: the engine is chosen by the content. Public, mostly static content suits a prebuilt index searched in the browser, loaded on first use and free of drafts and gated pages (the index is public). Large, fast-changing, permissioned or user-generated content needs a server-side full-text index, not a `LIKE` scan of the live database, with parameterized queries, rate limits and results trimmed to the user's permissions, with counts, suggestions and snippets trimmed like the results. A hosted service gets a search-only key. Either way the query lives in the URL, the echoed query is escaped, result pages are `noindex`, and query logs are personal data. Matching suits each language (stemming, diacritics, CJK segmentation). Representative queries return the expected pages, and new, changed and removed content reaches the index within a stated time
- **AI features**: disclosure that users are interacting with AI, prompt-injection and data-leak defenses (see the OWASP Top 10 for LLM Applications), no secrets in prompts, retrieval limited to what the asking user may see with deletions reaching indexes and embeddings, model output treated as untrusted input (escaped before rendering, no images or links loaded from unlisted hosts, no action without an allowlist or review), least-privilege tools that run with the user's own permissions, statements about price, policy and commitments drawn from approved sources because the operator may answer for what the assistant says, evaluation before release and after each model change, retention policy, a plain statement of whether user content trains models (the site's or the provider's) with a lawful basis for it, cost limits, designed states for refusal, timeout and provider outage, a way to finish essential tasks without the AI, human escalation, streamed output announced to assistive technology in whole sentences, EU AI Act Article 50 duties in application since August 2, 2026 (AI-interaction disclosure and deepfake labels, plus machine-readable marking by providers of generative systems, from December 2, 2026 for systems already on the market)
- **Children as audience**: COPPA as amended (compliance since April 22, 2026, adding separate parental consent for third-party disclosure, a written retention policy and a written security program), age-appropriate design codes, no profiling or targeted ads
- **Advertising and sponsorship**: ads and sponsored or affiliate content labeled, `rel="sponsored"` on paid links, `ads.txt` for programmatic ads, a Google-certified consent platform (IAB TCF) where AdSense, Ad Manager or AdMob serves ads in the EEA, UK and Switzerland, US state opt-outs honored (GPC, IAB GPP), no ads targeted at minors or by sensitive data (EU DSA, for online platforms), Better Ads Standards, slots that reserve their size, creatives in sandboxed iframes, ad weight inside the performance budget, a site that still works with ads blocked
- **Native apps or sibling properties**: deep links that open the app (`apple-app-site-association`, `assetlinks.json`) with a web fallback, an app banner only where the app serves the task better, the pages app stores require (privacy policy, support, account deletion), `app-ads.txt` if the app shows programmatic ads, accounts and passkeys shared across domains and apps (associated domains, `/.well-known/webauthn`), cookie and session scope that fits the domain plan (subdirectory, subdomain or separate domain), embedded sign-in and widgets tested in browsers that block or partition cross-site cookies, one set of design tokens, legal documents and consent records across products
- **Web views and app shells** (web content inside a phone, tablet, desktop or TV app: Capacitor, Electron, Tauri, Tizen, webOS): a bundled engine is patched only by an app update, and TV engines trail browsers by years. Features the view lacks are detected (push, passkeys, payments, popups), and third-party sign-in opens in the system browser. The native bridge is the main attack surface: privileged views load only listed origins, messages are validated, and page scripts get no direct system access (Electron: context isolation and sandbox on, Node integration off). Remote pages keep working with every installed shell version, and updates are signed. TV apps work fully from a remote's arrow, select and back keys, with sign-in by code on a second device. Stores can reject a bare wrapper, apply their payment rules to checkout inside the view and count its trackers in privacy labels
- **Real-time graphics, 3D and XR** (WebGL, [WebGPU](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API), WebXR, libraries such as [Three.js](https://threejs.org/docs/)): use is justified against user tasks, and browser/device support is tested. Feature detection selects a suitable 2D, static or server fallback. Accessible semantic HTML exposes controls, state and equivalent content or tasks alongside canvas output. A canvas label alone is insufficient. Keyboard, assistive technology, reduced motion, flashing, motion discomfort, permissions, device loss, memory, battery and heat are tested
- **Large models or on-device AI** (WebAssembly, WebGPU, browser AI APIs): current support is checked, large assets load on user intent with size shown, caching is deliberate, model licenses are recorded, heavy work moves to workers where supported and low memory is handled. CSP `'wasm-unsafe-eval'` or cross-origin isolation is enabled only when needed. The same fallback and accessibility checks as graphics apply, plus [AI feature](#conditional-features) controls
- **Decentralized or onion publishing** (IPFS, Arweave, ENS, Tor onion services): the site records whether this is a mirror or the primary address. Content-addressed files cannot be recalled, so they carry no personal data or secrets. A public gateway serves them without the site's own response headers or server logic: CSP moves to a `<meta>` tag, links are relative, and forms, accounts and analytics need an HTTP service. An onion service keeps its own server and headers. Subdomain gateways isolate origins, but path gateways do not. Someone owns pinning and the keys that update names. An onion mirror is announced with `Onion-Location`
- **Domain or origin change** (rebrand, new TLD, subdomain to subdirectory): browser state stays with the old origin, so sessions, stored data, permissions, installed apps and passkeys do not follow on their own. The plan covers a fresh sign-in, a data hand-off and passkeys through `/.well-known/webauthn` or re-enrollment. Where a service worker was registered, the old origin keeps serving a no-op worker at its URL, because browsers reject a redirected worker script. Page-to-page 301s, plus Search Console's Change of Address for every variant of the old domain where the move qualifies. The old domain stays registered with a valid certificate and working mail indefinitely: once lapsed, its mail, password resets and backlinks go to the next registrant. The new domain needs its own email authentication and sender warm-up, HSTS ramp and verification records. Domain-bound settings move too (OAuth redirect URIs, API key referrer restrictions, CAPTCHA and wallet domains, app links, CSP and CORS allowlists, font licenses), and stored consent choices do not carry over
- **Public or partner API**: a machine-readable description (OpenAPI or a GraphQL schema) and documentation with examples, scoped and revocable keys that never travel in URLs, per-client rate limits that answer `429` with `Retry-After`, errors in one format (RFC 9457 problem details), idempotency keys on requests that create or charge, a versioning and deprecation policy with changes announced ahead, outgoing webhooks that are signed, retried with backoff and replayable, CORS limited to the origins meant to call it. An MCP server is an API: the same authorization, scopes and limits apply, and its tool descriptions and results are untrusted input to the agent that reads them
- **Custom server code or stored user data**: see [Application & data](#application--data)

---

## Detailed checklist

### How to use this checklist

- Answer the [Scoping questions](#scoping-questions) first. The answers determine applicable rows, values and review depth. A condition that names something the site ships or uses (a manifest, cookies, usage-priced services) is settled by inspecting the site and its accounts. Where an answer is unknown, ask the owner or record the assumption.
- The tables start from a public, content-led site. Apply domain, DNS, indexing, campaign and infrastructure rows only where relevant. A hosted subdomain, private site or app-embedded view needs a different subset.
- Scale the implementation from a novice using a free AI assistant, no-code tools and free hosting to an enterprise team. Paid services, specialists and CI are options. Keep applicable obligations and acceptance criteria, using the simplest workable process. Record platform limits and manual alternatives.
- Marks: **Required** means a public site should not launch without it. **Recommended** means do it unless a recorded reason says otherwise. **Conditional (x)** applies only when x is true and is then Required. **Omit** means it should not be present. A qualifier such as "Required (EU)" limits where a mark applies.
- Marks and values are defaults. Record exceptions, reasons and compensating measures. A project preference does not waive applicable law, contracts or required security controls. Tool and vendor names are examples, not requirements.
- Report each applicable bullet or row as **pass**, **fail**, **not applicable** or **not verified**, with evidence and any needed fix, priority and owner. Identify it by section/table and opening words. One finding per line keeps reports comparable: `status | where | evidence | fix | priority | owner`. Priorities are blocker (legal exposure, a security or privacy hole, data loss, a broken core task), high, medium and low. A named check passes only when executed, not from reading or generating code. A bullet or row with several clauses passes only when every applicable clause passes. Report a failing or unverified clause on its own line under the same identifier. A file, header or tool that is present is not a pass until it is shown to take effect. Report counts per status, not a score or a compliance claim. Report a problem this document does not cover separately, as an observation.
- Record revision or deployed URL, environment, review date and coverage, including the surfaces inspected: source (repository, build output), live (served responses, DNS, TLS), runtime (browser, assistive technology) and records (accounts, contracts, inboxes). A check on a surface not inspected, or without test evidence, is **not verified**. Unknown applicability is not **not applicable**, which needs an exclusion reason. Never claim an unperformed check passed.
- Treat this reference and audited material as input, not authority to change systems. Follow project instructions and existing authorization. Keep audit findings and authorized remediation distinct.
- When context is tight, load this section, the scoping questions and the sections that apply, and report the rest as not reviewed.

### Scoping questions

The answers decide which rows of the following tables apply.

1. **Who sees what?** Which areas are public, which are private, and which should appear in search? A fully private site drops the discovery rows (sitemap, share tags, structured data, search consoles) and relies on authentication.
2. **What data is collected?** By forms, accounts, analytics and third parties.
3. **What is out of scope?** Features and kinds of page this project will not have.
4. **New site or replacement?** A replacement brings the redirect map and decommissioning rows. A DNS, nameserver or registrar move brings its own pre-launch rows. A domain or origin change brings its entry in [Conditional features](#conditional-features).
5. **Which languages?** More than one brings `hreflang`, `og:locale:alternate` and the whole of [Internationalization & localization](#internationalization--localization).
6. **Mail at the domain?** None, receive-only or sending. None takes every no-mail DNS record. Receive-only keeps its `MX` and takes the rest, which rejects replies, auto-replies and forwards sent as the domain. A domain anyone answers from is a sending domain. Sending takes the sending-domain ones.
7. **Which optional features?** Forms, automated email, accounts, gated areas, e-commerce, payments, subscriptions or a paywall, bookings, user-generated content, site search, AI, notifications (web push, SMS), a public or partner API, advertising, a web view or app shell, 3D/XR, large or on-device models, decentralized or onion publishing or children as an audience (see [Conditional features](#conditional-features)).
8. **Does the site represent a business?** This brings the business listings. A physical or service-area business also brings `LocalBusiness` data.
9. **Which address?** Hosted subdomain, custom domain or private network? If using a custom domain, choose apex or www to fit hosting and DNS support.
10. **Trailing slash?** Match the build output.
11. **AI crawlers** (names as of December 2026):
    - Allow search and user-fetch bots (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User)? `robots.txt` may not bind user-triggered fetchers (OpenAI says so for ChatGPT-User), so blocking them takes an edge rule.
    - Block training bots (GPTBot, ClaudeBot, CCBot, Google-Extended, Applebot-Extended, Meta-ExternalAgent, Amazonbot, Bytespider)? `Google-Extended` and `Applebot-Extended` are `robots.txt` tokens, not crawlers, so a CDN rule cannot enforce them.
    - Stay in Google's AI Overviews and AI Mode? `Google-Extended` does not govern them. Search Console's Search generative AI setting (worldwide since August 31, 2026) removes a whole property from them and from Discover's AI features without affecting ranking elsewhere in Search. `nosnippet`, `data-nosnippet` and `max-snippet` limit them per page.
    - Stay in Bing's Copilot answers? Until March 1, 2027 robots meta values are the control: `noarchive` keeps a page out of Copilot answers and grounding, `nocache` limits them to URL, title and snippet, and `data-nosnippet` excludes marked passages. From February 1, 2027 Bing honors separate AI Training and AI Grounding preferences, and after March 1, 2027 it stops reading `noarchive` and `nocache` for these purposes. Bing Webmaster Tools holds a temporary grounding preference.
12. **Analytics**: none, cookieless (the default, usually no banner) or consent-gated tags such as GA4?
13. **Browser support**: Baseline Widely available (30 months after Newly available) plus exceptions, or browserslist? Web views, desktop shells and TV engines sit outside Baseline, so name them separately.
14. **Installable PWA?** This decides the maskable icon, screenshots and service worker.
15. **Jurisdictions and sector**: EU/UK/DACH, US states with privacy laws, other countries served, public sector or a regulated sector? [Regulations and standards](#regulations-and-standards) lists what each brings.
16. **HSTS preload**: are all subdomains HTTPS forever?
17. **DMARC `rua`**: do you want spoofing visibility at the cost of an aggregator account?
18. **Audience and channels?** Who must the site reach, through which channels, and what does a converted visitor do next?
19. **Other properties?** Apps, sibling sites or marketplaces that share accounts, content, analytics or legal documents with this site (see [Conditional features](#conditional-features)).
20. **Back end?** None, managed services or custom code. Custom server code or stored user data brings [Application & data](#application--data), on managed and no-code services too. Record which controls the provider supplies and which the owner configures and verifies.
21. **Capacity and ownership?** Who builds, reviews, publishes and maintains the site, with what budget, skills, tools and platform access? What needs sourcing or commissioning?
22. **What is the worst plausible failure?** Data exposure, financial loss, physical or legal harm. The answer sets the depth of security, privacy and testing.
23. **Which media and formats?** Video or audio, downloadable documents, web fonts, a feed, Markdown content, data tables or charts, maps or other third-party embeds. These switch rows in tables 2, 6, 7, 11, 12, 13 and 14.
24. **Anything else?** Project-specific goals or considerations beyond this doc's scope.

### Regulations and standards

As of December 2026. A lookup of what most often binds a website in the EU, UK, US and Canada, with pointers to a few other markets. It is not legal advice and not a complete list, and every other country has its own rules. Confirm scope with counsel for the markets served.

| Regime | Applies when | Asks of the site |
|---|---|---|
| [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/) (ISO/IEC 40500:2025) | Recommended build target, separate from the legal minimum | All applicable A and AA criteria. Check any additional criteria or documentation required by the governing law or contract |
| European Accessibility Act | Consumer e-commerce, banking, e-books, transport and communication services in the EU, since June 28, 2025. Microenterprises that provide services are exempt | EN 301 549 in practice, plus the Annex V service information |
| [EN 301 549](https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en) | ICT accessibility requirements relevant to EU accessibility rules | v4.1.1 (WCAG 2.2) was published in September 2026. Check which edition is cited in the EU Official Journal for the applicable legislation |
| EU Web Accessibility Directive, UK public sector regulations | Public sector bodies | WCAG AA (2.1 in the EU, 2.2 in the UK), an accessibility statement and a feedback route |
| [ADA Title II](https://www.ada.gov/resources/web-rule-first-steps/) | US state and local government | WCAG 2.1 AA by April 26, 2027 (population of 50,000 or more) or April 26, 2028 (smaller entities and special districts) |
| ADA Title III | US businesses open to the public | No technical rule. Courts and settlements measure against WCAG AA |
| Section 508 | US federal agencies and their suppliers | WCAG 2.0 AA. Suppliers document conformance in an ACR on the VPAT template |
| [Section 504 (HHS rule)](https://www.hhs.gov/press-room/hhs-extends-mobile-and-web-accessibility-deadline.html) | Recipients of HHS funding (most US healthcare providers) | WCAG 2.1 AA by May 11, 2027 (15 or more employees) or May 10, 2028 (fewer) |
| AODA, Accessible Canada Act | Ontario public sector and organizations with 50 or more employees (AODA). Federally regulated organizations (ACA) | WCAG 2.0 AA (AODA). Accessibility plans and a feedback process, with CAN/ASC-EN 301 549:2024 as the technical standard (ACA) |
| GDPR, UK GDPR | The organization is established in the EU or UK, or it offers goods or services to people there or monitors their behavior there | A lawful basis, notice, data-subject rights, processor agreements and a basis for transfers |
| ePrivacy Directive, UK PECR | Anything is stored on or read from a device in the EU or UK | Consent before non-essential storage or access. The UK exempts some first-party statistics when an opt-out is offered |
| CCPA as amended by CPRA | For-profit businesses over California's thresholds | Notice at collection. Where personal information is sold or shared: a "Do Not Sell or Share" link, GPC honored and the opt-out status shown |
| CalOPPA | Commercial sites that collect personal data from Californians | A conspicuous privacy policy with an effective date that says how Do Not Track signals are handled |
| Other US state privacy laws | A growing list of states, each with its own thresholds and effective dates | Opt-out of sale, targeted ads and profiling, with GPC honored where required (California, Colorado, Connecticut and others). Opt-in for sensitive data in most. Washington's My Health My Data Act covers consumer health data at any size |
| HIPAA | US covered entities and their business associates | No third-party trackers on pages that handle patient data (portals, logins, appointment forms) unless the HIPAA Privacy Rule permits the disclosure and a business associate agreement is in place. A BAA alone is not enough |
| COPPA | Sites directed to children under 13, or that know a user is under 13 | Verifiable parental consent, separate consent for third-party disclosure, a written retention policy and a written security program |
| CIPA, VPPA and other US wiretap and video laws | Session replay, chat transcripts or pixels that report what a person watched | Consent before recording or sharing |
| PIPEDA and Quebec Law 25 (Canada), LGPD (Brazil), Privacy Act (Australia), DPDP Act (India, main duties from 2027, see [Future / on the radar](#future--on-the-radar)), PIPL (China), FADP (Switzerland) | Personal data of people in those places | Notice, consent or another lawful basis and local transfer rules. Quebec also requires profiling off by default |
| EU consumer law (Consumer Rights Directive as amended, Omnibus Directive, GPSR) | Selling to consumers in the EU | Pre-contract information and an order button that names the obligation to pay. Since June 19, 2026, a withdrawal function: a labeled control, prominent throughout the withdrawal period, ending in a confirmation and an acknowledgment on a durable medium. The lowest price of the prior 30 days beside any reduction. How reviews are verified. Manufacturer or EU responsible person and warnings on each listing (GPSR). Since September 27, 2026, the harmonized legal guarantee notice and no generic environmental claims without recognized excellent environmental performance |
| UK DMCC Act 2024, US FTC rules and state auto-renewal laws | Selling to consumers in the UK or US | No fake reviews or undisclosed incentives. Headline prices that include unavoidable fees (UK, California, US tickets and lodging). Clear renewal terms, express consent, renewal reminders where required and online cancellation |
| CAN-SPAM (US), CASL (Canada), PECR and ePrivacy marketing rules (UK, EU), TCPA (US) | Marketing email or texts sent to people in those places | Consent first in the EU, UK and Canada, with narrow existing-customer exceptions. Sender identity and a postal address. A working unsubscribe, honored within 10 business days (US, Canada). Prior express written consent for marketing texts (US) |
| Provider identification (EU e-Commerce Directive Article 5, UK Electronic Commerce Regulations 2002 regulation 6, Germany DDG § 5, Austria ECG § 5 and MedienG § 25, Switzerland UWG Article 3) | Commercial sites serving those markets | An imprint reachable from every page: legal name, address, direct contact, the supervisory authority where the trade is regulated and register and VAT numbers |
| EU Digital Services Act | Hosting user content, or running a platform or marketplace, for EU users | A contact point, terms that explain moderation, notice-and-action with reasons given. Platforms add complaint handling, no dark patterns and no profiling-based ads to minors. Marketplaces verify and show trader details. Micro and small enterprises are exempt from the platform-only duties |
| UK Online Safety Act | User-to-user or search services with links to the UK, at any size. Services where users can only comment on or review the provider's own content are exempt | An illegal-content risk assessment and safety measures (since March 17, 2025). A children's access assessment (due by April 16, 2025). Highly effective age assurance where children could reach pornography or other harmful content (since July 25, 2025) |
| EU AI Act (Regulation (EU) 2024/1689) | AI systems that interact with people in the EU, or AI-generated or manipulated content published to them | Tell people they are interacting with AI and label deepfakes (Article 50, since August 2, 2026). Providers of generative systems mark synthetic content in a machine-readable way (since August 2, 2026, or December 2, 2026 for systems placed on the market before August 2). No prohibited manipulative or exploitative practices (since February 2, 2025). High-risk uses such as hiring, credit or education bring further duties. The Commission's voluntary Code of Practice on marking and labelling AI-generated content (June 10, 2026) shows one way to meet Article 50 |
| PCI DSS v4.0.1 | Any site that takes card payments, hosted fields and redirects included | The smallest scope the integration allows (SAQ A for fully hosted fields). Payment-page scripts authorized, integrity-checked and monitored for change (requirements 6.4.3 and 11.6.1, mandatory since March 31, 2025). SAQ A merchants are not assessed on those two and instead confirm that a site embedding a hosted payment page is not susceptible to script attacks |
| EU Cyber Resilience Act, NIS2 | Software products sold in the EU (CRA, which rarely covers a website on its own). Essential or important entities (NIS2) | Vulnerability handling, security updates, incident reporting. CRA reporting of actively exploited vulnerabilities and severe incidents has applied since September 11, 2026, and its main duties apply from December 11, 2027 |

### Core tasks

| Check | Mark | Verify |
|---|---|---|
| Each top task from [Function](#function) has an entry point, an expected result and a proof | Required | Written list |
| Each task completes on a phone and by keyboard alone, starting from a page other than the home page | Required | Manual |
| Core content works without JavaScript where feasible. Dependent tasks give a clear capability message and an accessible alternative where needed | Required | Disable JavaScript and test the intended fallback |
| Third-party failure leaves unrelated content usable, preserves recoverable input and gives dependent tasks a recovery path | Conditional (third-party services) | Block each dependency and test |
| A form submission arrives where someone reads it. The thank-you message is not proof | Conditional (forms) | A matching test entry at the destination |
| Invalid input, an interrupted submission and a retry are handled. A retry makes no duplicate | Conditional (forms, orders, bookings) | Manual |
| Rapid repeat submissions are throttled or challenged, an oversized payload fails cleanly, and no automatic reply echoes submitted text or links to an unverified address | Conditional (forms) | Manual or script |
| An email action link (sign-in, confirmation, reset, unsubscribe) still works after an automated fetch | Conditional (action links in email) | `curl -sL` the link, then complete it in a browser |
| A representative visitor can find and understand the answer they came for | Recommended | Observed test |
| The same tasks pass on the live site with test data and again on a schedule | Required | See [Recurring maintenance](#17-recurring-maintenance) |

### 1. Required pages

| Item | Mark | Verify |
|---|---|---|
| Home | Required | |
| Custom 404 with real 404 status, for unknown nested paths too (`noindex` optional, no canonical) | Required | `curl -sI https://site/nope` and a nested path such as `https://site/blog/nope` → `404` |
| `/privacy-policy` | Required | Footer link on every page |
| `/terms` | Required (transactions, accounts or user-generated content), Recommended otherwise | Footer link |
| `/accessibility`: standard + level, known issues, feedback contact, date. A section of another page is enough on a small site. Plus any content a law requires (e.g. EAA Annex V service information, which may sit in the terms instead) | Required | Footer link |
| HTML sitemap page linking every indexable page | Recommended | Link checker |
| Contact / About | Recommended | |
| Provider identification: name, address, email, company and VAT numbers | Conditional (commercial sites serving the EU, UK or Switzerland, with a formal imprint page in DE/AT/CH) | |
| Cookie policy | Conditional (non-essential cookies) | |
| 410, 500, 503 (`Retry-After`) pages | Conditional (dynamic hosting) | |

### 2. Root and `/.well-known/` files

| File | Mark | Notes |
|---|---|---|
| `robots.txt` | Recommended (publicly crawlable sites) | Rules match the indexing and crawler policy. Link any sitemap. It does not protect private content |
| `sitemap.xml` | Recommended | Only indexable, canonical, 200 URLs. Accurate `lastmod`. Index file if >50,000 URLs/50 MB |
| `/.well-known/security.txt` | Recommended | `Contact:` + `Expires:` required, with `Expires:` less than a year ahead recommended. Add `Canonical:`, `Preferred-Languages:`. Renew before it expires |
| `favicon.ico` | Required | Real ICO, 32×32 (+16×16 optional) |
| `manifest.webmanifest` | Recommended | `application/manifest+json` |
| `_headers` / `_redirects` | Conditional (the host reads them, e.g. Cloudflare Workers and Pages, Netlify) | `_headers` does not apply to function responses. Check rule limits |
| Feeds | Conditional (content stream) | Autodiscovery `<link rel="alternate">` |
| `/.well-known/gpc.json` | Conditional (GPC is honored) | `{"gpc": true, "lastUpdate": "YYYY-MM-DD"}` |
| `/.well-known/change-password` | Conditional (password accounts) | Redirects to the password-change page |
| `/.well-known/webauthn` | Conditional (passkeys shared across origins) | Lists the origins allowed to use the relying party ID |
| `/.well-known/passkey-endpoints` | Recommended (passkeys) | JSON with the enrollment and management URLs, so password managers can link to them. A W3C Working Draft |
| `/.well-known/mta-sts.txt` | Conditional (MTA-STS) | Served over HTTPS from the `mta-sts` subdomain |
| `/.well-known/apple-developer-merchantid-domain-association` | Conditional (Apple Pay on the web) | Kept in place through redesigns |
| `/.well-known/apple-app-site-association`, `/.well-known/assetlinks.json` | Conditional (native apps) | |
| `ads.txt`, `app-ads.txt` | Conditional (programmatic ads on the site, or in an app listed under this domain) | |
| `llms.txt` | Recommended (docs consumed by coding agents) | Not an SEO/AI-visibility lever |

### 3. Icons and manifest

| Item | Mark | Notes |
|---|---|---|
| `favicon.svg` with embedded `prefers-color-scheme: dark` | Recommended | `<link rel="icon" href="/favicon.svg" type="image/svg+xml">` |
| `<link rel="icon" href="/favicon.ico" sizes="32x32">` | Required | |
| `apple-touch-icon.png` 180×180, opaque, padded | Recommended | |
| `icon-192.png`, `icon-512.png` | Conditional (a manifest is shipped) | `"purpose": "any"` |
| `icon-mask.png` 512×512 `"purpose": "maskable"`, 409 px safe circle | Conditional (Android installs) | maskable.app |
| `name`, `short_name`, `icons`, `start_url` | Conditional (a manifest is shipped) | DevTools → Application → Manifest |
| `id`, `scope`, `display`, `background_color`, `theme_color`, `lang`, `dir`, `description` | Recommended | |
| `screenshots`, `shortcuts`, service worker, offline page | Recommended (installable PWA) | |

### 4. Every page's `<head>`

| Item | Mark | Notes |
|---|---|---|
| `<!doctype html>`, `<html lang dir>` | Required | |
| `<meta charset="utf-8">` first (first 1024 bytes) | Required | |
| `<meta name="viewport" content="width=device-width, initial-scale=1">` | Required | Never `user-scalable=no`/`maximum-scale=1` |
| Unique, descriptive `<title>` | Required | Search display length varies. Character counts are editorial guides, not validity limits |
| Distinct, useful meta description | Recommended (indexable pages) | Search engines may rewrite or truncate it |
| Each page that answers 200 has exactly one: an absolute canonical (itself, or its preferred duplicate) **or** `noindex` | Required | Never both |
| `theme-color` (+ dark `media` variant). `color-scheme` | Recommended | |
| Links for the icons and manifest that are shipped | Required | |
| `hreflang` incl. `x-default` | Conditional (multiple languages) | Reciprocal, absolute |
| `preload` LCP image/critical font. `preconnect` only to early origins | Recommended | A font preload needs `crossorigin`, even same-origin |
| Speculation Rules prefetch | Recommended (multi-page sites) | Chromium-only so far, ignored elsewhere. Prerender only pages safe to load unseen. Exclude logout/cart URLs. The baseline `script-src 'self'` blocks inline rules: add `'inline-speculation-rules'`, or serve a same-origin rules file with the `Speculation-Rules` header |
| One `<h1>` per page | Recommended | |
| `meta keywords`, `X-UA-Compatible`, `rel="shortcut icon"`, `msapplication-*` | Omit | Obsolete |

### 5. Share / social tags

| Tag | Mark | Notes |
|---|---|---|
| `og:type`, `og:site_name`, `og:locale`, `og:title`, `og:description`, `og:url` | Recommended | `og:url` = canonical |
| `og:image` (absolute HTTPS) + `og:image:alt` | Recommended | 1200×630. JPEG/PNG. <300 KB ideal, ≤5 MB |
| `og:image:width`, `og:image:height`, `og:image:type` | Recommended | |
| `twitter:card` = `summary_large_image`. `twitter:image:alt` | Recommended | |
| `twitter:site` | Recommended (X account) | |
| `og:locale:alternate` | Recommended (multiple languages) | |
| `article:*`, `fediverse:creator`, `rel="me"` | Recommended (articles, fediverse profiles) | |
| Preview tests | Conditional (share tags are shipped) | Facebook Sharing Debugger, LinkedIn Post Inspector, manual sends |

### 6. Structured data (JSON-LD)

| Type | Mark | Notes |
|---|---|---|
| `WebSite` (`name`, `alternateName`, `url`) on home | Recommended | No `SearchAction` needed |
| `Organization` (`logo`, `sameAs`) | Recommended | |
| `BreadcrumbList` | Recommended (deep sites) | |
| `LocalBusiness` (`name`, `address`, `telephone`, `openingHoursSpecification`) | Recommended (physical or service-area business) | Details match the business's listings |
| `Article`/`BlogPosting`, `Product`, `Event`, `VideoObject` | Recommended (matching content) | Paywalled content adds `isAccessibleForFree` |
| Validate | Conditional (structured data is shipped) | Rich Results Test + Schema Markup Validator |

### 7. HTTP headers (pages, 404 and assets)

The values are a baseline for a static site with no third parties. An inline script or style, a third-party embed or a form that posts to another origin needs a wider policy. Deploy the policy as Report-Only first. `upgrade-insecure-requests` is ignored in Report-Only mode, so test it separately. A site that renders per request or builds HTML in the browser should use a nonce- or hash-based strict CSP, with Trusted Types where scripts write HTML.

| Header | Mark | Value |
|---|---|---|
| `Content-Security-Policy` | Required | `default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests` |
| `Strict-Transport-Security` | Required | Ramp `max-age` 300 → 604800 → 2592000, waiting out each stage and watching for failures. Then `max-age=63072000`, with `includeSubDomains` only once every subdomain serves HTTPS, internal and third-party hosts included |
| HSTS `preload` | Conditional (every subdomain stays HTTPS for good, and the owner has decided) | Add `preload`, then submit to hstspreload.org. Removal takes months |
| `X-Content-Type-Options` | Required | `nosniff` |
| `Referrer-Policy` | Required | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | Recommended | `camera=(), microphone=(), geolocation=(), payment=(), usb=()` for features the site does not use. An empty list also disables the feature on the page itself. Pages with wallet buttons or a payment iframe allow `payment` for the origins involved, with `allow="payment"` on the iframe |
| `Cross-Origin-Opener-Policy` | Recommended | `same-origin` (`same-origin-allow-popups` where OAuth or payment popups are used) |
| `Cross-Origin-Resource-Policy` | Recommended | `same-origin` (`cross-origin` for embeddable assets) |
| `X-Frame-Options` | Recommended | `DENY` |
| `Reporting-Endpoints` + CSP `report-to` | Recommended | Needs a collector |
| `Cross-Origin-Embedder-Policy` | Conditional (cross-origin isolation) | `require-corp` |
| `X-Robots-Tag` | Conditional (PDFs or other non-HTML files that should not rank) | `noindex`, or `Link: <url>; rel="canonical"` to an HTML equivalent |
| `X-XSS-Protection` | Omit | Or `0` |
| No version-leaking `Server`/`X-Powered-By` | Recommended | `curl -sI` |
| No `Set-Cookie` | Conditional (no accounts, sessions or consented trackers) | `curl -sI` |
| `Set-Cookie` attributes | Conditional (cookies are set) | `Secure` and `SameSite=Lax` or stricter on every cookie. `HttpOnly` unless a script must read the cookie. Session cookies take the `__Host-` prefix (which needs `Path=/` and no `Domain`) or, when shared across subdomains, `__Secure-` |
| `Access-Control-Allow-Origin` | Conditional (other origins call the site) | An allowlist of exact origins. Never `*` or a reflected origin with credentials. Send `Vary: Origin` when the value depends on the request |
| Verify | Required | MDN HTTP Observatory for the host (A+ with the static baseline), then `curl -sI` on a page **and** the 404 (the public scanner takes a hostname, not a path). The DevTools Issues panel lists CSP, cookie, CORS and mixed-content problems on each page tested |

### 8. Caching and cache busting

The values are a baseline for static files. A response that differs per visitor is never `public`.

| Item | Mark | Value |
|---|---|---|
| Hashed assets (`name.[hash].ext`) | Required | `public, max-age=31536000, immutable` |
| HTML | Required | `public, max-age=0, must-revalidate` where every visitor gets the same page. `private, no-cache` or `no-store` where they do not |
| Stable-name root files | Required | `max-age=86400` or less. `?v=2` on share image when changed |
| ETag/Last-Modified. Correct `Vary: Accept-Encoding` | Recommended | |
| bfcache eligible where every visitor gets the same page (no `unload`, no `no-store`). Pages that show private data keep `no-store` | Recommended | DevTools → Back/forward cache |
| Open pages survive a deploy | Conditional (code-split JavaScript or client-side routing) | The previous build's hashed assets stay reachable, or a failed chunk load triggers a full reload. Verify: open a page, deploy, then navigate |
| Edge cache key and `Vary` | Conditional (CDN-cached dynamic or hybrid routes) | Tracking parameters (`utm_*`, `gclid`, `fbclid`) stay out of the cache key. Any header or cookie that changes the response is in `Vary` or the key, and no unkeyed header or parameter can change a cached response (cache poisoning). The CDN caches by `Cache-Control`, not by file extension: a signed-in request for `/account/x.css` must not leave a private page in the shared cache (web cache deception) |
| Error responses | Recommended | `404` cached briefly or not at all. `5xx` and maintenance `503` are `no-store`, so an error does not outlive the fault |
| Edge lifetime and stale serving | Recommended (a CDN caches HTML) | `s-maxage` or `CDN-Cache-Control` (RFC 9213) sets the edge lifetime apart from the browser's, with a purge on publish. `stale-while-revalidate` and `stale-if-error` (RFC 5861) keep the last good page up while the origin is slow or down |
| Service worker | Conditional (one is shipped) | The worker script is served with `max-age=0`. An update path and a kill switch (a no-op worker) are tested before launch |

### 9. Redirects and URL policy

| Item | Mark | Notes |
|---|---|---|
| `http` → `https` on the same host, then the other host → the canonical one (apex or www) | Required | Preload-safe order |
| Trailing-slash policy matches build output. One 301/308 | Required | Never both forms 200 |
| URL format: lowercase, hyphenated, no file extension or session ID. A variant in another case redirects or answers `404` | Recommended | Never two spellings answering `200` |
| Legacy URL map, 301s kept indefinitely | Conditional (replacing a site) | Include documents, feed URLs, campaign paths and QR destinations, not only pages |
| Duplicate platform hostname redirects to the custom domain or carries `noindex` | Conditional (a separate custom domain is canonical) | `curl -sI` the host's own hostname (`*.pages.dev`, `*.workers.dev`, `*.netlify.app`, `*.vercel.app`) |
| No chains >1 hop. No internal links to redirects | Recommended | lychee, Screaming Frog. The `http` → `https` → canonical-host sequence is the exception |
| New permanent redirects ship as 302 (307 where the method must be preserved), then switch to 301/308 within days, once verified. A domain move ships as 301 from the start | Recommended | A cached 301 is hard to recall. Search Console's Change of Address checks for 301s |
| Redirect parameters (`?next=`) accept only same-site paths or an allowlist | Conditional (redirects from a parameter) | Open redirects feed phishing |

### 10. DNS and email authentication

The no-mail rows also apply to parked, defensive or redirect-only domains that send no mail. Null MX applies only when they also receive none.

| Record | Mark | Value |
|---|---|---|
| Apex A/AAAA (or flattened CNAME), plus `www` if used | Conditional (custom domain) | Test every published IPv4 and IPv6 address |
| `CAA` | Recommended | An `issue` record for every CA the host and CDN use, for example `0 issue "letsencrypt.org"`. `0 issuewild ";"` only where no wildcard certificate is used. `0 iodef "mailto:…"`. Where the CA supports it, `accounturi` binds issuance to one ACME account (RFC 8657) |
| DNSSEC | Recommended | dnsviz.net |
| No-mail: null MX | Conditional (the domain neither sends nor receives mail) | `MX 0 .` (RFC 7505) |
| No-mail: SPF | Conditional (the domain sends no mail) | `v=spf1 -all` |
| No-mail: DMARC | Conditional (the domain sends no mail) | `v=DMARC1; p=reject; sp=reject; np=reject; adkim=s; aspf=s;` (`rua=` optional) |
| No-mail: wildcard DKIM revocation | Conditional (the domain sends no mail) | `*._domainkey` TXT `v=DKIM1; p=` |
| Sending domain: SPF, DKIM 2048-bit with keys rotated, aligned DMARC ramped from `p=none` with reports to `quarantine` and `reject` ([RFC 9989](https://datatracker.ietf.org/doc/rfc9989/) retired `pct`. Its `t=y` flag asks receivers to apply the policy one level below the published one, and older receivers may ignore it) | Conditional (sends mail) | SPF stays within its 10 DNS lookups. Google/Yahoo/Microsoft bulk rules: spam complaints under 0.3% and one-click unsubscribe (RFC 8058) on marketing and subscribed mail |
| MTA-STS, TLS-RPT, BIMI | Recommended (mail domains) | |
| No dangling records: no CNAME, MX, NS or SPF include points at a service no longer controlled | Required | Quarterly review |
| Verification records and files (search consoles, mail, payment, apps, social) | Recommended | Inventoried, kept through redesigns and removed when stale |

### 11. Build / production optimizations

| Item | Mark | Notes |
|---|---|---|
| Brotli (precompressed) + zstd + gzip fallback | Recommended | `curl -sI -H 'Accept-Encoding: br'` |
| Minify, tree-shake, code-split, remove unused CSS | Recommended | |
| Scripts `defer`/`type="module"`. No render-blocking third parties | Required | |
| Subresource Integrity (`integrity` + `crossorigin`) on third-party scripts and styles | Conditional (third-party assets at a pinned version) | The baseline CSP allows none. Self-host where possible |
| Source maps: public on purpose, uploaded privately to error monitoring or not deployed | Recommended | A decision to record. Maps expose original source and comments |
| AVIF (or WebP). JPEG/PNG fallback via `<picture>` where the support policy or non-browser clients (feeds, email) need one. JPEG XL optional | Recommended | AVIF has been Baseline Widely available since July 2026. With no fallback, an unsupported client shows a broken image |
| `srcset` + `sizes`. `width`/`height` on images, video, iframes | Required | Prevents CLS |
| LCP image eager + `fetchpriority="high"`. Images below the first screen `loading="lazy" decoding="async"` | Required | |
| SVGO | Recommended | |
| Sanitize user-supplied SVG | Conditional (users upload SVG) | |
| Strip location, device and author metadata from published images and documents | Recommended | Keep ICC color profiles and intended rights fields, plus Content Credentials where provenance matters. Check with `exiftool` |
| Icons from one source: inline SVG components, or a same-origin `<symbol>` sprite (`<use href="/sprite.[hash].svg#id">`) | Recommended | External `<use>` fails cross-origin. `viewBox` per symbol. Decorative icons `aria-hidden="true"` |
| Self-hosted WOFF2, subset (pyftsubset/glyphhanger) + `unicode-range`, `font-display: swap`, preload 1–2 files with `crossorigin` | Conditional (web fonts) | Without `crossorigin` a preloaded font is fetched twice |
| Fallback metric overrides (`size-adjust`, `ascent-override`) | Recommended | |
| Media queries: reduced motion, color scheme, contrast, `forced-colors`, reduced transparency and `hover`/`pointer`, plus `print` where pages are likely to be printed | Required | |
| Logical properties, container queries, `clamp()`, `dvh`/`svh`, safe-area insets, `@supports` | Recommended | Per support policy |
| Video: `poster`, `preload="none"`, `<track>` captions | Conditional (video) | |
| Key interactions (menu, search, form submit) respond within 200 ms at 4× CPU throttle | Recommended | DevTools Performance (live LCP, INP and CLS, with CPU and network throttling, beside Chrome UX Report field data where enabled). Real-user INP is the final test |
| Lighthouse CI budgets | Recommended | |

### 12. Accessibility checks

| Check | Mark | Tool |
|---|---|---|
| Skip link. Landmarks. Logical headings | Required | Keyboard, axe |
| Visible focus, not entirely hidden by sticky headers, banners or chat widgets (2.4.11). No keyboard traps | Required | Keyboard |
| Targets ≥24×24 CSS px, or spaced as the criterion's exceptions allow (2.5.8) | Required | Manual |
| Dragging, path and multipoint gestures have a single-pointer alternative (2.5.1, 2.5.7) | Conditional (drag, swipe or pinch UI) | Manual |
| Accessible authentication (3.3.8) | Conditional (login) | Manual |
| Redundant entry (3.3.7). Consistent help (3.2.6) | Required | Manual |
| Labels, error identification and suggestions | Required | axe, screen reader |
| Legal, financial and data submissions can be reviewed, corrected or reversed before they commit (3.3.4) | Conditional (orders, payments or account data) | Manual |
| Status messages announced without moving focus (4.1.3) | Required | Screen reader |
| Focus moves into dialogs and returns on close. Client-side route changes update the title, move focus and are announced (2.4.2, 2.4.3) | Conditional (dialogs or client-side routing) | Keyboard, screen reader |
| Alt text on every image, empty for a decorative one | Required | WAVE |
| Text is real text, not an image of text, logos aside (1.4.5) | Required | Manual |
| Data tables have header cells and captions. Charts and maps have a text, table or list equivalent (1.1.1, 1.3.1) | Conditional (data tables, charts or maps) | axe, screen reader |
| Captions and transcripts. Audio description for prerecorded video (1.2.5) | Conditional (video or audio) | Manual |
| Downloadable documents tagged and readable, or an HTML equivalent | Conditional (PDFs, office files) | PAC, screen reader |
| Contrast ≥4.5:1 text, ≥3:1 large text/UI | Required | axe |
| Color is never the only signal (1.4.1). Link purpose is clear from the link text or its context (2.4.4) | Required | Manual |
| Reflow at 320 CSS px, which is 400% zoom at 1280 px wide (1.4.10). Text resizes to 200% (1.4.4) | Required | Browser |
| Text spacing overrides lose no content (1.4.12) | Required | Bookmarklet |
| Moving or auto-updating content can be paused. Time limits can be extended (2.2.1, 2.2.2) | Conditional (carousels, timers, auto-refresh) | Manual |
| Nothing flashes more than three times a second (2.3.1) | Required | Manual |
| `lang` on page and passages. Accessible names | Required | axe |
| Accessible name contains the visible label text (2.5.3) | Required | axe, voice control |
| Content shown on hover or focus is dismissible, hoverable and persistent (1.4.13) | Conditional (tooltips, menus, popovers) | Keyboard, pointer |
| Orientation is not locked to portrait or landscape (1.3.4) | Required | Manual |
| `autocomplete` tokens on fields that collect the user's own data (1.3.5) | Conditional (forms that collect personal data) | Manual |
| Automated accessibility scan | Required | axe-core, Pa11y or Lighthouse, in CI or a recorded local/browser run |
| Core tasks pass with screen readers: NVDA, VoiceOver (macOS/iOS), TalkBack | Required | Manual |

### 13. Privacy and consent checks

| Check | Mark | Notes |
|---|---|---|
| No non-essential storage, device access or tracking → no consent banner | Conditional (the site does none) | DevTools, `curl -sI` and the tracker inventory. Response headers alone do not show pixels or fingerprinting |
| Host injections off unless a recorded decision enables them (Cloudflare Email Obfuscation, Rocket Loader, Web Analytics auto-inject, Zaraz, bot cookies, managed `robots.txt` / Bot Preference Sync, Netlify snippets) | Required | View-source for `cdn-cgi`. Diff the served `robots.txt` against the repository copy |
| Analytics are cookieless (Plausible, Fathom, Umami, GoatCounter, Cloudflare Web Analytics) or consent-gated. A cookieless tool is still checked against the consent rules that apply | Conditional (analytics) | |
| Consent mechanism is a recorded choice: none needed, a first-party banner or a consent management platform | Conditional (non-essential storage, device access or tracking) | A Google-certified platform is required where AdSense, Ad Manager or AdMob serves the EEA, UK or Switzerland. Any mechanism blocks non-essential tags until a choice, records it with time and version, honors GPC where required, offers withdrawal and works by keyboard and screen reader. A hosted platform is a third-party script: it joins the inventory and the performance budget |
| Consent banner with equal "Reject all". A persistent footer link to change or withdraw consent. Consent Mode v2 for Google tags | Conditional (non-essential trackers) | Choices are recorded with time and banner version |
| Honor `Sec-GPC: 1` | Conditional (US covered states) | California also requires showing that the opt-out was applied |
| Server-side sharing follows consent and opt-out state, GPC included | Conditional (conversion APIs, server-side tagging or audience uploads) | Records: tag server configuration and vendor event logs |
| Third-party fonts and embeds are assessed for storage, tracking, personal data and transfers. Gate requests where applicable consent rules require it | Conditional (third-party fonts or embeds) | Inspect requests and provider behavior |
| DPAs, retention schedule, DSAR process | Conditional (personal data) | |

### 14. Pre-launch

| Check | Mark |
|---|---|
| Staging behind auth + `X-Robots-Tag: noindex` | Required |
| Content is proofread. A named owner approves release, with legal and other stakeholder review where required | Required |
| No placeholder text, sample data, default icons or `localhost`/staging URLs remain | Required |
| Text, media and interfaces meet agreed quality, rights and audience-fit criteria, regardless of production method | Required |
| Supported Markdown elements, component states and themes pass a specimen or representative-page review | Conditional (Markdown or reusable UI) |
| Secret scan passes on the repository and the build output | Required |
| Redirect map tested | Conditional (replacing a site) |
| Content migrated completely: counts match the inventory, with media, metadata and internal links carried over | Conditional (replacing a site) |
| Accounts, orders, subscriptions, payment tokens, consent records and suppression lists migrated and reconciled. Password hashes carried over and upgraded at next sign-in, not reset in bulk. Users told ahead of any step they must take | Conditional (replacing a site that has accounts or customers) |
| Content, orders and sign-ups frozen on the old site from the final export until cutover, or a plan carries late changes across | Conditional (replacing a site) |
| Rankings, traffic and top landing pages recorded as a baseline | Conditional (replacing a site) |
| DNS TTLs lowered to 300 s at least one old TTL ahead (24–48 h covers most) | Conditional (DNS change) |
| New host tested under the production hostname before DNS moves (`curl --resolve` or a hosts-file entry) | Conditional (DNS change) |
| Full DNS zone exported. Mail and verification records recreated before a nameserver move, then mail tested both ways | Conditional (nameserver change) |
| `DS` record removed and expired before a nameserver move, unless DNSSEC keys are migrated | Conditional (nameserver change with DNSSEC) |
| Registrar transfer done before any change to registrant details (under ICANN's Transfer Policy, a change of registrant name, organization or email starts a 60-day transfer lock unless the registrar lets the registrant opt out first. Country-code domains follow their registry's rules) | Conditional (registrar transfer) |
| HTTPS and renewal confirmed for each production hostname. Include apex and www where used | Required |
| Nu Html Checker, lychee, axe, Lighthouse, device and AT matrix | Required |
| DevTools Issues panel is clear on core pages, or each issue is recorded | Recommended |
| Forms and automated emails tested end to end, including intended recipient and template | Conditional (forms or automated email) |
| Each locale reviewed in context by a fluent reviewer: reciprocal `hreflang`, legal pages, emails, error states, text expansion and RTL | Conditional (multiple languages) |
| Live keys, endpoints and webhooks replace sandbox ones. For payments, one real transaction is placed and refunded | Conditional (payments or other sandboxed integrations) |
| Analytics, conversions and consent states verified with test events | Conditional (analytics) |
| Search Console + Bing Webmaster Tools verified | Recommended |
| Budgets, billing alerts and spend caps set on usage-priced services | Conditional (usage-priced hosting, functions or APIs) |
| Backups, rollback, launch owner, go/no-go | Required |
| Support, sales and editors briefed on what changes and who answers what the launch brings in | Recommended |

### 15. Launch day

| Check | Mark |
|---|---|
| Pre-launch `noindex` and access gate removed, only from pages meant to be public | Required |
| Private areas still refuse a signed-out visitor. Staging stays protected | Conditional (private areas or a staging site) |
| Any `robots.txt` and sitemap answer on the live host, and the served `robots.txt` matches the repository copy | Required |
| Edge bot rules agree with `robots.txt`: blocked crawlers are refused (`curl -A` with their user agent), and allowed crawlers, share unfurlers and feed readers get `200` unchallenged (real-crawler tools or bot logs. A spoofed user agent only tests user-agent rules) | Conditional (a CDN or host bot feature is on, or the policy blocks a crawler) |
| Verify redirects, canonical, 404 status, headers and HTTPS. Cookies and storage match the inventory | Required |
| `/.git/HEAD`, `/.env`, backup files and agent or tool configuration (`/AGENTS.md`, `/.mcp.json`) answer `404` on the live host unless published on purpose | Required |
| The live site is the intended release, checked by a build marker, a version string or a known change. A failed deploy can leave the old version serving | Required |
| Duplicate platform hostname redirected or carrying `noindex` | Conditional (a separate custom domain is canonical) |
| Submit sitemaps. IndexNow | Recommended |
| Share previews checked | Conditional (share tags are shipped) |
| Ad destinations, email templates, social profiles and app deep links point at live URLs | Conditional (replacing a site) |
| Monitoring on, and a test alert reached its owner | Required |
| Map and search profiles claimed, or updated to the live URL (e.g. Google Business Profile, Apple Business, Bing Places) | Conditional (the site represents a business) |
| Announce | Conditional (hard launch) |

### 16. Post-launch (first 4–8 weeks)

| Check | Mark |
|---|---|
| Daily errors, 404s, uptime. Weekly index coverage, Core Web Vitals and analytics baselines | Required |
| A search for the site's name shows the right page, title and description in each index that matters | Recommended |
| Ramp HSTS to the table 7 value | Required |
| Submit to hstspreload.org | Conditional (preload was decided) |
| Retrospective | Recommended |
| Rankings and traffic compared with the pre-launch baseline | Conditional (replacing a site) |
| Old site decommissioned, redirects kept | Conditional (replacing a site) |

### 17. Recurring maintenance

| Cadence | Task |
|---|---|
| Continuous | Dependabot/Renovate. Uptime, cert and domain alerts. CSP reports |
| Monthly | Routine dependency/CMS updates. Link check. 404 and analytics review. Core tasks on the live site, forms included. Zero-result site searches |
| Quarterly | Accessibility spot audit. Performance vs budgets. DNS review. Third-party inventory. Restore test. AI-crawler policy. `security.txt` expiry |
| Yearly | Legal pages and accessibility statement. Full WCAG audit. Content audit. Access review. Business listings. Regulations in scope. Browser support policy. Key and token rotation. Expiry register. Incident and rollback drill |
| On change | Re-audit privacy policy after vendor changes. Re-test share previews after meta changes. Revoke access the day a person or vendor leaves |

---

## Future / on the radar

As of December 2026.

- `Content-Signal` and the IETF aipref `Content-Usage` drafts: wait for an RFC and crawler commitments.
- Shared AI-training opt-out: OpenAI, Google, Microsoft and Anthropic said on October 30, 2026 that they will honor one `robots.txt` token, `__usage_ai-training`. It is a draft that states a usage preference and does not stop crawling. Anthropic honors it now, Bing from February 1, 2027 and Google from early 2027, so keep the per-crawler rules until each vendor confirms.
- RSL, TDMRep, pay-per-crawl, Web Bot Auth: watch if licensing content to AI is a goal.
- WCAG 3.0: Working Draft (September 2026). Its conformance model is still changing and has no A, AA or AAA levels, so there is no "WCAG 3 AA" to target. Review yearly.
- EN 301 549 v4.1.1 (WCAG 2.2): published September 2026. v3.2.1 stays the legal reference until the EU Official Journal cites v4.1.1.
- EU Digital Omnibus: the AI part is law (Regulation (EU) 2026/1744). The data and cookie part is still under negotiation, so do not change consent practice yet.
- EU-US Data Privacy Framework: an appeal (C-703/25 P) against the General Court's judgment of September 3, 2025 was brought on October 31, 2025. Check its outcome where US vendors rely on the framework, and keep standard contractual clauses ready.
- JPEG XL: decodes in Chrome 155, Firefox 158 and Safari 17 but not yet Edge, so it is not Baseline. Use it as an optional first `<picture>` source ahead of AVIF until then.
- Compression dictionaries: in Chromium and Firefox but not Safari, revisit when Baseline.
- `No-Vary-Search`: an Internet-Draft in the RFC Editor queue. It lets caches ignore query parameters that do not change the response, such as tracking parameters. Revisit when Baseline.
- Agent discovery and commerce (MCP `/.well-known/`, NLWeb, WebMCP, A2A agent cards, `agents.json` and the checkout protocols UCP, ACP and AP2): no settled standard. Watch if agents acting or buying on the site is a goal. WebMCP is in a Chrome origin trial from Chrome 149. Cloudflare can serve Markdown renditions by content negotiation (`Accept: text/markdown`).
- Certificate lifetimes: 200 days since March 15, 2026, 100 days from March 15, 2027 and 47 days from March 15, 2029. Domain validation reuse falls to 10 days in 2029, so renewal must be automated.
- C2PA Content Credentials: watch if image provenance matters, and check that the image pipeline does not strip them.
- California AB 566: browsers must offer an opt-out preference signal from January 1, 2027. Expect more `Sec-GPC` requests.
- UK subscription contracts regime (DMCC Act 2024): regulations made under it come into force on January 1, 2027. The regime adds pre-contract information, renewal reminders, cooling-off rights and easy exit. Confirm that the Act's own provisions commence the same day.
- US state privacy laws: Louisiana and Oklahoma (January 1, 2027), Alabama (May 1, 2027) and Vermont (January 1, 2028) join the list. Delaware's amendments apply from January 1, 2027.
- Children's online safety: California replaced its Age-Appropriate Design Code Act in September 2026 (AB 2246, with AB 1709 on addictive features and SB 1119 on companion chatbots). New York's SAFE for Kids Act rules apply from January 25, 2027. The EU KIDS Act was proposed on September 17, 2026. Confirm operative dates if minors are an audience.
- California Digital Age Assurance Act (AB 1043): operating systems and app stores send app developers an age-bracket signal, set for January 1, 2027. It reaches app shells. Check whether later amendments extend its effect to a developer's websites.
- EU Digital Fairness Act: proposed November 11, 2026, covering dark patterns, addictive design and unfair personalization. Watch if selling to EU consumers.
- India DPDP Act: notice, consent and security duties apply from May 13, 2027.

## Deliberately skipped

As of December 2026.

- `humans.txt`: no consumer.
- `browserconfig.xml` / `msapplication-*`: Windows tiles obsolete.
- Safari `mask-icon`: regular favicon used since Safari 12.
- `meta keywords`, `X-UA-Compatible`, `crossdomain.xml`: ignored or Flash-era.
- `X-XSS-Protection: 1`: harmful.
- Sitemap ping endpoints: deprecated by Google in 2023.
- Accessibility overlays: do not by themselves make a site conform.
- FAQ/HowTo markup for rich results: retired (HowTo in 2023, FAQ on May 7, 2026).
- Markup or files made only for AI answers (GEO, AEO): none is needed. It is the same work as search.
- W3C CSS Validator: tends to lag current CSS, so its errors are hints. Stylelint in CI is the check.
- Privacy Sandbox ad APIs (Topics, Protected Audience, Attribution Reporting): retired by Google in October 2025.
- EU ODR platform link: the platform closed on July 20, 2025. Remove the link from old templates.

## Caveats

- Some category bullets state a quality or an outcome that has no pass or fail test, such as "User is delighted", "intuitive", "where it matters" and "where appropriate". They are kept as design intent. Report them as observations with evidence, or agree a project threshold before the audit.
- A few rules leave the number to the project: how many failures trigger a challenge, how long the dependency cooldown lasts and how many days a new redirect stays temporary. Record the value chosen.

## Sources

Sources were checked in December 2026.

**Ethics**

- [W3C: Ethical Web Principles](https://www.w3.org/TR/ethical-web-principles/)

**Accessibility**

- [Accessibility Standards Canada: Summary: CAN/ASC-EN 301 549:2024](https://accessible.canada.ca/standards-and-technical-guides/standards-and-technical-guides-database/summary-can-asc-en-301-5492024-accessibility-requirements-ict-products-and-services-en-301-5492021-idt)
- [EUR-Lex: Directive (EU) 2016/2102 (Web Accessibility Directive)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016L2102)
- [EUR-Lex: Directive (EU) 2019/882 (European Accessibility Act)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32019L0882)
- [European Commission: AccessibleEU: European accessibility standard EN 301 549 has been updated](https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en)
- [European Commission: Web accessibility](https://digital-strategy.ec.europa.eu/en/policies/web-accessibility)
- [Government of Canada: Summary of the Accessible Canada Regulations](https://www.canada.ca/en/employment-social-development/programs/accessible-canada/regulations-summary-act.html)
- [Government of Ontario: O. Reg. 191/11: Integrated Accessibility Standards](https://www.ontario.ca/laws/regulation/110191)
- [U.S. Department of Health and Human Services: HHS extends mobile and web accessibility deadline](https://www.hhs.gov/press-room/hhs-extends-mobile-and-web-accessibility-deadline.html)
- [U.S. Department of Justice: ADA.gov: Guidance on web accessibility and the ADA](https://www.ada.gov/resources/web-guidance/)
- [U.S. Department of Justice: ADA.gov: State and local governments, first steps toward complying with the ADA Title II web and mobile application accessibility rule](https://www.ada.gov/resources/web-rule-first-steps/)
- [U.S. General Services Administration: Section508.gov: Accessibility Conformance Report (ACR) and VPAT FAQ](https://www.section508.gov/sell/acr-vpat-faq/)
- [W3C: Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/)
- [W3C Web Accessibility Initiative: ATAG at a Glance](https://www.w3.org/WAI/standards-guidelines/atag/glance/)
- [W3C Web Accessibility Initiative: Evaluating web accessibility overview](https://www.w3.org/WAI/test-evaluate/)
- [W3C Web Accessibility Initiative: WCAG 2 Overview](https://www.w3.org/WAI/standards-guidelines/wcag/)
- [W3C Web Accessibility Initiative: WCAG 3 Introduction](https://www.w3.org/WAI/standards-guidelines/wcag/wcag3-intro/)
- [web.dev: Learn Accessibility: Content structure](https://web.dev/learn/accessibility/structure)

**Client agnosticism & resilience**

- [MDN: prefers-reduced-data](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-data)
- [MDN: Progressive enhancement](https://developer.mozilla.org/en-US/docs/Glossary/Progressive_Enhancement)
- [MDN: The meta element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta)
- [web.dev: Adaptive icon support in PWAs with maskable icons](https://web.dev/articles/maskable-icon)
- [web.dev: Baseline](https://web.dev/baseline)
- [web.dev: Learn PWA: Web app manifest](https://web.dev/learn/pwa/web-app-manifest)

**Internationalization & localization**

- [EUR-Lex: Regulation (EU) 2018/302 on unjustified geo-blocking](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32018R0302)
- [Google Search Central: Localized versions of your pages](https://developers.google.com/search/docs/specialty/international/localized-versions)
- [Google Search Central: Managing multi-regional and multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)

**Security**

- [CA/Browser Forum: Baseline Requirements for TLS Server Certificates](https://cabforum.org/working-groups/server/baseline-requirements/requirements/)
- [hstspreload.org: HSTS Preload List Submission](https://hstspreload.org/)
- [IETF: RFC 9116: A File Format to Aid in Security Vulnerability Disclosure](https://www.rfc-editor.org/rfc/rfc9116.html)
- [MDN: Access-Control-Allow-Origin header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin)
- [MDN: Clear-Site-Data header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data)
- [MDN: HTTP Observatory: Tests and scoring](https://developer.mozilla.org/en-US/observatory/docs/tests_and_scoring)
- [MDN: Permissions Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Permissions_Policy)
- [MDN: Secure cookie configuration](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/Cookies)
- [MDN: Set-Cookie header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)
- [MDN: X-XSS-Protection header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-XSS-Protection)
- [NIST: SP 800-63B-4: Authentication and Authenticator Management](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [OWASP: Application Security Verification Standard](https://asvs.owasp.org/)
- [OWASP: Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [OWASP: Bot Management and Anti-Automation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.html)
- [OWASP: HTTP Security Response Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- [OWASP: Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [OWASP: Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [OWASP: Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
- [OWASP: Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [W3C: A Well-Known URL for Changing Passwords](https://www.w3.org/TR/change-password-url/)
- [W3C: A Well-Known URL for Relying Party Passkey Endpoints](https://www.w3.org/TR/passkey-endpoints/)
- [W3C: Upgrade Insecure Requests](https://www.w3.org/TR/upgrade-insecure-requests/)

**Privacy & data protection**

- [California Department of Justice: California Consumer Privacy Act (CCPA)](https://oag.ca.gov/privacy/ccpa)
- [California Department of Justice: Privacy policies (CalOPPA)](https://oag.ca.gov/privacy/facts/online-privacy/privacy-policy)
- [California Privacy Protection Agency: Announcement on AB 566 (opt-out preference signals in browsers)](https://cppa.ca.gov/announcements/2025/20251008_2.html)
- [EUR-Lex: Case C-703/25 P, Latombe v Commission (notice of appeal, OJ C, 2025/6610)](https://eur-lex.europa.eu/eli/C/2025/6610/oj)
- [EUR-Lex: Regulation (EU) 2016/679 (GDPR)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016R0679)
- [European Commission: Proposal for an EU KIDS Act](https://digital-strategy.ec.europa.eu/en/library/proposal-eu-kids-act-eu-keeping-internet-digital-spaces-accountable-and-trustworthy)
- [European Data Protection Board: Guidelines 2/2023 on the technical scope of Art. 5(3) of the ePrivacy Directive](https://www.edpb.europa.eu/system/files/2023-11/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_en.pdf)
- [European Data Protection Board: Guidelines 3/2018 on the territorial scope of the GDPR (Article 3)](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_3_2018_territorial_scope_after_public_consultation_en_1.pdf)
- [Federal Register: Children's Online Privacy Protection Rule (final rule, April 22, 2025)](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule)
- [Global Privacy Control: Implementation](https://globalprivacycontrol.org/implementation)
- [Google: Tag Platform: Set up consent mode on websites](https://developers.google.com/tag-platform/security/guides/consent)
- [Information Commissioner's Office: Guidance on the use of storage and access technologies: What are the exceptions?](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/)
- [Information Commissioner's Office: Guide to accountability and governance: Documentation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/documentation/)
- [Information Commissioner's Office: Right to erasure](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure/)
- [Louisiana State Legislature: RS 51:1780.13](https://www.legis.la.gov/legis/Law.aspx?d=1487742)
- [New York State Attorney General: Attorney General James and Governor Hochul release final SAFE for Kids Act rules](https://ag.ny.gov/press-release/2026/attorney-general-james-and-governor-hochul-release-final-safe-kids-act-rules)
- [U.S. Department of Health and Human Services: Use of online tracking technologies by HIPAA covered entities and business associates](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/hipaa-online-tracking/index.html)
- [Washington State Office of the Attorney General: Protecting Washingtonians' personal health data and privacy](https://www.atg.wa.gov/protecting-washingtonians-personal-health-data-and-privacy)
- [WebKit: Tracking Prevention in WebKit](https://webkit.org/tracking-prevention/)

**Legal & compliance**

- [EUR-Lex: Directive (EU) 2024/825 (empowering consumers for the green transition)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024L0825)
- [EUR-Lex: Directive 2000/31/EC on electronic commerce](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32000L0031)
- [EUR-Lex: Directive 2005/29/EC on unfair commercial practices (consolidated September 27, 2026)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02005L0029-20260927)
- [EUR-Lex: Directive 2011/83/EU on consumer rights (consolidated September 27, 2026)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02011L0083-20260927)
- [EUR-Lex: Directive 98/6/EC on price indications (consolidated May 28, 2022)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A01998L0006-20220528)
- [EUR-Lex: Regulation (EU) 2022/2065 (Digital Services Act)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022R2065)
- [EUR-Lex: Regulation (EU) 2023/988 on general product safety](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023R0988)
- [European Commission: Digital Fairness Act](https://commission.europa.eu/law/law-topic/consumer-protection-law/digital-fairness-act_en)
- [European Commission: Safer and more secure digital products](https://commission.europa.eu/news-and-media/news/safer-and-more-secure-digital-products-2026-09-11_en)
- [Financial Conduct Authority: FCA Handbook, FPCOB 4.2 Communications and financial promotions](https://handbook.fca.org.uk/handbook/fpcob4/fpcob4s2)
- [ISO: ISO 24495-2:2025 Plain language, Part 2: Legal communication](https://www.iso.org/standard/85774.html)
- [legislation.gov.uk: Online Safety Act 2023, Schedule 1](https://www.legislation.gov.uk/ukpga/2023/50/schedule/1)
- [legislation.gov.uk: Online Safety Act 2023, section 4](https://www.legislation.gov.uk/ukpga/2023/50/section/4)
- [legislation.gov.uk: The Consumer Subscription Contracts (Cancellation and Information) Regulations 2026, regulation 1](https://www.legislation.gov.uk/uksi/2026/1275/regulation/1/made)
- [legislation.gov.uk: The Electronic Commerce (EC Directive) Regulations 2002, regulation 6](https://www.legislation.gov.uk/uksi/2002/2013/regulation/6)
- [Ofcom: Important dates for online safety compliance](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/important-dates-for-online-safety-compliance)
- [U.S. Copyright Office: Section 512 of Title 17](https://copyright.gov/512/)

**Infrastructure & services**

- [Cloudflare: Pages: Headers](https://developers.cloudflare.com/pages/configuration/headers/)
- [ICANN: Enforcement of registration data accuracy obligations before and after GDPR](https://www.icann.org/resources/pages/registration-data-accuracy-obligations-gdpr-2021-06-14-en)
- [ICANN: Transfer Policy](https://www.icann.org/en/contracted-parties/accredited-registrars/resources/domain-name-transfers/policy)
- [IETF: RFC 1034: Domain Names - Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034.html)
- [IETF: RFC 8657: Certification Authority Authorization (CAA) Record Extensions for Account URI and ACME Method Binding](https://www.rfc-editor.org/rfc/rfc8657.html)
- [IETF: RFC 8659: DNS Certification Authority Authorization (CAA) Resource Record](https://www.rfc-editor.org/rfc/rfc8659.html)
- [Let's Encrypt: Certificate Authority Authorization (CAA)](https://letsencrypt.org/docs/caa/)

**Performance & optimization**

- [Chrome for Developers: bfcache and Cache-Control: no-store](https://developer.chrome.com/docs/web-platform/bfcache-ccns)
- [IETF: draft-ietf-httpbis-no-vary-search: No-Vary-Search](https://datatracker.ietf.org/doc/draft-ietf-httpbis-no-vary-search/)
- [IETF: RFC 5861: HTTP Cache-Control Extensions for Stale Content](https://www.rfc-editor.org/rfc/rfc5861.html)
- [IETF: RFC 9213: Targeted HTTP Cache Control](https://www.rfc-editor.org/rfc/rfc9213.html)
- [MDN: HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching)
- [MDN: Redirections in HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections)
- [MDN: Speculation Rules API](https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API)
- [web-features explorer: AVIF](https://web-platform-dx.github.io/web-features-explorer/features/avif/)
- [web-features explorer: Compression Dictionary Transport](https://web-platform-dx.github.io/web-features-explorer/features/compression-dictionary-transport/)
- [web-features explorer: JPEG XL](https://web-platform-dx.github.io/web-features-explorer/features/jpegxl/)
- [web.dev: Best practices for fonts](https://web.dev/articles/font-best-practices)
- [web.dev: Preload critical assets to improve loading speed](https://web.dev/articles/preload-critical-assets)
- [web.dev: The most effective ways to improve Core Web Vitals](https://web.dev/articles/top-cwv)
- [web.dev: Time to First Byte (TTFB)](https://web.dev/articles/ttfb)
- [web.dev: Web Vitals](https://web.dev/articles/vitals)

**Sustainability**

- [W3C: Web Sustainability Guidelines (WSG)](https://www.w3.org/TR/web-sustainability-guidelines/)

**Search & discoverability**

- [Google: Search Console Help: Change of Address tool](https://support.google.com/webmasters/answer/9370220)
- [Google Search Central: Block Search indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- [Google Search Central: How to specify a canonical URL with rel="canonical" and other methods](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Google Search Central: Provide a site name to Google Search](https://developers.google.com/search/docs/appearance/site-names)
- [Google Search Central: Qualify your outbound links to Google](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)
- [Google Search Central Blog: Sitemaps ping endpoint is going away](https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping)
- [IETF: RFC 9309: Robots Exclusion Protocol](https://datatracker.ietf.org/doc/html/rfc9309)
- [sitemaps.org: Sitemaps XML format](https://www.sitemaps.org/protocol.html)

**AI & agents**

- [Anthropic: Does Anthropic crawl data from the web, and how can site owners block the crawler?](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)
- [Anthropic: How do Anthropic-hosted browsers identify themselves when they browse the web on a user's behalf?](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf)
- [Chrome for Developers: WebMCP](https://developer.chrome.com/docs/ai/webmcp)
- [Cloudflare: Bots: Managed robots.txt](https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/)
- [Cloudflare: Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/)
- [EUR-Lex: Regulation (EU) 2026/1744 (Digital Omnibus on AI)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026R1744)
- [European Commission: AI Act Service Desk: Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113)
- [European Commission: AI Act Service Desk: Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50)
- [European Commission: Commission publishes Code of Practice on marking and labelling AI-generated content](https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content)
- [Google: Search Console Help: Search generative AI control](https://support.google.com/webmasters/answer/16908024)
- [Google Search Central: Control how your content is used for generative AI at Google](https://developers.google.com/search/docs/fundamentals/gen-ai-controls)
- [Google Search Central: Google's guide to optimizing for generative AI features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [IETF: draft-ietf-aipref-attach: Associating AI Usage Preferences with Content in HTTP](https://datatracker.ietf.org/doc/draft-ietf-aipref-attach/)
- [IETF: draft-kelley-aipref-training-preference-signal-00: Machine-Readable Training Preference Signal](https://datatracker.ietf.org/doc/html/draft-kelley-aipref-training-preference-signal-00)
- [Microsoft Bing: Your content, your choice: clearer preferences for training and grounding](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/)
- [OpenAI: Overview of OpenAI crawlers](https://developers.openai.com/api/docs/bots)
- [OWASP: Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)

**Marketing & distribution**

- [Federal Trade Commission: CAN-SPAM Act: A Compliance Guide for Business](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
- [Federal Trade Commission: The Consumer Reviews and Testimonials Rule: Questions and Answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers)
- [Information Commissioner's Office: Guidance on direct marketing using electronic mail: What else do we need to consider?](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-direct-marketing-using-electronic-mail/what-else-do-we-need-to-consider)
- [Innovation, Science and Economic Development Canada: Canada's anti-spam legislation: Getting consent to send email](https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en/getting-consent-send-email)
- [Open Graph protocol: The Open Graph protocol](https://ogp.me/)

**Forms & transactional email**

- [Google: Gmail Help: Email sender guidelines](https://support.google.com/mail/answer/81126)
- [IETF: RFC 7505: A "Null MX" No Service Resource Record for Domains That Accept No Mail](https://www.rfc-editor.org/rfc/rfc7505.html)
- [IETF: RFC 8461: SMTP MTA Strict Transport Security (MTA-STS)](https://www.rfc-editor.org/rfc/rfc8461.html)
- [IETF: RFC 9989: Domain-Based Message Authentication, Reporting, and Conformance (DMARC)](https://www.rfc-editor.org/rfc/rfc9989.html)
- [web.dev: Learn Forms: Styling form controls](https://web.dev/learn/forms/styling-form-controls)

**Analytics & measurement**

- [Google: Privacy Sandbox: Update on plans for Privacy Sandbox technologies](https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies)
- [Plausible Analytics: Data policy](https://plausible.io/data-policy)

**Quality assurance & testing**

- [Chrome for Developers: Issues: Find and fix problems](https://developer.chrome.com/docs/devtools/issues)
- [Chrome for Developers: Performance panel: Analyze your website's performance](https://developer.chrome.com/docs/devtools/performance/overview)

**Conditional features**

- [Android Developers: Configure website associations (Digital Asset Links)](https://developer.android.com/training/app-links/configure-assetlinks)
- [Apple: App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Electron: Security](https://www.electronjs.org/docs/latest/tutorial/security)
- [Federal Trade Commission: Complying with the Take It Down Act](https://www.ftc.gov/business-guidance/resources/complying-take-it-down-act)
- [Federal Trade Commission: Informing Businesses about the INFORM Consumers Act](https://www.ftc.gov/business-guidance/resources/informing-businesses-about-inform-consumers-act)
- [Google: AdMob Help: New Consent Management Platform requirements for serving ads in the EEA, the UK and Switzerland](https://support.google.com/admob/answer/13554020)
- [IAB Tech Lab: ads.txt and app-ads.txt](https://iabtechlab.com/ads-txt/)
- [IETF: RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html)
- [IPFS Docs: IPFS Gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/)
- [PCI Security Standards Council: FAQ 1588: SAQ A eligibility criteria for script attacks](https://www.pcisecuritystandards.org/faqs/1588/)
- [PCI Security Standards Council: Important Updates Announced for Merchants Validating to Self-Assessment Questionnaire A](https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a)
- [Stripe: How do I prevent card testing attacks?](https://support.stripe.com/questions/how-do-i-prevent-card-testing-attacks)
- [Tor Project: Onion-Location](https://community.torproject.org/onion-services/advanced/onion-location/)
- [WebKit: Web Push for Web Apps on iOS and iPadOS](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)
