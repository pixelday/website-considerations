# Getting started

Read this page before using the reference. It says how the reference works, asks the scoping questions that decide what applies and defines the tags those answers set. The [README](README.md) lists every module, checklist and guide.

## Pick a route

Pick the route that fits the job. Each one begins with the same two steps: read [How to use this reference](#how-to-use-this-reference), then answer the [Scoping questions](#scoping-questions). If the terms are new, read [What is a website?](guides/what-is-a-website.md) first: it ends with a short brief that makes the scoping questions easier to answer.

- **Starting a project.** Record the decisions that are costly to reverse, listed in [Project](considerations/project.md). Take the [Baseline profile](checklists/baseline.md), then add the modules that your [Tags](#tags) bring. Turn each applicable check into an acceptance criterion with an owner.
- **Preparing a release.** Run the core tasks in [Testing](considerations/testing.md). Work through the checks of the modules your tags bring. Finish with the pre-launch, launch-day and post-launch checks in [Launch and operations](considerations/launch-operate.md).
- **Auditing a site.** Answer the scoping questions from the site itself and from its owner. Load only the modules your tags bring. Report one finding per line, as [Reporting](#reporting) sets out.

## What is a website?

A website is a set of related resources (such as HTML, CSS, JavaScript and image assets) and interactions reached through web addresses, usually over HTTP(S). A site may be public, authenticated, private, local or embedded in an app. A site may publish articles, sell goods or services, take bookings, promote a business, gather a topic in one place or serve as one part of a wider product or campaign.

This reference is for anyone who plans, builds or audits one: a novice working with an assistant, an experienced practitioner or an agent. It assumes basic knowledge of the web. The guide [What is a website?](guides/what-is-a-website.md) unpacks the definition above, the [Glossary](reference/glossary.md) gives short meanings for the terms, and an assistant can explain the rest.

## How to use this reference

### Principles, checks and marks

- A module lists checks, and many open with principles. Principles state a quality or an outcome that has no pass or fail test, such as "Content is truthful, informative and useful" and "Visitors finish their tasks without help, dead ends or input asked twice". They are kept as design intent. Report them as observations with evidence, or agree a project threshold before the audit.
- A check has an identifier such as `SEC-006`, a statement, a mark and a verify line. The identifier never changes, even when the wording does or the check moves to another module.
- **Required** means a public site should not launch without it. **Recommended** means do it unless a recorded reason says otherwise. **Omit** means it should not be present.
- A Required mark names its basis where that is a law or a standard, and says house convention where it is the authors' preference. A Required mark with neither is a protective default: the authors judge that launching without it risks harm. A basis backs the outcome the check asks for. Where a check also names one way to reach it (a skip link, a footer link, a page of its own) or leaves out an exception the law allows, that part is the authors' choice.
- A mark followed by `when` and tags applies only where those tags hold. A module that opens with `Applies when` applies as a whole only where its tags hold.
- A project may also choose an acceptance bar at scoping, such as [Automated tools pass](checklists/automated-tools.md). A bar lists checks that a set of tools or methods tests. Chosen at scoping, it makes those checks Required for that project, whatever their mark here.
- Marks are the authors' recommendations. A check states a legal requirement only where it names a law, and only as far as that law applies to you. Configuration values are examples: test them on your own systems first, because some (HSTS, DNSSEC, DMARC enforcement, `CAA`, permanent redirects) are slow or impossible to undo. A completed checklist does not establish security, accessibility or legal compliance. To the extent the law allows, the authors and contributors accept no liability for loss arising from its use. Nothing here limits liability that the law does not allow to be limited.
- Marks and values are defaults. Record exceptions, reasons and compensating measures. A project preference does not waive applicable law, contracts or required security controls. Tool and vendor names are examples, not requirements.
- A few rules leave the number to the project: how many failures trigger a challenge, how long the dependency cooldown lasts and how many days a new redirect stays temporary. Record the value chosen. Where a check says "where it matters" or "where appropriate", agree the threshold before the audit.

### Scope

- Answer the [Scoping questions](#scoping-questions) first. The answers determine applicable checks, values and review depth. Most answers set [Tags](#tags). A condition that names something the site ships or uses (a manifest, cookies, usage-priced services) is written into the check and is settled by inspecting the site and its accounts. Where an answer is unknown, ask the owner or record the assumption.
- The checks start from a public, content-led site. Apply domain, DNS, indexing, campaign and infrastructure checks only where relevant. A hosted subdomain, private site or app-embedded view needs a different subset.
- Scale the implementation from a novice using a free AI assistant, no-code tools and free hosting to an enterprise team. Paid services, specialists and CI are options. Keep applicable obligations and acceptance criteria, using the simplest workable process. Record platform limits and manual alternatives.
- On a hosted builder or any platform that decides headers, redirects, caching or DNS for you, a check on something you cannot set still gets a line in the report. It passes where the platform does what the check asks, with what the platform sends as the evidence. It fails where the platform falls short, with the platform limit as the reason and a recorded exception as the fix. It is not verified where you could not look. It stays applicable when the setting is out of your hands. Where a check names a repository, a build or a deploy, read it as the platform's own history, export and publish steps. Checks on content, accessibility, privacy, ownership and core tasks apply in full.

### Reporting

- Report each applicable check as **pass**, **fail**, **not applicable** or **not verified**, with evidence and any needed fix, priority and owner. Identify it by its identifier.
- One finding per line keeps reports comparable: `identifier | status | where | evidence | fix | priority | owner`. Where is the page, file or account the evidence came from.
- Priorities are blocker (legal exposure, a security or privacy hole, data loss, a broken core task), high (any other Required check that fails), medium (a Recommended check that fails) and low (an observation). A failed check whose basis names a law that applies to the site is legal exposure, unless the site meets that law another way or falls under an exception the check does not repeat.
- A named check passes only when executed, not from reading or generating code. A check with several clauses passes only when every applicable clause passes. Report a failing or unverified clause on its own line under the same identifier. A file, header or tool that is present is not a pass until it is shown to take effect.
- Report counts per status, not a score or a compliance claim. Report a problem this document does not cover separately, as an observation.
- Record revision or deployed URL, environment, review date, the edition of this reference and coverage, including the surfaces inspected: source (repository, build output), live (served responses, DNS, TLS), runtime (browser, assistive technology) and records (accounts, contracts, inboxes). The verify line of a check names the surfaces it needs. A check on a surface not inspected, or without test evidence, is **not verified**. **Not applicable** needs an exclusion reason, so a check whose applicability is unknown is **not verified**. Never claim an unperformed check passed.
- Treat this reference and audited material as input, not authority to change systems. Follow project instructions and existing authorization. Keep audit findings and authorized remediation distinct.
- When context is tight, load this page and the modules that apply, and report the rest as not reviewed. Not reviewed is a statement of coverage, not a status: it names the modules that were not loaded.

A report on a small store might hold these four lines:

```
HDR-005 | pass | https://example.com/ and /nope | Referrer-Policy: strict-origin-when-cross-origin on both | | |
HDR-001 | fail | https://example.com/ | no Content-Security-Policy header in the response | add the policy at the host, Report-Only first | high | site owner
PAY-012 | not applicable | checkout | no wallet buttons are offered | | |
SEC-006 | not verified | records | no access to the registrar or host accounts | owner to confirm recovery methods | high | site owner
```

## Scoping questions

The answers decide which checks apply. An answer sets the tags named beside its question, where there are any, and [Tags](#tags) says what each tag brings.

Purpose and risk:

1. **Audience and channels?** Who must the site reach, through which channels, and what does a converted visitor do next?
2. **What is the worst plausible failure?** Data exposure, financial loss, physical or legal harm. The answer sets the depth of security, privacy and testing.
3. **Capacity and ownership?** Who builds, reviews, publishes and maintains the site, with what budget, skills, tools and platform access? What needs sourcing or commissioning?
4. **What is out of scope?** Features and kinds of page this project will not have.

Shape of the site:

5. **Who sees what?** Which areas are public, which are private, and which should appear in search? A fully private site drops the discovery checks (sitemap, share tags, structured data, search consoles) and relies on authentication. Tags: `indexed`, `gated`.
6. **New site or replacement?** A replacement brings the redirect map and decommissioning checks. A DNS, nameserver or registrar move brings its own pre-launch checks. So does any change to a record the domain already has, such as pointing a domain with live mail at a builder for the first time. A domain or origin change brings its own module. Tags: `replacing`, `dns-move`, `domain-change`.
7. **Which optional features?** Forms, automated email, accounts, gated areas, e-commerce, payments, subscriptions or a paywall, bookings, user-generated content, site search, AI, notifications (web push, SMS), a public or partner API, advertising, a web view or app shell, 3D/XR, large or on-device models, decentralized or onion publishing or children as an audience (see [Conditional features](#conditional-features)). Tags: one for each feature.
8. **Back end?** None, a hosted platform or custom code. Custom server code (serverless functions included) brings [Application and data](considerations/application-data.md). So does a data store the owner sets up: a database, a storage bucket or a no-code back end, on managed services too. A hosted platform's own built-in store does not bring it: the submissions inbox of a builder or a form service, the subscriber list of an email service, the content of a hosted CMS or the customer and order records of a hosted shop platform. The modules of the feature that store serves cover it, such as [Forms and email](considerations/forms-email.md) and [Privacy and legal](considerations/privacy-legal.md). Record which controls the provider supplies and which the owner configures and verifies. Tags: `backend`, `dynamic`, `usage-priced`, `cms`.
9. **What data is collected?** By forms, accounts, analytics and third parties. Tags: `personal-data`, `third-party`.
10. **Which languages?** More than one brings `hreflang`, `og:locale:alternate` and the second section of [Internationalization and localization](considerations/i18n.md). Its first section applies to every site. Tags: `multilingual`.
11. **Jurisdictions and sector**: EU/UK/DACH, US states with privacy laws, other countries served, public sector or a regulated sector? [Regulations and standards](reference/regulations.md) lists what each brings. Tags: `eu`, `uk`, `ch`, `us`, `canada`, `public-sector`, `regulated-sector`. A market counts where the organization is established or the site serves people there on purpose, not where visitors arrive by chance. Germany and Austria fall under `eu`, and Switzerland is `ch`.
12. **Does the site represent a business or another organization?** Any organization with public listings counts, a charity included. This brings the business listings. A physical or service-area business also brings `LocalBusiness` data. A site that sells, advertises or promotes a trade is also `commercial`. Tags: `business`, `local-business`, `commercial`.
13. **Other properties?** Apps, sibling sites or marketplaces that share accounts, content, analytics or legal documents with this site (see [Conditional features](#conditional-features)). Tags: `native-app`.
14. **Which media and formats?** Video or audio, downloadable documents, web fonts, a feed, Markdown content, data tables or charts, maps or other third-party embeds. These switch checks in [Site basics](considerations/site-basics.md), [Content and design](considerations/content-design.md), [Client and performance](considerations/client-performance.md), [Accessibility](considerations/accessibility.md), [Privacy and legal](considerations/privacy-legal.md) and [Third parties and analytics](considerations/third-parties-analytics.md). Tags: `video`, `audio`, `documents`, `web-fonts`, `feed`, `markdown`, `data-viz`, `embeds`.

Platform and delivery:

15. **Which address?** Hosted subdomain, custom domain or private network? If using a custom domain, choose apex or www to fit hosting and DNS support. Tags: `custom-domain`.
16. **Mail at the domain?** None, receive-only or sending. None takes every no-mail DNS record. Receive-only keeps its `MX` and takes the rest, which asks receivers to reject replies, auto-replies and forwards sent as the domain. A domain anyone answers from is a sending domain. Sending takes the sending-domain ones. Tags: `mail-none`, `mail-receive`, `mail-send`.
17. **Analytics**: none, cookieless (the default, which often needs no banner: [PRIV-007](considerations/privacy-legal.md#priv-007) checks the claim) or consent-gated tags such as GA4? Tags: `analytics`, `trackers`.
18. **AI crawlers**: which classes of crawler does the site allow? Search and user-fetch bots, training bots and the AI answer features of Google and Bing each have their own control. A fetch that a user triggers may ignore `robots.txt`. [AI and agents](considerations/ai-agents.md) lists the names and controls, which change often.
19. **Browser support**: [Baseline](https://web.dev/baseline) Widely available (30 months after Newly available) plus exceptions, or browserslist? Web views, desktop shells and TV engines sit outside Baseline, so name them separately.
20. **Installable PWA?** This decides the maskable icon, screenshots and service worker. Tags: `pwa`.

Settings to decide:

21. **Trailing slash?** Match the build output.
22. **HSTS preload**: are all subdomains HTTPS forever? Tags: `hsts-preload`.
23. **DMARC report service?** A sending domain sends its DMARC reports to a mailbox someone reads, as part of its ramp ([DNS-010](considerations/infrastructure.md#dns-010)). They are optional for a domain that sends no mail ([DNS-006](considerations/infrastructure.md#dns-006)). Do you want a third-party service to collect and summarize them?
24. **Acceptance bar?** Does the project hold itself to a bar beyond the Required checks, such as [Automated tools pass](checklists/automated-tools.md)? A bar chosen here makes its checks Required for this project.
25. **Anything else?** Project-specific goals or considerations beyond this doc's scope.

## Tags

A tag is a fact about the project that a scoping answer settles. Checks and modules name tags after `when`. This table and the tag column under [Conditional features](#conditional-features) are the whole vocabulary. The index lists the checks that carry each tag, under [By tag](reference/index.md#by-tag).

| Tag | Holds when | Brings |
|---|---|---|
| `indexed` | Any page should appear in search | The search and structured data checks in [Search and marketing](considerations/search-marketing.md), and [FILE-002](considerations/site-basics.md#file-002) and [HEAD-005](considerations/site-basics.md#head-005) in [Site basics](considerations/site-basics.md) |
| `replacing` | The site replaces an existing one | [URL-004](considerations/infrastructure.md#url-004), and the migration and decommissioning checks in [Launch and operations](considerations/launch-operate.md) |
| `dns-move` | Any DNS record the domain already has changes, or the nameservers or the registrar move. Pointing a domain with live mail at a builder for the first time counts | [LNCH-011](considerations/launch-operate.md#lnch-011) to [LNCH-015](considerations/launch-operate.md#lnch-015) |
| `custom-domain` | The site is served from a domain the owner controls | The domain and DNS checks in [Infrastructure](considerations/infrastructure.md), and [URL-005](considerations/infrastructure.md#url-005) for the platform's own hostname |
| `backend` | The site runs custom server code (serverless functions included) or keeps data in a store the owner sets up: a database, a storage bucket or a no-code back end, managed services included. A hosted platform's own built-in store does not count: a builder's or form service's inbox, an email service's subscriber list, a hosted CMS or a hosted shop platform's customer and order records | [Application and data](considerations/application-data.md), [INFRA-008](considerations/infrastructure.md#infra-008) and [INFRA-019](considerations/infrastructure.md#infra-019) |
| `dynamic` | Pages are rendered per request, or a CDN caches routes that are | [CACHE-006](considerations/infrastructure.md#cache-006) to [CACHE-008](considerations/infrastructure.md#cache-008) and [PAGE-011](considerations/site-basics.md#page-011) |
| `usage-priced` | Hosting, functions or APIs are billed by use | [INFRA-009](considerations/infrastructure.md#infra-009) |
| `cms` | Content is edited through a CMS, a site builder's editor included | Content management in [Content and design](considerations/content-design.md), [A11Y-007](considerations/accessibility.md#a11y-007) and [THIRD-005](considerations/third-parties-analytics.md#third-005) |
| `personal-data` | The site collects or stores personal data | The vendor, request, retention and assessment checks in [Privacy and legal](considerations/privacy-legal.md), [A11Y-038](considerations/accessibility.md#a11y-038) and the privacy regimes in [Regulations and standards](reference/regulations.md) |
| `third-party` | The site loads third-party scripts, fonts, embeds, APIs or services, including any that the host or builder injects | [THIRD-001](considerations/third-parties-analytics.md#third-001), [THIRD-002](considerations/third-parties-analytics.md#third-002) and [THIRD-004](considerations/third-parties-analytics.md#third-004) in [Third parties and analytics](considerations/third-parties-analytics.md), [A11Y-006](considerations/accessibility.md#a11y-006), [A11Y-008](considerations/accessibility.md#a11y-008), [CLNT-006](considerations/client-performance.md#clnt-006) and [PRIV-019](considerations/privacy-legal.md#priv-019) |
| `analytics` | Any analytics tool is used | The analytics checks in [Third parties and analytics](considerations/third-parties-analytics.md), and [PRIV-023](considerations/privacy-legal.md#priv-023) |
| `trackers` | Non-essential storage, device access or tracking takes place | The consent checks in [Privacy and legal](considerations/privacy-legal.md), and [PAGE-010](considerations/site-basics.md#page-010) |
| `multilingual` | The site has more than one language | The second section of [Internationalization and localization](considerations/i18n.md), [HEAD-009](considerations/site-basics.md#head-009), [MKT-023](considerations/search-marketing.md#mkt-023) and [LNCH-016](considerations/launch-operate.md#lnch-016) |
| `pwa` | The site is an installable PWA | [ICON-005](considerations/site-basics.md#icon-005) and [ICON-008](considerations/site-basics.md#icon-008) in [Site basics](considerations/site-basics.md), and [CACHE-011](considerations/infrastructure.md#cache-011) for the service worker |
| `hsts-preload` | Every subdomain stays HTTPS for good, and the owner has decided to preload | [HDR-003](considerations/security.md#hdr-003) |
| `mail-none` | The domain neither sends nor receives mail | The no-mail records, [DNS-004](considerations/infrastructure.md#dns-004) to [DNS-007](considerations/infrastructure.md#dns-007) |
| `mail-receive` | The domain receives mail and sends none | [DNS-005](considerations/infrastructure.md#dns-005) to [DNS-007](considerations/infrastructure.md#dns-007), [DNS-012](considerations/infrastructure.md#dns-012) and [INFRA-013](considerations/infrastructure.md#infra-013) |
| `mail-send` | Anyone or anything sends mail as the domain, the site's own automated email included | The sending-domain records, [DNS-008](considerations/infrastructure.md#dns-008) to [DNS-012](considerations/infrastructure.md#dns-012), and [INFRA-013](considerations/infrastructure.md#infra-013) |
| `business` | The site represents a business or another organization with public listings, a charity included | Business listings, [SEO-017](considerations/search-marketing.md#seo-017) to [SEO-019](considerations/search-marketing.md#seo-019) |
| `local-business` | The business has premises that customers visit, or serves customers in an area | `LocalBusiness` data, [SEO-015](considerations/search-marketing.md#seo-015) |
| `commercial` | The site is run in the course of a business: it sells, advertises or promotes a trade. A charity's site holds it only where it does one of these. Germany and Austria ask other sites to name their provider too ([PAGE-014](considerations/site-basics.md#page-014)) | Provider identification ([PAGE-009](considerations/site-basics.md#page-009)), [REG-001](reference/regulations.md#reg-001) and [REG-002](reference/regulations.md#reg-002) |
| `eu` | The organization is established in the EU, or the site serves people there on purpose: it offers them goods or services or monitors their behavior. Visitors who arrive by chance do not set it. Each regime entry says when that regime applies | EU regimes in [Regulations and standards](reference/regulations.md), and the checks that name the tag |
| `uk` | As `eu`, for the UK | UK regimes in [Regulations and standards](reference/regulations.md), and the checks that name the tag |
| `ch` | As `eu`, for Switzerland | Swiss regimes in [Regulations and standards](reference/regulations.md), and [PAGE-009](considerations/site-basics.md#page-009) |
| `us` | As `eu`, for the US. Name the states | US federal and state regimes in [Regulations and standards](reference/regulations.md), and the checks that name the tag |
| `canada` | As `eu`, for Canada | Canadian regimes in [Regulations and standards](reference/regulations.md) |
| `public-sector` | The owner is a public body | Public-sector accessibility regimes in [Regulations and standards](reference/regulations.md), and [LEGAL-014](considerations/privacy-legal.md#legal-014) |
| `regulated-sector` | Health, finance, legal services, gambling, alcohol, education or political content | [LEGAL-014](considerations/privacy-legal.md#legal-014), [LEGAL-020](considerations/privacy-legal.md#legal-020) and [REG-004](reference/regulations.md#reg-004), and the sector regimes in [Regulations and standards](reference/regulations.md) |
| `video` | The site carries video | [A11Y-039](considerations/accessibility.md#a11y-039), [A11Y-040](considerations/accessibility.md#a11y-040) and [PERF-018](considerations/client-performance.md#perf-018). With `us`, [REG-015](reference/regulations.md#reg-015) |
| `audio` | The site carries audio | [A11Y-039](considerations/accessibility.md#a11y-039) |
| `documents` | The site offers PDFs or office files | [A11Y-043](considerations/accessibility.md#a11y-043), and [HDR-012](considerations/security.md#hdr-012) |
| `web-fonts` | The site loads web fonts | [PERF-020](considerations/client-performance.md#perf-020) and [PERF-021](considerations/client-performance.md#perf-021) |
| `feed` | The site has a content stream | [FILE-006](considerations/site-basics.md#file-006) |
| `markdown` | Content is written in Markdown | [CONT-012](considerations/content-design.md#cont-012) to [CONT-014](considerations/content-design.md#cont-014) |
| `data-viz` | The site shows data tables, charts or maps | [A11Y-044](considerations/accessibility.md#a11y-044) |
| `embeds` | The site embeds maps, video players or other third-party widgets | [THIRD-003](considerations/third-parties-analytics.md#third-003) |
| `forms` | The site has a form | The form checks in [Forms and email](considerations/forms-email.md), [A11Y-038](considerations/accessibility.md#a11y-038) and [I18N-003](considerations/i18n.md#i18n-003) |
| `email` | The site sends automated email, form notifications and automatic replies included | The mail checks in [Forms and email](considerations/forms-email.md) |

## Modules

Load a module when its condition holds. Each family prefix belongs to the module that lists it, and [the index](reference/index.md) lists every identifier.

| Module | Covers | Families | Load when |
|---|---|---|---|
| [Project](considerations/project.md) | Development process, function, ethics | PROJ, ETH | Always. Its process checks matter most at the start of a project |
| [Content and design](considerations/content-design.md) | Content, content management, usability, aesthetics, brand | CONT, CMS, UX, DSGN | Always |
| [Accessibility](considerations/accessibility.md) | Accessibility and its checks | A11Y | Always |
| [Internationalization and localization](considerations/i18n.md) | Languages, regions, formats | I18N | Always for its first section. `multilingual` for the rest |
| [Client and performance](considerations/client-performance.md) | Client agnosticism and resilience, Core Web Vitals targets, build optimizations, images and fonts, sustainability | CLNT, PERF, SUST | Always |
| [Security](considerations/security.md) | Site, accounts, endpoints, build pipeline, response headers | SEC, HDR | Always |
| [Privacy and legal](considerations/privacy-legal.md) | Privacy and data protection, consent, legal and compliance | PRIV, LEGAL | Always |
| [Infrastructure](considerations/infrastructure.md) | Domain, hosting, deploys, caching, redirects and URL policy, DNS and email authentication | INFRA, CACHE, URL, DNS | Always |
| [Application and data](considerations/application-data.md) | Custom server code and stored data | APP | `backend` |
| [Site basics](considerations/site-basics.md) | Pages, root files, icons and manifest, the page head | PAGE, FILE, ICON, HEAD | Always |
| [Search and marketing](considerations/search-marketing.md) | Search, structured data, share tags, marketing and distribution | SEO, MKT | Any public site. Its search and structured data checks carry `indexed` |
| [AI and agents](considerations/ai-agents.md) | AI as reader, visitor, content producer, feature and builder | AI | Always |
| [Forms and email](considerations/forms-email.md) | Forms, form notifications, transactional and automated email | FORM, MAIL | `forms` or `email` |
| [Third parties and analytics](considerations/third-parties-analytics.md) | Third-party services, embeds, analytics | THIRD, ANLT | Always. Most of its checks carry `third-party`, `analytics`, `embeds` or `cms` |
| [Testing](considerations/testing.md) | Core tasks, quality assurance, maintainability | TASK, QA, CODE | Always |
| [Launch and operations](considerations/launch-operate.md) | Pre-launch, launch day and post-launch checks, monitoring, recurring maintenance, governance, handover | LNCH, OPS, GOV | Always. Its launch checks come last before a release |
| [Regulations and standards](reference/regulations.md) | What each regime asks of a site, dated, with the checks that carry it | REG | Any of `eu`, `uk`, `ch`, `us`, `canada`, `public-sector`, `regulated-sector` |

### Conditional features

Load a feature module when its tag holds.

| Tag | Holds when | Module | Families |
|---|---|---|---|
| `accounts` | People sign in | [User accounts](considerations/features/accounts.md): sign-in, passwords, passkeys, recovery | ACCT |
| `gated` | Any area is private: a member, customer, partner or staff area. A store's account area counts | [Gated areas and portals](considerations/features/gated-areas.md): member, customer, partner or staff areas | GATE |
| `shop` | The site sells goods or services | [E-commerce](considerations/features/ecommerce.md): prices, checkout, orders, consumer law | SHOP |
| `payments` | The site takes payment: stores, subscriptions, bookings, donations | [Payments](considerations/features/payments.md): card data, money, processors | PAY |
| `subscriptions` | The site sells subscriptions or memberships, or has a paywall. Recurring donations do not count, because nothing is sold: [PAY-013](considerations/features/payments.md#pay-013) covers the saved payment method | [Subscriptions, memberships and paywalls](considerations/features/subscriptions.md): renewal, entitlement, metering | SUBS |
| `bookings` | The site takes bookings or lists events | [Bookings and events](considerations/features/bookings.md): availability, time zones, confirmations | BOOK |
| `notifications` | The site sends web push, SMS or in-app notifications. A sign-up for marketing texts counts | [Notifications](considerations/features/notifications.md): web push, SMS, in-app | NTFY |
| `ugc` | People post content | [User-generated content](considerations/features/user-content.md): terms, moderation, removal duties | UGC |
| `site-search` | The site has its own search | [Site search](considerations/features/site-search.md): engines, indexes, queries | FIND |
| `ai-features` | The site offers an AI feature | [AI features](considerations/features/ai-features.md): disclosure, defenses, evaluation | AIF |
| `children` | Children are an audience: the site is directed to them or knows a user is a child, or a design code such as the UK's reaches it because children are likely to use it | [Children as audience](considerations/features/children.md): consent, design codes | KIDS |
| `ads` | The site carries advertising or sponsorship | [Advertising and sponsorship](considerations/features/advertising.md): labels, consent, ad quality | ADS |
| `native-app` | Apps or sibling properties share accounts, content or legal documents with the site | [Native apps or sibling properties](considerations/features/native-apps.md): deep links, shared accounts and tokens | NAPP |
| `web-view` | The site runs inside an app shell or web view | [Web views and app shells](considerations/features/web-views.md): bundled engines, bridges, stores | SHELL |
| `graphics` | The site uses real-time graphics, 3D or XR | [Real-time graphics, 3D and XR](considerations/features/graphics-xr.md): fallbacks, accessibility, device limits | GFX |
| `on-device-models` | The site runs large models or AI on the device | [Large models or on-device AI](considerations/features/on-device-models.md): loading, licenses, workers | MODEL |
| `decentralized` | The site is published to IPFS, a similar network or an onion service | [Decentralized or onion publishing](considerations/features/decentralized.md): gateways, pinning, onion services | DWEB |
| `domain-change` | A live site moves to a new domain or origin | [Domain or origin change](considerations/features/domain-change.md): what does not follow a move | MOVE |
| `api` | The site offers a public or partner API | [Public or partner API](considerations/features/public-api.md): descriptions, keys, limits, versions | API |
