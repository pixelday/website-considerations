# Website Considerations

A checklist of modern website requirements. Category sections state principles; the [Detailed Checklist](#detailed-checklist) makes them verifiable. Markers: **R** = Required, **Rec** = Recommended, **C** = Conditional (condition stated). Last reviewed: December 2026.

## Table of Contents
- [Development Process](#development-process)
- [Function](#function)
- [Ethics](#ethics)
- [Content](#content)
- [Usability & UX](#usability--ux)
- [Accessibility](#accessibility)
- [Aesthetics](#aesthetics)
- [Brand Adherence](#brand-adherence)
- [Client Agnosticism & Resilience](#client-agnosticism--resilience)
- [Internationalization & Localization](#internationalization--localization)
- [Security](#security)
- [Privacy & Data Protection](#privacy--data-protection)
- [Legal & Compliance](#legal--compliance)
- [Infrastructure & Services](#infrastructure--services)
- [Maintainability & Scalability](#maintainability--scalability)
- [Content Management](#content-management)
- [Performance & Optimization](#performance--optimization)
- [Sustainability](#sustainability)
- [Search & Discoverability](#search--discoverability)
- [Social Media & Distribution](#social-media--distribution)
- [Forms & Transactional Email](#forms--transactional-email)
- [Third-Party Services & Embeds](#third-party-services--embeds)
- [Analytics & Measurement](#analytics--measurement)
- [Quality Assurance & Testing](#quality-assurance--testing)
- [Launch Strategy](#launch-strategy)
- [Monitoring & Operations](#monitoring--operations)
- [Maintenance, Governance & Handover](#maintenance-governance--handover)
- [Conditional Features](#conditional-features)
- [Project-specific](#project-specific)
- [Detailed Checklist](#detailed-checklist)
- [Future / On the Radar](#future--on-the-radar)
- [Deliberately Skipped](#deliberately-skipped)

---

## Development Process
- Discovery comes first: users, stakeholders, competitors, existing content (inventory/audit) and technical constraints are understood.
- Goals, budget, timeline, roles (RACI) and decision-makers are identified.
- A definition of done, acceptance criteria and a browser support policy exist before build starts.
- Architecture needs to be set up (web hosting, build system, frameworks, etc.).
- Text content has to be written and all media assets have to be produced.
- Page elements have to be designed and then built.
- Data/content needs to be entered.
- Finished work has to be tested and then deployed.
- Usage data has to be analyzed to determine effectiveness.
- Repeat.

## Function
- Website has clearly-defined core business, product, design, and technical goals
- Website achieves these goals, measured against the KPIs in [Analytics](#analytics--measurement)
- The purpose of the website has been identified (e.g. is it primarily a brochure site? Blog? Web app? Is it driven by static content? User-generated content? Etc.)
- Primary audiences and their top tasks are named

## Ethics
- **Social responsibility**: Is there anyone who might be negatively impacted by this work? How will you assess this impact?
- **Diversity and Inclusion**: How will you consider the needs of a diverse group of people? Who might be excluded from the benefits of this work? (See [Accessibility](#accessibility).)
- **Transparency and accountability**: How will you communicate clearly about how this system works? How will you be accountable for errors made by the system?
- **Honest design**: No dark patterns (confirmshaming, pre-ticked boxes, hidden costs, hard cancellation, fake urgency).
- **AI and provenance**: Is AI-generated content, and any AI feature on the site, disclosed where it matters?
- **Privacy**: see [Privacy & Data Protection](#privacy--data-protection). **Sustainability**: see [Sustainability](#sustainability).

## Content
- **Integrity**: Content is truthful, informative, and useful
- **Technicality**: Text content is spelled correctly and grammatically correct
- **Quality**: Text content is concise, to the point, and shares a consistent voice. Image, video, and audio content is professionally-produced and serves its purpose
- **Plain language**: Reading level suits the audience; jargon is explained; inclusive language is used
- **Information Architecture**: Well-structured, user-focused content hierarchies and flows that anticipate users' needs and attention spans
- **Trust signals**: Clear ownership, about and contact information, authorship and dates where relevant
- **Governance**: Every page has an owner and a review date; outdated content is updated, redirected or removed
- **States**: Empty, loading, error and success states are written, not left to defaults

## Usability & UX
- User is able to achieve their goals as efficiently and painlessly as possible
- Views and navigation are intuitive and leverage familiar paradigms
- Functional UI looks and feels smooth, solid, and snappy
- Error messages exist for likely edge cases, explain what happened, and say how to recover
- Users can always find their way: clear navigation, breadcrumbs where deep, search where large, a helpful 404
- User feels safe, confident, and well taken care of
- User is delighted; fun stuff and easter eggs (budget-permitting) never get in the way

## Accessibility
- Website conforms to WCAG 2.2 Level AA
- Content is usable with screen readers, keyboard-only input, voice control, zoom and captions
- Semantic HTML first; ARIA only when native elements can't do the job
- Color, contrast, text size, spacing and motion respect user needs and OS preferences
- Accessibility is tested manually with real assistive technology, not only automated tools
- No accessibility overlays
- A public accessibility statement exists and offers a feedback route

## Aesthetics
- Presentation is beautiful and professional
- Design is simple and clean, and good graphic design principles are employed (e.g. grids, color, typography, negative space, etc.)
- Subtle interactions and transition animations enhance (but don't overpower) the experience, and respect reduced-motion preferences
- Design is systematized (tokens for color, type, spacing); light and dark themes are both deliberate if offered

## Brand Adherence
- Any existing brand, marketing, and design style guidelines are followed
- Brand assets are consistent across favicon, manifest, social profiles and structured data

## Client Agnosticism & Resilience
- Website is agnostic to device, input method (touch, mouse, keyboard, voice) and browser
- Website is responsive and adapts to any screen size, orientation and zoom level
- A written browser support policy exists (e.g. Baseline "Widely available" plus named exceptions)
- Progressive enhancement: core content and tasks work without JavaScript; enhancements are feature-detected
- Website degrades gracefully on older browsers and on slow, flaky or offline connections
- Failure of a third-party service never breaks the core experience
- User preferences are respected: reduced motion, contrast, color scheme, forced colors, reduced transparency, reduced data
- Print styles exist where pages are likely to be printed

## Internationalization & Localization
- Target languages and regions are decided, along with who translates, who reviews, and how updates propagate
- Every page declares its language and direction; language changes within a page are marked
- URL strategy per locale is chosen (subdirectory, subdomain or ccTLD) and alternates are linked with hreflang
- Users choose their language explicitly and the choice is remembered; never auto-redirect solely on IP or Accept-Language
- Layouts survive text expansion, RTL scripts and long words (logical CSS properties)
- Dates, numbers, currencies, plurals, sorting and time zones are formatted per locale (Intl APIs)
- Fonts cover every script used
- Metadata, alt text, share tags, structured data, legal pages, forms and imagery are localized and culturally appropriate
- Machine translation is reviewed by a human and disclosed where appropriate
- Pseudo-localization is used to test before real translations arrive

## Security
- Sensitive data is protected in transit and at rest
- System cannot be easily compromised; the architecture minimizes attack surface (e.g. SSG)
- HTTPS everywhere with automated certificate renewal; security headers are set
- Third-party code is minimized, pinned, audited and integrity-checked
- All accounts (registrar, DNS, host, CMS, analytics, repo) use 2FA, least privilege and a shared password manager
- Domains and subdomains cannot be taken over (no dangling DNS; platform hostnames don't serve a duplicate site)
- Forms are protected from abuse without punishing humans (see [Forms](#forms--transactional-email))
- Vulnerabilities can be reported (security.txt) and there is an incident plan
- Participants use common sense when dealing with sensitive data

## Privacy & Data Protection
- Data collected is inventoried and minimized: what, why, lawful basis, where stored, who processes it, how long it is kept
- Users understand how their data is used, in plain language
- Consent is obtained before non-essential storage or tracking (EU/UK); no banner is needed if nothing non-essential is set
- Opt-out preference signals (Global Privacy Control) are honored where law requires
- Sensitive data (health, children, precise location) is avoided or specially handled
- Vendors have data-processing agreements; international transfers have a legal basis
- Data-subject requests can be fulfilled within legal deadlines; there is a breach-response plan

## Legal & Compliance
- Content creators have granted permission for usage of all content (including model/property releases)
- Usage of any 3rd-party code libraries, fonts, media assets, etc. is compatible with their licenses, and attribution requirements are met
- Content is not defamatory and does not infringe on anyone's rights (copyright, trademark)
- Material complies with local law, including consumer protection and advertising rules
- Privacy Policy, Terms, accessibility statement, copyright notice and (where required) imprint pages exist and are linked from every page
- E-commerce, UGC, children's data and AI features trigger additional obligations (see [Conditional Features](#conditional-features))

## Infrastructure & Services
- Domain is registered to the organization, auto-renews, and is registrar-locked
- DNS records are properly set up, documented and protected (DNSSEC, CAA, email authentication)
- Web hosting is reliable, responsive, and well-optimized for the website running on it
- CDNs are used where appropriate
- Environments (local, preview, staging, production) are separated; non-production is not publicly indexable
- Deploys are atomic and can be rolled back instantly
- Custom back-end services are working correctly, are secure, and can handle the load
- Any integration with 3rd-party services or APIs is working properly with minimal downtime and has a fallback

## Maintainability & Scalability
- Website is built on a robust architecture that lends itself to scaling in the future
- All code is valid and standards-compliant
- Code best practices are used and enforced (linting, formatting, type checking)
- Views are data-centric and content can be managed easily without the risk of breaking the views
- Code is modular; repeated assets (e.g. icons) are generated from a single source of truth
- Code is versioned (e.g. via Git) with a protected main branch and code review
- Code is well-documented (README, architecture decisions, runbook)
- Builds are reproducible (lockfiles, pinned runtime versions); dependencies are updated on a schedule
- CI runs tests, validation, accessibility and performance checks on every change

## Content Management
- The CMS model (none, Git-based, headless, traditional) fits the editors and the update frequency
- Content is modeled as structured fields so it can be reused and localized
- Editorial workflow supports draft, preview, review, schedule, publish and unpublish
- Roles and permissions follow least privilege; editor accounts use SSO or 2FA
- Revision history allows rollback
- Media library requires alt text and generates responsive renditions automatically
- Slug changes create redirects automatically
- Required SEO/share fields and character limits are validated at entry
- Content can be exported in an open format (no lock-in) and is backed up
- Publishing triggers rebuilds/cache purges reliably
- Editors are trained and have written guidance; the CMS is kept patched

## Performance & Optimization
- Website meets Core Web Vitals "good" thresholds in field data (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile)
- Performance budgets are defined and enforced in CI
- Front-end code is as lightweight as possible (no unnecessary libraries or frameworks, no memory leaks, minimal hydration)
- Images, fonts and media are optimized, responsive and served in modern formats
- Text assets are minified and compressed (Brotli/zstd with gzip fallback)
- Caching is deliberate: fingerprinted assets cached forever, HTML revalidated
- Render-blocking resources and long main-thread tasks are minimized
- Decreased reliance on real-time services for rendering content
- Pages are eligible for the back/forward cache
- Performance analysis tools (lab and real-user) are used to fine-tune the experience

## Sustainability
- Page weight and request counts are budgeted as a proxy for energy use
- Hosting uses verified renewable energy where possible
- Media is used deliberately (no autoplay video backgrounds by default)
- Unused pages, assets, scripts and data are deleted rather than accumulated
- The W3C Web Sustainability Guidelines are consulted

## Search & Discoverability
- There is an awareness of search considerations when developing content; content is helpful, original and demonstrates expertise
- Markup leverages appropriate semantics (one h1, logical headings, landmarks, real links)
- Every indexable page has a unique title, meta description and self-referencing canonical
- Index control is deliberate: noindex for pages that shouldn't rank; robots.txt for crawl control only
- Sitemaps list exactly the indexable URLs and are submitted to search engines
- Structured data describes the site, organization and key content types, and matches visible content
- View layers do not use any tricks that might penalize search rankings
- Content renders without client-side JavaScript or is verified to render for crawlers
- Google Search Console and Bing Webmaster Tools are used to identify issues
- An explicit AI-crawler policy exists (search, training, user-initiated fetches)

## Social Media & Distribution
- Website is configured to be easily shared (Open Graph and X card tags, share images with alt text)
- Share previews are tested on the platforms that matter
- Website promotes its own social media channels with plain links; profiles link back (rel="me" where supported)
- Feeds exist if there's a content stream (RSS/Atom/JSON Feed with autodiscovery)
- Newsletter signups use double opt-in
- Social embeds and share buttons don't load third-party trackers by default (plain links, click-to-load facades)

## Forms & Transactional Email
- Every form has visible labels, correct input types and autocomplete attributes, and accessible error messages
- Spam protection is privacy- and accessibility-respecting (honeypot, rate limiting, invisible challenge) before resorting to puzzles
- Submissions are delivered reliably, stored only as long as needed, and confirmed to the user
- Transactional email comes from an authenticated domain (SPF, DKIM, DMARC alignment)

## Third-Party Services & Embeds
- An inventory exists of every third-party script, font, embed, API and SaaS, with owner, purpose, data shared and cost
- Each addition is justified against performance, privacy, security and accessibility cost
- Embeds (maps, video, social) are lazy-loaded behind facades and privacy-enhanced modes
- Host/CDN features that inject scripts or cookies are known and deliberately enabled or disabled

## Analytics & Measurement
- KPIs and a measurement plan are tied to the goals in [Function](#function)
- Data is collected using the least invasive tool that answers the questions (cookieless by default)
- Event and UTM naming conventions are documented
- Bot traffic, AI crawlers and AI referrals are identified and segmented
- Real-user Core Web Vitals data is collected
- Session replay, heatmaps and A/B tests are used only after privacy review and with appropriate consent
- Data is analyzed on a set cadence to further high-level goals; retention limits are set

## Quality Assurance & Testing
- Website has been thoroughly tested and determined to achieve the above goals
- A browser/device matrix and an assistive-technology matrix are defined and tested
- Automated checks (HTML validation, links, accessibility, performance, visual regression) run in CI; manual testing covers the rest
- Content has been proofread (see [Content](#content))
- Any bugs that are uncovered are tracked, triaged, and fixed

## Launch Strategy
- A launch owner and a written launch checklist exist; go/no-go is an explicit decision
- Pre-launch: content freeze, redirect map from any old site, DNS TTLs lowered, staging behind auth, full QA, legal and stakeholder sign-off
- Launch day: indexability switched on, redirects/headers/certificates verified on the live host, sitemaps submitted, monitoring on, share previews checked
- Rollback plan is rehearsed
- Soft vs hard launch is decided; the announcement plan is ready
- Post-launch: errors, 404s, index status, Core Web Vitals and analytics baselines are watched closely; a retrospective is held
- The old site, DNS and accounts are decommissioned safely (redirects kept indefinitely)

## Monitoring & Operations
- Uptime, certificate expiry, domain expiry and DNS changes are monitored with alerts to a named person
- Client-side errors, 404s and redirect chains are reviewed
- Security reports (CSP violations, security.txt contact) reach someone who acts on them
- Backups exist and restores are tested
- There is an incident process and, for larger sites, a status page

## Maintenance, Governance & Handover
- Recurring tasks are scheduled with owners (see the recurring table)
- Credentials, accounts and billing are owned by the organization in a shared password manager; no single point of failure
- Documentation (README, runbook, architecture decisions, vendor list) lets someone new take over
- Codebase and content licenses are explicit
- An end-of-life plan exists: archive, redirects, data deletion and domain retention

## Conditional Features
- **User accounts**: passkeys/WebAuthn or MFA, NIST SP 800-63B-aligned passwords (length over complexity, breached-password checks, no forced rotation), secure cookies, CSRF protection, `/.well-known/change-password`, account deletion
- **E-commerce**: PCI DSS v4.0.1 scope minimized via hosted payment fields, price/tax transparency, EU withdrawal button, order emails
- **User-generated content**: moderation and reporting, DMCA agent (US) / DSA notice-and-action (EU), sanitization of uploaded SVG/HTML
- **AI features**: disclosure that users are interacting with AI, prompt-injection and data-leak defenses, retention policy, cost limits, human escalation, EU AI Act transparency
- **Children as audience**: COPPA / age-appropriate design codes, no profiling or targeted ads

## Project-specific
- Any project-specific goals or considerations that are beyond the scope of this doc.

---

## Detailed Checklist

### 1. Required pages
| Item | Mark | Verify |
|---|---|---|
| Home | R | — |
| Custom 404 with real 404 status (noindex optional, no canonical) | R | `curl -sI https://site/nope` → `404` |
| `/privacy-policy` | R | Footer link on every page |
| `/terms` | Rec (R if transactions/accounts/UGC) | Footer link |
| `/accessibility`: standard + level, known issues, feedback contact, date | R | Footer link |
| HTML sitemap page linking every indexable page | Rec | Link checker |
| Contact / About | Rec | — |
| Imprint | C: business targeting DE/AT/CH | — |
| Cookie policy | C: non-essential cookies | — |
| 410, 500, 503 (`Retry-After`) pages | C: dynamic hosting | — |

### 2. Root and `/.well-known/` files
| File | Mark | Notes |
|---|---|---|
| `robots.txt` | R | Never `Disallow: /` on production; `Sitemap:` line; explicit AI-crawler rules |
| `sitemap.xml` | R | Only indexable, canonical, 200 URLs; accurate `lastmod`; index file if >50,000 URLs/50 MB |
| `/.well-known/security.txt` | R | `Contact:` + `Expires:` (<1 year) required; add `Canonical:`, `Preferred-Languages:`; renew yearly |
| `favicon.ico` | R | Real ICO, 32×32 (+16×16 optional) |
| `manifest.webmanifest` | R | `application/manifest+json` |
| `_headers` / `_redirects` | C: Cloudflare Pages / Netlify | `_headers` doesn't apply to Functions responses; check rule limits |
| Feeds | C: content stream | Autodiscovery `<link rel="alternate">` |
| `/.well-known/gpc.json` | C: you honor GPC | `{"gpc": true, "lastUpdate": "YYYY-MM-DD"}` |
| `apple-app-site-association`, `assetlinks.json` | C: native apps | — |
| `ads.txt` | C: programmatic ads | — |
| `llms.txt` | C: docs consumed by coding agents | Not an SEO/AI-visibility lever |

### 3. Icons and manifest
| Item | Mark | Notes |
|---|---|---|
| `favicon.svg` with embedded `prefers-color-scheme: dark` | R | `<link rel="icon" href="/favicon.svg" type="image/svg+xml">` |
| `<link rel="icon" href="/favicon.ico" sizes="32x32">` | R | — |
| `apple-touch-icon.png` 180×180, opaque, padded | R | — |
| `icon-192.png`, `icon-512.png` | R | `"purpose": "any"` |
| `icon-mask.png` 512×512 `"purpose": "maskable"`, 409 px safe circle | C: Android installs | maskable.app |
| `name`, `short_name`, `icons`, `start_url` | R | DevTools → Application → Manifest |
| `id`, `scope`, `display`, `background_color`, `theme_color`, `lang`, `dir`, `description` | Rec | — |
| `screenshots`, `shortcuts`, service worker, offline page | C: installable app | — |

### 4. Every page's `<head>`
| Item | Mark | Notes |
|---|---|---|
| `<!doctype html>`; `<html lang dir>` | R | — |
| `<meta charset="utf-8">` first (first 1024 bytes) | R | — |
| `<meta name="viewport" content="width=device-width, initial-scale=1">` | R | Never `user-scalable=no`/`maximum-scale=1` |
| Unique `<title>` (~50–60 chars) and meta description (~150–160) | R | — |
| Exactly one: absolute self-canonical **or** `noindex` | R | Never both |
| `theme-color` (+ dark `media` variant); `color-scheme` | Rec | — |
| Icon, apple-touch-icon, manifest links | R | — |
| `hreflang` incl. `x-default` | C: multiple languages | Reciprocal, absolute |
| `preload` LCP image/critical font; `preconnect` only to early origins | Rec | — |
| Speculation Rules prefetch/prerender | Rec | Exclude logout/cart URLs |
| One `<h1>` per page | Rec | — |
| Avoid `meta keywords`, `X-UA-Compatible`, `rel="shortcut icon"`, `msapplication-*` | — | Obsolete |

### 5. Share / social tags
| Tag | Mark | Notes |
|---|---|---|
| `og:type`, `og:site_name`, `og:locale`, `og:title`, `og:description`, `og:url` | R | `og:url` = canonical |
| `og:image` (absolute HTTPS) + `og:image:alt` | R | 1200×630; JPEG/PNG; <300 KB ideal, ≤5 MB |
| `og:image:width`, `og:image:height`, `og:image:type` | Rec | — |
| `twitter:card` = `summary_large_image`; `twitter:image:alt` | R / Rec | — |
| `twitter:site` | C: X account | — |
| `og:locale:alternate` | C: multiple languages | — |
| `article:*`; `fediverse:creator`; `rel="me"` | C | — |
| Preview tests | R | Facebook Sharing Debugger, LinkedIn Post Inspector, manual sends |

### 6. Structured data (JSON-LD)
| Type | Mark | Notes |
|---|---|---|
| `WebSite` (`name`, `alternateName`, `url`) on home | R | No `SearchAction` needed |
| `Organization` (`logo`, `sameAs`) | Rec | — |
| `BreadcrumbList` | Rec: deep sites | — |
| `Article`/`BlogPosting`, `LocalBusiness`, `Product`, `Event`, `VideoObject` | C | — |
| Validate | R | Rich Results Test + Schema Markup Validator |

### 7. HTTP headers (pages, 404 and assets)
| Header | Mark | Value |
|---|---|---|
| `Content-Security-Policy` | R | `default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests` |
| `Strict-Transport-Security` | R | Ramp 300 → 86400 → 31536000; then `max-age=63072000; includeSubDomains; preload` |
| `X-Content-Type-Options` | R | `nosniff` |
| `Referrer-Policy` | R | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | R | `camera=(), microphone=(), geolocation=(), payment=(), usb=()` |
| `Cross-Origin-Opener-Policy` | Rec | `same-origin` |
| `Cross-Origin-Resource-Policy` | Rec | `same-origin` (`cross-origin` for embeddable assets) |
| `X-Frame-Options` | Rec | `DENY` |
| `Reporting-Endpoints` + CSP `report-to` | Rec | Needs a collector |
| `Cross-Origin-Embedder-Policy` | C: cross-origin isolation | `require-corp` |
| `X-XSS-Protection` | Omit (or `0`) | — |
| No version-leaking `Server`/`X-Powered-By`; no `Set-Cookie` | R | `curl -sI` |
| Verify | R | MDN HTTP Observatory (A+), on pages **and** the 404\[44\] |

### 8. Caching and cache busting
| Item | Mark | Value |
|---|---|---|
| Hashed assets (`name.[hash].ext`) | R | `public, max-age=31536000, immutable` |
| HTML | R | `public, max-age=0, must-revalidate` |
| Stable-name root files | R | `max-age=86400` or less; `?v=2` on share image when changed |
| ETag/Last-Modified; correct `Vary: Accept-Encoding` | Rec | — |
| bfcache eligible (no `unload`, no `no-store` on HTML) | Rec | DevTools → Back/forward cache |

### 9. Redirects and URL policy
| Item | Mark | Notes |
|---|---|---|
| `http` → `https` same host, then www → apex | R | Preload-safe order |
| Trailing-slash policy matches build output; one 301/308 | R | Never both forms 200 |
| Legacy URL map, 301s kept indefinitely | C: replacing a site | — |
| Platform hostname 301s to custom domain or is noindexed | R | `curl -sI https://project.pages.dev` |
| No chains >1 hop; no internal links to redirects | Rec | lychee, Screaming Frog |

### 10. DNS and email authentication
| Record | Mark | Value |
|---|---|---|
| Apex A/AAAA (or flattened CNAME) and `www` | R | IPv6 reachable |
| `CAA` | R | `0 issue "letsencrypt.org"` (+ host's CA); `0 issuewild ";"`; `0 iodef "mailto:…"` |
| DNSSEC | R | dnsviz.net |
| No-mail: null MX | R | `MX 0 .` (RFC 7505) |
| No-mail: SPF | R | `v=spf1 -all` |
| No-mail: DMARC | R | `v=DMARC1; p=reject; sp=reject; np=reject; adkim=s; aspf=s;` (`rua=` optional) |
| Wildcard DKIM revocation | Rec | `*._domainkey` TXT `v=DKIM1; p=` |
| Sending domain: SPF, DKIM 2048-bit, aligned DMARC ramp (`t=y` to test) | C: sends mail | Google/Yahoo/Microsoft bulk rules, one-click unsubscribe |
| MTA-STS, TLS-RPT, BIMI | C: mail domains | — |
| No dangling CNAMEs | R | Quarterly review |

### 11. Build / production optimizations
| Item | Mark | Notes |
|---|---|---|
| Brotli (precompressed) + zstd + gzip fallback | R | `curl -sI -H 'Accept-Encoding: br'` |
| Minify, tree-shake, code-split, remove unused CSS | R | — |
| Scripts `defer`/`type="module"`; no render-blocking third parties | R | — |
| AVIF/WebP with JPEG/PNG fallback via `<picture>`; JPEG XL optional | R | — |
| `srcset` + `sizes`; `width`/`height` on images, video, iframes | R | Prevents CLS |
| LCP image eager + `fetchpriority="high"`; others `loading="lazy" decoding="async"` | R | — |
| SVGO; sanitize user SVG | R | — |
| SVG sprite of `<symbol>`s generated from JSON/YAML; same-origin `<use href="/sprite.[hash].svg#id">` | Rec | External `<use>` fails cross-origin; `viewBox` per symbol; decorative icons `aria-hidden="true"` |
| Self-hosted WOFF2, subset (pyftsubset/glyphhanger) + `unicode-range`, `font-display: swap`, preload 1–2 files | R | — |
| Fallback metric overrides (`size-adjust`, `ascent-override`) | Rec | — |
| Media queries: reduced motion, color scheme, contrast, `forced-colors`, reduced transparency, `print`, `hover`/`pointer` | R | — |
| Logical properties, container queries, `clamp()`, `dvh`/`svh`, safe-area insets, `@supports` | Rec | Per support policy |
| Video: `poster`, `preload="none"`, `<track>` captions | C: video | — |
| Lighthouse CI budgets | Rec | — |

### 12. Accessibility checks
| Check | Mark | Tool |
|---|---|---|
| Skip link; landmarks; logical headings | R | Keyboard, axe |
| Visible focus, not obscured (2.4.11); no keyboard traps | R | Keyboard |
| Targets ≥24×24 CSS px (2.5.8) | R | Manual |
| Dragging alternative (2.5.7) | C: drag UI | Manual |
| Accessible authentication (3.3.8) | C: login | Manual |
| Redundant entry (3.3.7); consistent help (3.2.6) | R | Manual |
| Labels, error identification and suggestions | R | axe, screen reader |
| Alt text; captions/transcripts | R / C: media | WAVE |
| Contrast ≥4.5:1 text, ≥3:1 large text/UI | R | axe |
| Reflow at 320 CSS px; 200% text; 400% zoom | R | Browser |
| `lang` on page and passages; accessible names | R | axe |
| Automated CI scan | R | axe-core, Pa11y, Lighthouse |
| Screen readers: NVDA, VoiceOver (macOS/iOS), TalkBack | R | Manual |

### 13. Privacy and consent checks
| Check | Mark | Notes |
|---|---|---|
| No cookies/non-essential storage → no banner | R (this setup) | DevTools; `curl -sI` |
| Host injections off (Cloudflare Email Obfuscation, Rocket Loader, Web Analytics auto-inject, Zaraz, bot cookies; Netlify snippets) | R | View-source for `cdn-cgi` |
| Cookieless analytics (Plausible, Fathom, Umami, GoatCounter, Cloudflare Web Analytics) or consent-gated | R | — |
| Consent banner with equal "Reject all"; Consent Mode v2 for Google tags | C: non-essential trackers | — |
| Honor `Sec-GPC: 1` | C: US covered states | — |
| No third-party fonts/embeds before consent | R (EU) | — |
| DPAs, retention schedule, DSAR process | C: personal data | — |

### 14. Pre-launch
| Check | Mark |
|---|---|
| Staging behind auth + `X-Robots-Tag: noindex` | R |
| Content freeze; proofread; legal approval | R |
| Redirect map tested | C: replacing a site |
| DNS TTLs lowered to 300 s 24–48 h ahead | C: DNS change |
| TLS for apex + www; auto-renewal confirmed | R |
| Nu HTML Checker, lychee, axe, Lighthouse, device and AT matrix | R |
| Forms and emails tested end to end | C: forms |
| Search Console + Bing Webmaster Tools verified | R |
| Backups, rollback, launch owner, go/no-go | R |

### 15. Launch day
| Check | Mark |
|---|---|
| Remove noindex/auth; robots.txt and sitemap live | R |
| Verify redirects, canonical, 404 status, headers, HTTPS, no cookies | R |
| Platform hostname redirected or noindexed | R |
| Submit sitemaps; IndexNow | R / Rec |
| Share previews checked; monitoring on | R |
| Update listings; announce | C |

### 16. Post-launch (first 4–8 weeks)
| Check | Mark |
|---|---|
| Daily errors, 404s, uptime; weekly index coverage, CWV, analytics | R |
| Ramp HSTS; submit to hstspreload.org when ready | Rec |
| Retrospective; decommission old site (keep redirects) | Rec / C |

### 17. Recurring maintenance
| Cadence | Task |
|---|---|
| Continuous | Dependabot/Renovate; uptime, cert and domain alerts; CSP reports |
| Monthly | Dependency/CMS updates; link check; 404 and analytics review |
| Quarterly | Accessibility spot audit; performance vs budgets; DNS review; third-party inventory; restore test; AI-crawler policy |
| Yearly | `security.txt` renewal; legal pages and accessibility statement; full WCAG audit; content audit; access review |
| On change | Re-audit privacy policy after vendor changes; re-test share previews after meta changes |

---

## Future / On the Radar
- **`Content-Signal` / IETF aipref:** wait for an RFC and crawler commitments.
- **RSL, TDMRep, pay-per-crawl, Web Bot Auth:** watch if licensing content to AI is a goal.
- **WCAG 3.0:** Working Draft; review yearly.
- **EN 301 549 v4 (WCAG 2.2):** watch for EU Official Journal citation.
- **EU Digital Omnibus:** under negotiation; don't change consent practice yet.\[45\]
- **JPEG XL:** make it the first `<picture>` source once Baseline.
- **Compression dictionaries:** Chromium-only; revisit when Baseline.
- **Feeds and `hreflang`:** add with a content stream or second language.
- **Agent discovery (MCP `/.well-known/`, NLWeb, WebMCP, `agents.json`):** no settled standard.
- **Certificate lifetimes:** 100 days from March 15, 2027; 47 days from March 15, 2029.\[46\]

## Deliberately Skipped
- `humans.txt`: no consumer.
- `browserconfig.xml` / `msapplication-*`: Windows tiles obsolete.
- Safari `mask-icon`: regular favicon used since Safari 12.\[32\]
- `meta keywords`, `X-UA-Compatible`, `crossdomain.xml`: ignored or Flash-era.
- `X-XSS-Protection: 1`: harmful.\[47\]
- Sitemap ping endpoints: deprecated by Google in 2023.
- Accessibility overlays: don't deliver conformance.
- FAQ/HowTo markup for rich results: retired.\[48\]

## Open questions
1. **Apex or www?** Apex is cleaner; www is simpler on CDNs without CNAME flattening.
2. **Trailing slash?** Match your SSG's output.
3. **AI crawlers:**
   - Allow search and user-fetch bots (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot)?
   - Block training bots (GPTBot, ClaudeBot, CCBot, Google-Extended, Applebot-Extended, Meta-ExternalAgent, Bytespider)?
4. **Analytics:** cookieless (no banner) or GA4 with consent?
5. **Browser support:** Baseline Widely available (30 months after Newly available) plus exceptions, or browserslist?\[49\]
6. **Installable PWA?** This decides the maskable icon, screenshots and service worker.
7. **Jurisdictions:** EU/UK/DACH, US GPC states, or public sector?
8. **HSTS preload:** are all subdomains HTTPS forever?
9. **DMARC `rua`:** do you want spoofing visibility at the cost of an aggregator account?

## Caveats
- The header values are a static-site baseline. Any inline script or third-party embed requires CSP changes. Deploy it as Report-Only first.
