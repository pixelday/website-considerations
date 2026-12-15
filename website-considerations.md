# Website considerations

> This is the full edition: the front page, Getting started and every module in one file, built by `tools/check.py`. Do not edit it. It is longer than 100,000 characters, so a tool that reads in windows of that size will not see all of it in one read. Such a tool should load Getting started and the modules it needs instead.

This is a general reference for planning, building and auditing websites on any tech stack. The [scoping questions](#scoping-questions) determine what applies. Add project-specific considerations and turn applicable items into acceptance criteria. No finite checklist covers every project. Laws, standards, browser support and service policies change. Verify applicable versions and deadlines against authoritative sources at project start and before release, recording the source and review date.

**Notice**: This reference is general information, published free and as is under the [MIT License](LICENSE). It is not legal, security, accessibility or compliance advice, and it does not replace a qualified professional where you operate.

This reference is drafted and maintained with AI assistance. Its maintainer approves every change before it is published. Its dated and legal claims were checked against primary sources when this edition was made, and they cite those sources.

Edition `2026-12`. website-considerations.md holds everything but the evidence pages in one file.

**[Getting started](#getting-started)** explains how the reference works, asks the scoping questions and defines the tags their answers set. Read it first.

## Considerations

Each module lists checks, each with an identifier, a mark and a way to verify it. Many open with principles.

- [Project](#project): development process, function, ethics
- [Content and design](#content-and-design): content, content management, usability, aesthetics, brand
- [Accessibility](#accessibility): accessibility and its checks
- [Internationalization and localization](#internationalization-and-localization): languages, regions, formats
- [Client and performance](#client-and-performance): client agnosticism and resilience, Core Web Vitals targets, build optimizations, images and fonts, sustainability
- [Security](#security): site, accounts, endpoints, build pipeline, response headers
- [Privacy and legal](#privacy-and-legal): privacy and data protection, consent, legal and compliance
- [Infrastructure](#infrastructure): domain, hosting, deploys, caching, redirects and URL policy, DNS and email authentication
- [Application and data](#application-and-data): custom server code and stored data
- [Site basics](#site-basics): pages, root files, icons and manifest, the page head
- [Search and marketing](#search-and-marketing): search, structured data, share tags, marketing and distribution
- [AI and agents](#ai-and-agents): AI as reader, visitor, content producer, feature and builder
- [Forms and email](#forms-and-email): forms, form notifications, transactional and automated email
- [Third parties and analytics](#third-parties-and-analytics): third-party services, embeds, analytics
- [Testing](#testing): core tasks, quality assurance, maintainability
- [Launch and operations](#launch-and-operations): pre-launch, launch day and post-launch checks, monitoring, recurring maintenance, governance, handover

### Feature modules

Load a feature module when the site has that feature.

- [User accounts](#user-accounts): sign-in, passwords, passkeys, recovery
- [Gated areas and portals](#gated-areas-and-portals): member, customer, partner or staff areas
- [E-commerce](#e-commerce): prices, checkout, orders, consumer law
- [Payments](#payments): card data, money, processors
- [Subscriptions, memberships and paywalls](#subscriptions-memberships-and-paywalls): renewal, entitlement, metering
- [Bookings and events](#bookings-and-events): availability, time zones, confirmations
- [Notifications](#notifications): web push, SMS, in-app
- [User-generated content](#user-generated-content): terms, moderation, removal duties
- [Site search](#site-search): engines, indexes, queries
- [AI features](#ai-features): disclosure, defenses, evaluation
- [Children as audience](#children-as-audience): consent, design codes
- [Advertising and sponsorship](#advertising-and-sponsorship): labels, consent, ad quality
- [Native apps or sibling properties](#native-apps-or-sibling-properties): deep links, shared accounts and tokens
- [Web views and app shells](#web-views-and-app-shells): bundled engines, bridges, stores
- [Real-time graphics, 3D and XR](#real-time-graphics-3d-and-xr): fallbacks, accessibility, device limits
- [Large models or on-device AI](#large-models-or-on-device-ai): loading, licenses, workers
- [Decentralized or onion publishing](#decentralized-or-onion-publishing): gateways, pinning, onion services
- [Domain or origin change](#domain-or-origin-change): what does not follow a move
- [Public or partner API](#public-or-partner-api): descriptions, keys, limits, versions

## Checklists

- [Baseline profile](#baseline-profile): the floor for any public site, and what is strongly recommended beyond it
- [Profiles](#profiles): the checks to take first for common kinds of site
- [Automated tools pass](#automated-tools-pass): an acceptance bar that makes the checks five free tools test Required for a project that chooses it

## Guides

- [What is a website?](#what-is-a-website-a-primer): the definition unpacked, and a brief to write before scoping
- [Worked examples](#worked-examples): three projects scoped from start to finish
- [Editor's notes](#editors-notes): opinion, marked as such, on delight, connection, Easter eggs and universal design

## Reference

- [Regulations and standards](#regulations-and-standards): what each regime asks of a site, dated, with the checks that carry it
- [Radar and skipped](#radar-and-skipped): standards still forming, and advice this reference leaves out on purpose
- [Glossary](#glossary): short meanings for the terms and short names used here
- [Sources](#sources): the bibliography
- Evidence: the sources that back each check, beyond the links in the checks themselves, for the [topic modules, part 1](reference/evidence-topics-1.md), [part 2](reference/evidence-topics-2.md) and the [feature modules](reference/evidence-features.md)
- [Index of checks](reference/index.md): every identifier, by family, by tag and by module
- [Contributing](CONTRIBUTING.md): house style and how to propose a change
- [Changelog](CHANGELOG.md): what changed in each edition


## Getting started

Read this page before using the reference. It says how the reference works, asks the scoping questions that decide what applies and defines the tags those answers set. The [README](#website-considerations) lists every module, checklist and guide.

### Pick a route

Pick the route that fits the job. Each one begins with the same two steps: read [How to use this reference](#how-to-use-this-reference), then answer the [Scoping questions](#scoping-questions). If the terms are new, read [What is a website?](#what-is-a-website-a-primer) first: it ends with a short brief that makes the scoping questions easier to answer.

- **Starting a project.** Record the decisions that are costly to reverse, listed in [Project](#project). Take the [Baseline profile](#baseline-profile), then add the modules that your [Tags](#tags) bring. Turn each applicable check into an acceptance criterion with an owner.
- **Preparing a release.** Run the core tasks in [Testing](#testing). Work through the checks of the modules your tags bring. Finish with the pre-launch, launch-day and post-launch checks in [Launch and operations](#launch-and-operations).
- **Auditing a site.** Answer the scoping questions from the site itself and from its owner. Load only the modules your tags bring. Report one finding per line, as [Reporting](#reporting) sets out.

### What is a website?

A website is a set of related resources (such as HTML, CSS, JavaScript and image assets) and interactions reached through web addresses, usually over HTTP(S). A site may be public, authenticated, private, local or embedded in an app. A site may publish articles, sell goods or services, take bookings, promote a business, gather a topic in one place or serve as one part of a wider product or campaign.

This reference is for anyone who plans, builds or audits one: a novice working with an assistant, an experienced practitioner or an agent. It assumes basic knowledge of the web. The guide [What is a website?](#what-is-a-website-a-primer) unpacks the definition above, the [Glossary](#glossary) gives short meanings for the terms, and an assistant can explain the rest.

### How to use this reference

#### Principles, checks and marks

- A module lists checks, and many open with principles. Principles state a quality or an outcome that has no pass or fail test, such as "Content is truthful, informative and useful" and "Visitors finish their tasks without help, dead ends or input asked twice". They are kept as design intent. Report them as observations with evidence, or agree a project threshold before the audit.
- A check has an identifier such as `SEC-006`, a statement, a mark and a verify line. The identifier never changes, even when the wording does or the check moves to another module.
- **Required** means a public site should not launch without it. **Recommended** means do it unless a recorded reason says otherwise. **Omit** means it should not be present.
- A Required mark names its basis where that is a law or a standard, and says house convention where it is the authors' preference. A Required mark with neither is a protective default: the authors judge that launching without it risks harm. A basis backs the outcome the check asks for. Where a check also names one way to reach it (a skip link, a footer link, a page of its own) or leaves out an exception the law allows, that part is the authors' choice.
- A mark followed by `when` and tags applies only where those tags hold. A module that opens with `Applies when` applies as a whole only where its tags hold.
- A project may also choose an acceptance bar at scoping, such as [Automated tools pass](#automated-tools-pass). A bar lists checks that a set of tools or methods tests. Chosen at scoping, it makes those checks Required for that project, whatever their mark here.
- Marks are the authors' recommendations. A check states a legal requirement only where it names a law, and only as far as that law applies to you. Configuration values are examples: test them on your own systems first, because some (HSTS, DNSSEC, DMARC enforcement, `CAA`, permanent redirects) are slow or impossible to undo. A completed checklist does not establish security, accessibility or legal compliance. To the extent the law allows, the authors and contributors accept no liability for loss arising from its use. Nothing here limits liability that the law does not allow to be limited.
- Marks and values are defaults. Record exceptions, reasons and compensating measures. A project preference does not waive applicable law, contracts or required security controls. Tool and vendor names are examples, not requirements.
- A few rules leave the number to the project: how many failures trigger a challenge, how long the dependency cooldown lasts and how many days a new redirect stays temporary. Record the value chosen. Where a check says "where it matters" or "where appropriate", agree the threshold before the audit.

#### Scope

- Answer the [Scoping questions](#scoping-questions) first. The answers determine applicable checks, values and review depth. Most answers set [Tags](#tags). A condition that names something the site ships or uses (a manifest, cookies, usage-priced services) is written into the check and is settled by inspecting the site and its accounts. Where an answer is unknown, ask the owner or record the assumption.
- The checks start from a public, content-led site. Apply domain, DNS, indexing, campaign and infrastructure checks only where relevant. A hosted subdomain, private site or app-embedded view needs a different subset.
- Scale the implementation from a novice using a free AI assistant, no-code tools and free hosting to an enterprise team. Paid services, specialists and CI are options. Keep applicable obligations and acceptance criteria, using the simplest workable process. Record platform limits and manual alternatives.
- On a hosted builder or any platform that decides headers, redirects, caching or DNS for you, a check on something you cannot set still gets a line in the report. It passes where the platform does what the check asks, with what the platform sends as the evidence. It fails where the platform falls short, with the platform limit as the reason and a recorded exception as the fix. It is not verified where you could not look. It stays applicable when the setting is out of your hands. Where a check names a repository, a build or a deploy, read it as the platform's own history, export and publish steps. Checks on content, accessibility, privacy, ownership and core tasks apply in full.

#### Reporting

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

### Scoping questions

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
8. **Back end?** None, a hosted platform or custom code. Custom server code (serverless functions included) brings [Application and data](#application-and-data). So does a data store the owner sets up: a database, a storage bucket or a no-code back end, on managed services too. A hosted platform's own built-in store does not bring it: the submissions inbox of a builder or a form service, the subscriber list of an email service, the content of a hosted CMS or the customer and order records of a hosted shop platform. The modules of the feature that store serves cover it, such as [Forms and email](#forms-and-email) and [Privacy and legal](#privacy-and-legal). Record which controls the provider supplies and which the owner configures and verifies. Tags: `backend`, `dynamic`, `usage-priced`, `cms`.
9. **What data is collected?** By forms, accounts, analytics and third parties. Tags: `personal-data`, `third-party`.
10. **Which languages?** More than one brings `hreflang`, `og:locale:alternate` and the second section of [Internationalization and localization](#internationalization-and-localization). Its first section applies to every site. Tags: `multilingual`.
11. **Jurisdictions and sector**: EU/UK/DACH, US states with privacy laws, other countries served, public sector or a regulated sector? [Regulations and standards](#regulations-and-standards) lists what each brings. Tags: `eu`, `uk`, `ch`, `us`, `canada`, `public-sector`, `regulated-sector`. A market counts where the organization is established or the site serves people there on purpose, not where visitors arrive by chance. Germany and Austria fall under `eu`, and Switzerland is `ch`.
12. **Does the site represent a business or another organization?** Any organization with public listings counts, a charity included. This brings the business listings. A physical or service-area business also brings `LocalBusiness` data. A site that sells, advertises or promotes a trade is also `commercial`. Tags: `business`, `local-business`, `commercial`.
13. **Other properties?** Apps, sibling sites or marketplaces that share accounts, content, analytics or legal documents with this site (see [Conditional features](#conditional-features)). Tags: `native-app`.
14. **Which media and formats?** Video or audio, downloadable documents, web fonts, a feed, Markdown content, data tables or charts, maps or other third-party embeds. These switch checks in [Site basics](#site-basics), [Content and design](#content-and-design), [Client and performance](#client-and-performance), [Accessibility](#accessibility), [Privacy and legal](#privacy-and-legal) and [Third parties and analytics](#third-parties-and-analytics). Tags: `video`, `audio`, `documents`, `web-fonts`, `feed`, `markdown`, `data-viz`, `embeds`.

Platform and delivery:

15. **Which address?** Hosted subdomain, custom domain or private network? If using a custom domain, choose apex or www to fit hosting and DNS support. Tags: `custom-domain`.
16. **Mail at the domain?** None, receive-only or sending. None takes every no-mail DNS record. Receive-only keeps its `MX` and takes the rest, which asks receivers to reject replies, auto-replies and forwards sent as the domain. A domain anyone answers from is a sending domain. Sending takes the sending-domain ones. Tags: `mail-none`, `mail-receive`, `mail-send`.
17. **Analytics**: none, cookieless (the default, which often needs no banner: [PRIV-007](#priv-007) checks the claim) or consent-gated tags such as GA4? Tags: `analytics`, `trackers`.
18. **AI crawlers**: which classes of crawler does the site allow? Search and user-fetch bots, training bots and the AI answer features of Google and Bing each have their own control. A fetch that a user triggers may ignore `robots.txt`. [AI and agents](#ai-and-agents) lists the names and controls, which change often.
19. **Browser support**: [Baseline](https://web.dev/baseline) Widely available (30 months after Newly available) plus exceptions, or browserslist? Web views, desktop shells and TV engines sit outside Baseline, so name them separately.
20. **Installable PWA?** This decides the maskable icon, screenshots and service worker. Tags: `pwa`.

Settings to decide:

21. **Trailing slash?** Match the build output.
22. **HSTS preload**: are all subdomains HTTPS forever? Tags: `hsts-preload`.
23. **DMARC report service?** A sending domain sends its DMARC reports to a mailbox someone reads, as part of its ramp ([DNS-010](#dns-010)). They are optional for a domain that sends no mail ([DNS-006](#dns-006)). Do you want a third-party service to collect and summarize them?
24. **Acceptance bar?** Does the project hold itself to a bar beyond the Required checks, such as [Automated tools pass](#automated-tools-pass)? A bar chosen here makes its checks Required for this project.
25. **Anything else?** Project-specific goals or considerations beyond this doc's scope.

### Tags

A tag is a fact about the project that a scoping answer settles. Checks and modules name tags after `when`. This table and the tag column under [Conditional features](#conditional-features) are the whole vocabulary. The index lists the checks that carry each tag, under [By tag](reference/index.md#by-tag).

| Tag | Holds when | Brings |
|---|---|---|
| `indexed` | Any page should appear in search | The search and structured data checks in [Search and marketing](#search-and-marketing), and [FILE-002](#file-002) and [HEAD-005](#head-005) in [Site basics](#site-basics) |
| `replacing` | The site replaces an existing one | [URL-004](#url-004), and the migration and decommissioning checks in [Launch and operations](#launch-and-operations) |
| `dns-move` | Any DNS record the domain already has changes, or the nameservers or the registrar move. Pointing a domain with live mail at a builder for the first time counts | [LNCH-011](#lnch-011) to [LNCH-015](#lnch-015) |
| `custom-domain` | The site is served from a domain the owner controls | The domain and DNS checks in [Infrastructure](#infrastructure), and [URL-005](#url-005) for the platform's own hostname |
| `backend` | The site runs custom server code (serverless functions included) or keeps data in a store the owner sets up: a database, a storage bucket or a no-code back end, managed services included. A hosted platform's own built-in store does not count: a builder's or form service's inbox, an email service's subscriber list, a hosted CMS or a hosted shop platform's customer and order records | [Application and data](#application-and-data), [INFRA-008](#infra-008) and [INFRA-019](#infra-019) |
| `dynamic` | Pages are rendered per request, or a CDN caches routes that are | [CACHE-006](#cache-006) to [CACHE-008](#cache-008) and [PAGE-011](#page-011) |
| `usage-priced` | Hosting, functions or APIs are billed by use | [INFRA-009](#infra-009) |
| `cms` | Content is edited through a CMS, a site builder's editor included | Content management in [Content and design](#content-and-design), [A11Y-007](#a11y-007) and [THIRD-005](#third-005) |
| `personal-data` | The site collects or stores personal data | The vendor, request, retention and assessment checks in [Privacy and legal](#privacy-and-legal), [A11Y-038](#a11y-038) and the privacy regimes in [Regulations and standards](#regulations-and-standards) |
| `third-party` | The site loads third-party scripts, fonts, embeds, APIs or services, including any that the host or builder injects | [THIRD-001](#third-001), [THIRD-002](#third-002) and [THIRD-004](#third-004) in [Third parties and analytics](#third-parties-and-analytics), [A11Y-006](#a11y-006), [A11Y-008](#a11y-008), [CLNT-006](#clnt-006) and [PRIV-019](#priv-019) |
| `analytics` | Any analytics tool is used | The analytics checks in [Third parties and analytics](#third-parties-and-analytics), and [PRIV-023](#priv-023) |
| `trackers` | Non-essential storage, device access or tracking takes place | The consent checks in [Privacy and legal](#privacy-and-legal), and [PAGE-010](#page-010) |
| `multilingual` | The site has more than one language | The second section of [Internationalization and localization](#internationalization-and-localization), [HEAD-009](#head-009), [MKT-023](#mkt-023) and [LNCH-016](#lnch-016) |
| `pwa` | The site is an installable PWA | [ICON-005](#icon-005) and [ICON-008](#icon-008) in [Site basics](#site-basics), and [CACHE-011](#cache-011) for the service worker |
| `hsts-preload` | Every subdomain stays HTTPS for good, and the owner has decided to preload | [HDR-003](#hdr-003) |
| `mail-none` | The domain neither sends nor receives mail | The no-mail records, [DNS-004](#dns-004) to [DNS-007](#dns-007) |
| `mail-receive` | The domain receives mail and sends none | [DNS-005](#dns-005) to [DNS-007](#dns-007), [DNS-012](#dns-012) and [INFRA-013](#infra-013) |
| `mail-send` | Anyone or anything sends mail as the domain, the site's own automated email included | The sending-domain records, [DNS-008](#dns-008) to [DNS-012](#dns-012), and [INFRA-013](#infra-013) |
| `business` | The site represents a business or another organization with public listings, a charity included | Business listings, [SEO-017](#seo-017) to [SEO-019](#seo-019) |
| `local-business` | The business has premises that customers visit, or serves customers in an area | `LocalBusiness` data, [SEO-015](#seo-015) |
| `commercial` | The site is run in the course of a business: it sells, advertises or promotes a trade. A charity's site holds it only where it does one of these. Germany and Austria ask other sites to name their provider too ([PAGE-014](#page-014)) | Provider identification ([PAGE-009](#page-009)), [REG-001](#reg-001) and [REG-002](#reg-002) |
| `eu` | The organization is established in the EU, or the site serves people there on purpose: it offers them goods or services or monitors their behavior. Visitors who arrive by chance do not set it. Each regime entry says when that regime applies | EU regimes in [Regulations and standards](#regulations-and-standards), and the checks that name the tag |
| `uk` | As `eu`, for the UK | UK regimes in [Regulations and standards](#regulations-and-standards), and the checks that name the tag |
| `ch` | As `eu`, for Switzerland | Swiss regimes in [Regulations and standards](#regulations-and-standards), and [PAGE-009](#page-009) |
| `us` | As `eu`, for the US. Name the states | US federal and state regimes in [Regulations and standards](#regulations-and-standards), and the checks that name the tag |
| `canada` | As `eu`, for Canada | Canadian regimes in [Regulations and standards](#regulations-and-standards) |
| `public-sector` | The owner is a public body | Public-sector accessibility regimes in [Regulations and standards](#regulations-and-standards), and [LEGAL-014](#legal-014) |
| `regulated-sector` | Health, finance, legal services, gambling, alcohol, education or political content | [LEGAL-014](#legal-014), [LEGAL-020](#legal-020) and [REG-004](#reg-004), and the sector regimes in [Regulations and standards](#regulations-and-standards) |
| `video` | The site carries video | [A11Y-039](#a11y-039), [A11Y-040](#a11y-040) and [PERF-018](#perf-018). With `us`, [REG-015](#reg-015) |
| `audio` | The site carries audio | [A11Y-039](#a11y-039) |
| `documents` | The site offers PDFs or office files | [A11Y-043](#a11y-043), and [HDR-012](#hdr-012) |
| `web-fonts` | The site loads web fonts | [PERF-020](#perf-020) and [PERF-021](#perf-021) |
| `feed` | The site has a content stream | [FILE-006](#file-006) |
| `markdown` | Content is written in Markdown | [CONT-012](#cont-012) to [CONT-014](#cont-014) |
| `data-viz` | The site shows data tables, charts or maps | [A11Y-044](#a11y-044) |
| `embeds` | The site embeds maps, video players or other third-party widgets | [THIRD-003](#third-003) |
| `forms` | The site has a form | The form checks in [Forms and email](#forms-and-email), [A11Y-038](#a11y-038) and [I18N-003](#i18n-003) |
| `email` | The site sends automated email, form notifications and automatic replies included | The mail checks in [Forms and email](#forms-and-email) |

### Modules

Load a module when its condition holds. Each family prefix belongs to the module that lists it, and [the index](reference/index.md) lists every identifier.

| Module | Covers | Families | Load when |
|---|---|---|---|
| [Project](#project) | Development process, function, ethics | PROJ, ETH | Always. Its process checks matter most at the start of a project |
| [Content and design](#content-and-design) | Content, content management, usability, aesthetics, brand | CONT, CMS, UX, DSGN | Always |
| [Accessibility](#accessibility) | Accessibility and its checks | A11Y | Always |
| [Internationalization and localization](#internationalization-and-localization) | Languages, regions, formats | I18N | Always for its first section. `multilingual` for the rest |
| [Client and performance](#client-and-performance) | Client agnosticism and resilience, Core Web Vitals targets, build optimizations, images and fonts, sustainability | CLNT, PERF, SUST | Always |
| [Security](#security) | Site, accounts, endpoints, build pipeline, response headers | SEC, HDR | Always |
| [Privacy and legal](#privacy-and-legal) | Privacy and data protection, consent, legal and compliance | PRIV, LEGAL | Always |
| [Infrastructure](#infrastructure) | Domain, hosting, deploys, caching, redirects and URL policy, DNS and email authentication | INFRA, CACHE, URL, DNS | Always |
| [Application and data](#application-and-data) | Custom server code and stored data | APP | `backend` |
| [Site basics](#site-basics) | Pages, root files, icons and manifest, the page head | PAGE, FILE, ICON, HEAD | Always |
| [Search and marketing](#search-and-marketing) | Search, structured data, share tags, marketing and distribution | SEO, MKT | Any public site. Its search and structured data checks carry `indexed` |
| [AI and agents](#ai-and-agents) | AI as reader, visitor, content producer, feature and builder | AI | Always |
| [Forms and email](#forms-and-email) | Forms, form notifications, transactional and automated email | FORM, MAIL | `forms` or `email` |
| [Third parties and analytics](#third-parties-and-analytics) | Third-party services, embeds, analytics | THIRD, ANLT | Always. Most of its checks carry `third-party`, `analytics`, `embeds` or `cms` |
| [Testing](#testing) | Core tasks, quality assurance, maintainability | TASK, QA, CODE | Always |
| [Launch and operations](#launch-and-operations) | Pre-launch, launch day and post-launch checks, monitoring, recurring maintenance, governance, handover | LNCH, OPS, GOV | Always. Its launch checks come last before a release |
| [Regulations and standards](#regulations-and-standards) | What each regime asks of a site, dated, with the checks that carry it | REG | Any of `eu`, `uk`, `ch`, `us`, `canada`, `public-sector`, `regulated-sector` |

#### Conditional features

Load a feature module when its tag holds.

| Tag | Holds when | Module | Families |
|---|---|---|---|
| `accounts` | People sign in | [User accounts](#user-accounts): sign-in, passwords, passkeys, recovery | ACCT |
| `gated` | Any area is private: a member, customer, partner or staff area. A store's account area counts | [Gated areas and portals](#gated-areas-and-portals): member, customer, partner or staff areas | GATE |
| `shop` | The site sells goods or services | [E-commerce](#e-commerce): prices, checkout, orders, consumer law | SHOP |
| `payments` | The site takes payment: stores, subscriptions, bookings, donations | [Payments](#payments): card data, money, processors | PAY |
| `subscriptions` | The site sells subscriptions or memberships, or has a paywall. Recurring donations do not count, because nothing is sold: [PAY-013](#pay-013) covers the saved payment method | [Subscriptions, memberships and paywalls](#subscriptions-memberships-and-paywalls): renewal, entitlement, metering | SUBS |
| `bookings` | The site takes bookings or lists events | [Bookings and events](#bookings-and-events): availability, time zones, confirmations | BOOK |
| `notifications` | The site sends web push, SMS or in-app notifications. A sign-up for marketing texts counts | [Notifications](#notifications): web push, SMS, in-app | NTFY |
| `ugc` | People post content | [User-generated content](#user-generated-content): terms, moderation, removal duties | UGC |
| `site-search` | The site has its own search | [Site search](#site-search): engines, indexes, queries | FIND |
| `ai-features` | The site offers an AI feature | [AI features](#ai-features): disclosure, defenses, evaluation | AIF |
| `children` | Children are an audience: the site is directed to them or knows a user is a child, or a design code such as the UK's reaches it because children are likely to use it | [Children as audience](#children-as-audience): consent, design codes | KIDS |
| `ads` | The site carries advertising or sponsorship | [Advertising and sponsorship](#advertising-and-sponsorship): labels, consent, ad quality | ADS |
| `native-app` | Apps or sibling properties share accounts, content or legal documents with the site | [Native apps or sibling properties](#native-apps-or-sibling-properties): deep links, shared accounts and tokens | NAPP |
| `web-view` | The site runs inside an app shell or web view | [Web views and app shells](#web-views-and-app-shells): bundled engines, bridges, stores | SHELL |
| `graphics` | The site uses real-time graphics, 3D or XR | [Real-time graphics, 3D and XR](#real-time-graphics-3d-and-xr): fallbacks, accessibility, device limits | GFX |
| `on-device-models` | The site runs large models or AI on the device | [Large models or on-device AI](#large-models-or-on-device-ai): loading, licenses, workers | MODEL |
| `decentralized` | The site is published to IPFS, a similar network or an onion service | [Decentralized or onion publishing](#decentralized-or-onion-publishing): gateways, pinning, onion services | DWEB |
| `domain-change` | A live site moves to a new domain or origin | [Domain or origin change](#domain-or-origin-change): what does not follow a move | MOVE |
| `api` | The site offers a public or partner API | [Public or partner API](#public-or-partner-api): descriptions, keys, limits, versions | API |


## Project

How the work is set up, what the site is for and whom it could harm. Most of these checks are verified from records: briefs, decisions and plans.

### Principles

- Tools and practices are chosen for a recorded need (users, risk, browser support, maintenance) and follow current standards and official documentation. Novelty alone does not justify a tool
- The work loops: set up architecture (web hosting, build system, frameworks), write text and produce media, design then build page elements, enter data and content, test, deploy, analyze usage data for effectiveness, repeat
- The site achieves its goals ([PROJ-010](#proj-010)), measured against the KPIs in [Third parties and analytics](#third-parties-and-analytics)
- Universal first: one experience serves every visitor, and inclusive layers adapt it where the audience calls for them ([PROJ-015](#proj-015))

### Development process

- <a id="proj-001"></a>**PROJ-001** Discovery comes first: users, stakeholders, competitors, existing content (inventory/audit) and technical constraints are understood
  - Recommended
  - Verify (records): the discovery notes and the content inventory

- <a id="proj-002"></a>**PROJ-002** Goals, budget, timeline, skills and decision-makers are identified. The budget covers running costs (domain, hosting, licenses, services, maintenance) as well as the build
  - Recommended
  - Verify (records): the brief, with the yearly running costs listed

- <a id="proj-003"></a>**PROJ-003** Larger projects name relevant reviewers across communications, marketing, design, engineering, operations, security, privacy and legal. A responsibility model such as RACI is used when useful. One person may fill every role
  - Recommended
  - Verify (records): the brief, with a named reviewer for each area

- <a id="proj-004"></a>**PROJ-004** A definition of done and acceptance criteria exist before build starts
  - Recommended
  - Verify (records): both documents, dated before the build

- <a id="proj-005"></a>**PROJ-005** Decisions that are costly to reverse are made first and recorded: URL structure, rendering model, content model and CMS, identity provider, hosting region and data residency, locale URL strategy and the accessibility target
  - Recommended
  - Verify (records): the record of each decision

The seven decisions of [PROJ-005](#proj-005), why each is costly to reverse and where it is checked:

| Decision | Why it is costly to reverse | Checks |
|---|---|---|
| URL structure | Every link, bookmark and search listing points at the old addresses, and each change needs a redirect, kept for good by this reference's rule | [URL-002](#url-002), [URL-003](#url-003), [URL-004](#url-004) |
| Rendering model | It shapes the code, the hosting and the caching of every route | [APP-001](#app-001), [INFRA-005](#infra-005) |
| Content model and CMS | Content may have to be mapped field by field, and editors retrained | [CMS-001](#cms-001), [CMS-002](#cms-002), [CMS-009](#cms-009) |
| Identity provider | Accounts and passwords can be tied to it, and passkeys to the domain it signs people in on | [ACCT-001](#acct-001), [GATE-001](#gate-001) |
| Hosting region and data residency | Moving personal data across borders can bring transfer or residency rules as well as engineering | [INFRA-005](#infra-005), [APP-006](#app-006), [PRIV-026](#priv-026) |
| Locale URL strategy | The addresses of every locale and the links between them depend on it | [I18N-011](#i18n-011), [HEAD-009](#head-009) |
| Accessibility target | It sets the acceptance criteria of every component and the terms of every vendor contract | [A11Y-001](#a11y-001), [A11Y-008](#a11y-008) |

- <a id="proj-006"></a>**PROJ-006** The stack is a recorded decision: the simplest option that meets the content and interactivity needs (plain HTML, a static generator, a content or application framework, a CMS, a hosted builder), weighed for JavaScript shipped by default, hosting portability, security record and who will maintain it. An AI tool's first choice of stack is weighed like any other option
  - Recommended
  - Verify (records): the decision, with the options weighed

- <a id="proj-007"></a>**PROJ-007** The framework's own production and security checklists apply on top of this document
  - Recommended
  - Verify (records): the framework's checklist, worked through for this site

- <a id="proj-008"></a>**PROJ-008** What to do in-house, license, commission or generate is decided. Specialist help may cover copywriting/editing, localization, photography/video, illustration, graphic/UX design, design engineering or 3D art. Portfolios and sample work are matched to the brief
  - Recommended
  - Verify (records): the sourcing decision for each kind of work

- <a id="proj-009"></a>**PROJ-009** Commissioned work has an agreed brief, fee, schedule, revisions, acceptance criteria, usage rights and editable source deliverables. Responsibility for releases, attribution, accessibility, localization and future updates is recorded
  - Recommended
  - Verify (records): the agreement for each commission

### Function

- <a id="proj-010"></a>**PROJ-010** Business, product, design and technical goals are written down, each with how it will be measured
  - Recommended
  - Verify (records): the written goals

- <a id="proj-011"></a>**PROJ-011** The site's primary type is identified (brochure, publication, documentation, store, booking, community, portal, web app, public service), along with whether its content is static, dynamic or user-generated
  - Recommended
  - Verify (records): the answers to the scoping questions

- <a id="proj-012"></a>**PROJ-012** Primary audiences and their top tasks are named
  - Recommended
  - Verify (records): the list of audiences, each with its top tasks

- <a id="proj-015"></a>**PROJ-015** The project decides which experience is universal and which inclusive layers, if any, it adds. The universal experience is the one every visitor gets, whatever their language, ability, device or connection. An inclusive layer adapts it for a particular need and leaves it whole: another language, a simplified reading mode, an alternative format or a low-bandwidth version
  - Recommended
  - Verify (records): the decision, and each layer with the audience and need it serves

- <a id="proj-013"></a>**PROJ-013** The revenue model is a decision (none, direct sales, subscriptions, bookings, lead generation, ads, affiliate links, sponsorship, membership, donations, paywall). Each brings obligations (see the [Conditional features](#conditional-features) table)
  - Recommended
  - Verify (records): the decision, and the feature modules it brings

- <a id="proj-014"></a>**PROJ-014** The site's role among the organization's other properties (apps, other sites, marketplaces, social profiles) is named, with one source of truth for shared content, accounts, legal documents and design tokens
  - Recommended
  - Verify (records): the list of properties, and the source of truth named for each shared thing

### Ethics

- <a id="eth-001"></a>**ETH-001** **Social responsibility**: People this work could affect negatively are identified, along with how that impact is assessed ([W3C Ethical Web Principles](https://www.w3.org/TR/ethical-web-principles/))
  - Recommended
  - Verify (records): the people identified and the assessment

- <a id="eth-002"></a>**ETH-002** **Diversity and inclusion**: The needs of a diverse range of people are considered, and anyone who might be excluded from the benefits of this work is identified (see [Accessibility](#accessibility))
  - Recommended
  - Verify (records): who was considered, and who would be left out

- <a id="eth-003"></a>**ETH-003** **Transparency and accountability**: How the system works is communicated clearly, and someone is accountable for the errors it makes
  - Recommended
  - Verify (live, records): the explanation on the site, and the person named

- <a id="eth-004"></a>**ETH-004** **Honest design**: No dark patterns (confirmshaming, pre-ticked boxes, paid extras added to the basket unasked, hidden costs, hard cancellation, fake urgency)
  - Required
  - Verify (runtime): the sign-up, consent, checkout and cancellation flows, walked through

- <a id="eth-005"></a>**ETH-005** No hidden instructions aimed at visitors' AI agents
  - Required
  - Verify (source): a search of the markup for text hidden from people and addressed to an assistant

- <a id="eth-006"></a>**ETH-006** **Safety of users at risk**: Where a visit could endanger someone (abuse, health, immigration or legal trouble), pages offer a quick exit, messages and notifications reveal nothing in a subject line or preview, and an essential service keeps a route that needs no website
  - Required
  - Verify (runtime, records): the quick exit, a received message and the route that needs no website

- <a id="eth-007"></a>**ETH-007** **AI and provenance**: AI-generated content and model assistance are disclosed where a visitor would otherwise assume a person made it, or where the law asks ([REG-013](#reg-013)). An AI feature always says it is one ([AIF-001](#aif-001))
  - Recommended
  - Verify (live, records): the disclosure beside AI-generated content and beside each AI feature, and the note of where model assistance was used

### Related

- [Privacy and legal](#privacy-and-legal) and the sustainability checks in [Client and performance](#client-and-performance)
- [CLNT-002](#clnt-002) holds the browser support policy
- [TASK-001](#task-001) gives each top task an entry point, an expected result and a proof
- [ANLT-001](#anlt-001) ties the KPIs and the measurement plan to these goals
- [REG-013](#reg-013) holds the EU duty to label deepfakes and AI-generated text on matters of public interest, beside [ETH-007](#eth-007)
- Editor's notes (opinion): [Connection](#connection) and [Universal and inclusive](#universal-and-inclusive)
- Evidence for these checks: [Evidence: topic modules, part 1](reference/evidence-topics-1.md#project)


## Content and design

What the site says, how it is edited, how it behaves for the person using it and how it looks.

### Principles

- Content is truthful, informative and useful
- **Information architecture**: Pages are grouped and ordered by what visitors look for, and each flow puts the next step where the visitor expects it
- Visitors finish their tasks without help, dead ends or input asked twice
- Views and navigation use familiar patterns, so visitors can predict where things are and what they do
- The interface responds at once and stays stable while it loads (the targets in [Client and performance](#performance-targets))
- Visitors can see who runs the site, what each action will do and how to get help
- Layout, type, color and space follow one consistent system that fits the purpose, audience and brand

### Content

- <a id="cont-001"></a>**CONT-001** Text is correctly spelled and grammatical. Content is proofread
  - Recommended
  - Verify (live, records): a sample of pages read, and who proofread the site

- <a id="cont-002"></a>**CONT-002** Text is concise, in a consistent voice
  - Recommended
  - Verify (live): a sample of pages read against the style guide

- <a id="cont-003"></a>**CONT-003** Image, video and audio content is clear and purposeful. Text, media and interfaces meet the agreed quality, rights and audience-fit criteria, regardless of production method
  - Recommended
  - Verify (records, live): the agreed criteria, and a sample of pages judged against them

- <a id="cont-004"></a>**CONT-004** Assets are sourced deliberately: original work, commissions, stock media, open resources or generated material. Examples include [Unsplash](https://unsplash.com/license), [Pexels](https://www.pexels.com/license/), [Adobe Stock](https://helpx.adobe.com/stock/web/common-questions/usage-licensing.html), [Google Fonts](https://fonts.google.com/faq) and [Lucide icons](https://lucide.dev/license). Each asset's terms are checked. Free access does not establish unrestricted rights
  - Recommended
  - Verify (records): the source and the terms noted for each asset

- <a id="cont-005"></a>**CONT-005** **Plain language**: Reading level suits the audience, jargon is explained and inclusive language is used
  - Recommended
  - Verify (live): key pages read by someone from the audience, or scored with a readability tool

- <a id="cont-006"></a>**CONT-006** **Trust signals**: Clear ownership, about and contact information, authorship and dates where relevant
  - Recommended
  - Verify (live): who runs the site and how to reach them, found from any page

- <a id="cont-007"></a>**CONT-007** Material corrections are noted where they are made
  - Recommended
  - Verify (live): a corrected page and its note

- <a id="cont-008"></a>**CONT-008** A support or feedback route is named, with the response time people can expect
  - Recommended
  - Verify (live, records): the route on the site, and a test message answered within the stated time

- <a id="cont-009"></a>**CONT-009** Where people depend on reaching the organization, a second contact route exists. Each route states when it is answered and any charge for using it
  - Recommended
  - Verify (live, records): the routes on the site with their hours, and a test message through each

- <a id="cont-010"></a>**CONT-010** **Governance**: Every page has an owner and a review date, and outdated content is updated, redirected or removed
  - Recommended
  - Verify (records): the content inventory with owners and dates, and the pages past their date

- <a id="cont-011"></a>**CONT-011** Empty, loading, zero-result, error and success states are written, not left to defaults
  - Recommended
  - Verify (runtime): each state brought up in the interface

- <a id="cont-012"></a>**CONT-012** Markdown content has a defined dialect, extensions and raw HTML policy
  - Recommended when `markdown`
  - Verify (source, records): the renderer configuration, against the written policy

- <a id="cont-013"></a>**CONT-013** A specimen page tests default styles for headings 1–6, paragraphs, links, emphasis, nested lists, blockquotes, images, inline/fenced code and thematic breaks, plus supported tables, task lists, footnotes, math and other extensions. Long content, narrow screens, themes and interactive states are checked. Supported Markdown elements pass a specimen or representative-page review
  - Recommended when `markdown`
  - Verify (live): the specimen page, at a narrow width and in each theme

- <a id="cont-014"></a>**CONT-014** Untrusted rendered HTML is sanitized
  - Required when `markdown` or `ugc`
  - Verify (runtime): a script tag and an event-handler attribute entered as content, shown inert

### Content management

- <a id="cms-001"></a>**CMS-001** The CMS model (none, Git-based, headless, traditional) fits the editors and the update frequency
  - Recommended
  - Verify (records): the decision, with the editors and the update frequency it assumed

- <a id="cms-002"></a>**CMS-002** Content is modeled as structured fields so it can be reused and localized
  - Recommended when `cms`
  - Verify (source): the content model

- <a id="cms-003"></a>**CMS-003** Editorial workflow supports draft, preview, review, schedule, publish and unpublish
  - Recommended when `cms`
  - Verify (runtime): one page taken through each step

- <a id="cms-004"></a>**CMS-004** Roles and permissions follow least privilege, and editor accounts use MFA, directly or through SSO
  - Required when `cms`
  - Verify (records): the role and the sign-in method of each editor account

- <a id="cms-005"></a>**CMS-005** Revision history allows rollback
  - Recommended when `cms`
  - Verify (runtime): an earlier revision of a page restored

- <a id="cms-006"></a>**CMS-006** Media library asks for alt text, or an explicit decorative choice, and generates responsive renditions automatically
  - Recommended when `cms`
  - Verify (runtime): an image uploaded without alt text, and the renditions made from it

- <a id="cms-007"></a>**CMS-007** Slug changes create redirects automatically
  - Recommended when `cms`
  - Verify (live): a slug changed on a test page, and the old address followed

- <a id="cms-008"></a>**CMS-008** Required SEO and share fields are validated at entry, with recommended lengths shown as guides
  - Recommended when `cms`
  - Verify (runtime): a page saved with the fields empty

- <a id="cms-009"></a>**CMS-009** Content can be exported in an open format, media and field relationships included, so a move away from the CMS stays possible
  - Recommended when `cms`
  - Verify (records): a test export, checked for media and field relationships

- <a id="cms-010"></a>**CMS-010** Content is backed up
  - Required when `cms`
  - Verify (records): the date of the last backup of the content

- <a id="cms-011"></a>**CMS-011** Publishing triggers rebuilds/cache purges reliably. Unpublishing does too and reaches the sitemap, feeds and site-search index
  - Recommended when `cms`
  - Verify (live): a page published and then unpublished, checked at its address, in the sitemap, in the feed and in site search

- <a id="cms-012"></a>**CMS-012** An urgent removal uses the search engines' removal tools
  - Recommended when `cms`
  - Verify (records): the written steps for an urgent removal

- <a id="cms-013"></a>**CMS-013** Preview links and draft media are access-controlled and expire
  - Required when `cms`
  - Verify (live): a preview link opened signed out, and again after its expiry

- <a id="cms-014"></a>**CMS-014** An unpublished file is not reachable at a guessable URL
  - Required when `cms`
  - Verify (live): the address of an unpublished file, requested signed out

- <a id="cms-015"></a>**CMS-015** Editors are trained and have written guidance
  - Recommended when `cms`
  - Verify (records): the guidance, and who has been trained

- <a id="cms-016"></a>**CMS-016** The CMS is kept patched, and its plugins and themes are few, maintained, from trusted sources and removed when unused
  - Required when `cms`
  - Verify (records): the installed version against the latest, and the list of plugins and themes with the date of each one's last update

### Usability

- <a id="ux-001"></a>**UX-001** Error messages exist for likely edge cases, explain what happened and say how to recover
  - Recommended
  - Verify (runtime): each likely error brought up, and its message read

- <a id="ux-002"></a>**UX-002** Non-sensitive state worth sharing (search, filters, tabs, page) lives in the URL
  - Recommended
  - Verify (runtime): a filtered view copied as a link and opened in a new session

- <a id="ux-003"></a>**UX-003** Unsaved input survives errors and expired sessions
  - Recommended
  - Verify (runtime): a long form submitted with an error, and again after the session expires

- <a id="ux-004"></a>**UX-004** Destructive actions ask for confirmation or offer undo
  - Required
  - Verify (runtime): each delete or cancel action tried

- <a id="ux-005"></a>**UX-005** Direct links and refresh open the intended view. Back and Forward restore state and scroll position, and links can be opened in a new tab
  - Recommended
  - Verify (runtime): a deep view refreshed, then left and returned to, then opened in a new tab

- <a id="ux-006"></a>**UX-006** Users can always find their way: clear navigation, breadcrumbs where deep, search where large, a helpful 404
  - Recommended
  - Verify (runtime): a deep page reached from the home page, the way back from a mistyped address and a link to the home page on every template

- <a id="ux-007"></a>**UX-007** A link or button says beforehand what would surprise: that it opens a new window, starts a download (with the format and size), leads to a page in another language or needs a sign-in or payment
  - Recommended
  - Verify (live): a sample of each kind of link, with its visible text and its accessible name

- <a id="ux-008"></a>**UX-008** Permission prompts (notifications, location, camera) appear only after a related user action
  - Recommended
  - Verify (runtime): a first visit, with no prompt before an action that needs the permission

- <a id="ux-009"></a>**UX-009** Nothing covers content on arrival except a notice the law requires (consent, age check). A sign-up wall over public content counts as a cover
  - Recommended
  - Verify (runtime): a first visit on a phone and on a desktop browser

- <a id="ux-010"></a>**UX-010** Browser behavior is left alone: no scroll-jacking, and text selection, copy, paste, zoom and the context menu keep working
  - Required
  - Verify (runtime): each behavior tried on a content page and in a form

### Design and brand

- <a id="dsgn-001"></a>**DSGN-001** Animations and transitions show a change of state or place, never delay a task and respect reduced motion ([CLNT-010](#clnt-010))
  - Recommended
  - Verify (runtime): the animations with reduced motion emulated

- <a id="dsgn-002"></a>**DSGN-002** Repeated UI uses consistent components and states, with reusable design tokens for color, type, spacing and motion where useful
  - Recommended
  - Verify (source, live): the components in use on three templates, and the tokens they draw on

- <a id="dsgn-003"></a>**DSGN-003** Component states and themes pass a specimen or representative-page review, where the site has reusable UI
  - Recommended
  - Verify (live): the specimen page or the representative pages, in each state and theme

- <a id="dsgn-004"></a>**DSGN-004** Light and dark themes are deliberate if offered
  - Recommended
  - Verify (runtime): each template in each theme

- <a id="dsgn-005"></a>**DSGN-005** Quality is judged independently of production method. Filler, incoherence, visual artifacts and generic styling that undermines the purpose are rejected. Near-human faces, voices or motion may evoke an uncanny-valley response. Audience sensitivity varies, so intended users review the result
  - Recommended
  - Verify (records): the review by intended users, and what was rejected

- <a id="dsgn-006"></a>**DSGN-006** Any existing brand, marketing and design style guidelines are followed
  - Recommended
  - Verify (live, records): key pages against the guidelines

- <a id="dsgn-007"></a>**DSGN-007** Brand assets are consistent across favicon, manifest, social profiles and structured data
  - Recommended
  - Verify (live): the name, logo and colors in each of the four places

- <a id="dsgn-008"></a>**DSGN-008** A brand guide defines identity and voice, an editorial style guide defines language, and a design guide defines visual and interaction rules. A small site may need one short guide and a specimen page
  - Recommended
  - Verify (records, live): the guides, or the one short guide and the specimen page

- <a id="dsgn-009"></a>**DSGN-009** A tone-of-voice guide shows how tone shifts by situation (errors, payments, bad news, legal notices), with wording to use and to avoid that writers and AI tools can follow. On a small site this is part of the one short guide
  - Recommended
  - Verify (records): the guide, and an error message and a payment message read against it

- <a id="dsgn-010"></a>**DSGN-010** A design system connects rules, tokens, reusable components and documented behavior. Larger systems need ownership, versioning and an update process. A small site may need only the short guide and a specimen page
  - Recommended
  - Verify (source, records): the tokens and components in use, and the owner and version of the system

### Related

- [A11Y-014](#a11y-014) holds what client-side navigation does to the title, focus and announcements
- [LEGAL-001](#legal-001) to [LEGAL-006](#legal-006) hold the rights basis and license of each asset
- [SEC-005](#sec-005) holds MFA and least privilege for every account, and [OPS-006](#ops-006) holds backups and restore tests for the whole site
- Editor's notes (opinion): [Delight](#delight), [Connection](#connection), [The human self](#the-human-self), [Simple and clean](#simple-and-clean) and [Easter eggs](#easter-eggs)
- Evidence for these checks: [Evidence: topic modules, part 1](reference/evidence-topics-1.md#content-and-design)


## Accessibility

These checks cover the process and a selection of success criteria. They are not the whole standard: the recorded target ([A11Y-001](#a11y-001)), by default every Level A and AA criterion of WCAG 2.2, still applies in full. A basis names the success criterion a check rests on and links to its text, and the [crosswalk](#wcag-22-crosswalk) at the end lists every criterion.

### Principles

- Content is usable with screen readers, keyboard-only input, voice control, zoom and captions
- Color, contrast, text size, spacing and motion respect user needs and OS preferences
- The universal experience meets the accessibility target on its own. An inclusive layer, such as a simplified mode or an alternative format, adds to it and never stands in for a part of it that fails ([PROJ-015](#proj-015))

### Target and process

- <a id="a11y-001"></a>**A11Y-001** Accessibility target and applicable legal or contractual requirements are recorded, with [WCAG 2.2](https://www.w3.org/TR/WCAG22/) Level AA as the default build target
  - Required
  - Verify (records): the recorded target, and the laws and contracts it answers to

- <a id="a11y-002"></a>**A11Y-002** Semantic HTML first, with native `<dialog>`, `popover` and `<details>` before custom widgets. ARIA only when native elements cannot do the job
  - Recommended
  - Verify (source, runtime): each custom widget with the reason a native element would not do. Its keyboard behavior against the [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) pattern for its type

- <a id="a11y-003"></a>**A11Y-003** An automated accessibility scan is run on each template
  - Recommended
  - Verify (runtime): axe-core, Pa11y or Lighthouse, in CI or a recorded local/browser run

- <a id="a11y-004"></a>**A11Y-004** Accessibility is tested manually with real assistive technology, not only automated tools. Core tasks pass with screen readers: NVDA, VoiceOver (macOS/iOS), TalkBack
  - Required
  - Verify (runtime): each core task completed with each screen reader in the support matrix

- <a id="a11y-005"></a>**A11Y-005** Accessibility overlays
  - Omit
  - Verify (live): view source for an overlay script

- <a id="a11y-006"></a>**A11Y-006** Third-party components and embeds meet the same standard as the site ([A11Y-001](#a11y-001))
  - Required when `third-party`
  - Verify (runtime): each component and embed, by keyboard and with a screen reader

- <a id="a11y-007"></a>**A11Y-007** The editing interface works for editors with disabilities ([ATAG 2.0](https://www.w3.org/WAI/standards-guidelines/atag/glance/))
  - Recommended when `cms`
  - Verify (runtime): a page created and published in the editor by keyboard and with a screen reader

- <a id="a11y-008"></a>**A11Y-008** Vendors are asked for an Accessibility Conformance Report (ACR) before adoption, and contracts name the accessibility target
  - Recommended when `third-party`
  - Verify (records): the report on file for each vendor, and the clause in each contract

- <a id="a11y-009"></a>**A11Y-009** An Accessibility Conformance Report (ACR, usually on the [VPAT template](https://www.section508.gov/sell/how-to-create-acr-with-vpat/)) is kept current where buyers ask for one
  - Recommended
  - Verify (records): the report and its date, against the current release

### Keyboard and focus

- <a id="a11y-010"></a>**A11Y-010** A skip link moves focus to the main content
  - Required, WCAG 2.2 [2.4.1 Bypass Blocks](https://www.w3.org/TR/WCAG22/#bypass-blocks)
  - Verify (runtime): keyboard. The first Tab press on each template shows a link that moves focus to the main content

- <a id="a11y-011"></a>**A11Y-011** Visible focus, not entirely hidden by sticky headers, banners or chat widgets
  - Required, WCAG 2.2 [2.4.7 Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible) and [2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum)
  - Verify (runtime): keyboard. Tab through each template, with the focus indicator visible at every stop

- <a id="a11y-012"></a>**A11Y-012** Keyboard focus is never trapped in a component
  - Required, WCAG 2.2 [2.1.2 No Keyboard Trap](https://www.w3.org/TR/WCAG22/#no-keyboard-trap)
  - Verify (runtime): keyboard. Tab and Shift+Tab through every widget, with focus able to leave each one

- <a id="a11y-013"></a>**A11Y-013** Focus moves into dialogs and returns on close, where the site has dialogs
  - Required, WCAG 2.2 [2.4.3 Focus Order](https://www.w3.org/TR/WCAG22/#focus-order)
  - Verify (runtime): keyboard, screen reader. Each dialog opened and closed, with focus followed. Once a dialog or menu has closed, tabbing does not enter it

- <a id="a11y-014"></a>**A11Y-014** Client-side route changes update the title, move focus to the new content and are announced, where the site uses client-side routing
  - Required, WCAG 2.2 [2.4.2 Page Titled](https://www.w3.org/TR/WCAG22/#page-titled) and [2.4.3 Focus Order](https://www.w3.org/TR/WCAG22/#focus-order)
  - Verify (runtime): keyboard, screen reader. A route change, with the title, the focus and the announcement followed

### Structure and names

- <a id="a11y-015"></a>**A11Y-015** Pages use landmarks and a logical heading outline
  - Required, WCAG 2.2 [1.3.1 Info and Relationships](https://www.w3.org/TR/WCAG22/#info-and-relationships) and [2.4.6 Headings and Labels](https://www.w3.org/TR/WCAG22/#headings-and-labels)
  - Verify (runtime): axe, and the headings list of a screen reader

- <a id="a11y-016"></a>**A11Y-016** `lang` on passages: language changes within a page are marked
  - Required, WCAG 2.2 [3.1.2 Language of Parts](https://www.w3.org/TR/WCAG22/#language-of-parts)
  - Verify (runtime): axe for valid values, then a screen reader on a page that holds a passage in another language

- <a id="a11y-017"></a>**A11Y-017** Every control and link has an accessible name
  - Required, WCAG 2.2 [4.1.2 Name, Role, Value](https://www.w3.org/TR/WCAG22/#name-role-value)
  - Verify (runtime): axe

- <a id="a11y-018"></a>**A11Y-018** Accessible name contains the visible label text
  - Required, WCAG 2.2 [2.5.3 Label in Name](https://www.w3.org/TR/WCAG22/#label-in-name)
  - Verify (runtime): axe, voice control

- <a id="a11y-019"></a>**A11Y-019** Status messages announced without moving focus
  - Required, WCAG 2.2 [4.1.3 Status Messages](https://www.w3.org/TR/WCAG22/#status-messages)
  - Verify (runtime): screen reader

### Pointer and gestures

- <a id="a11y-020"></a>**A11Y-020** Targets ≥24×24 CSS px, or spaced as the criterion's exceptions allow
  - Required, WCAG 2.2 [2.5.8 Target Size (Minimum)](https://www.w3.org/TR/WCAG22/#target-size-minimum)
  - Verify (runtime): manual. The smallest controls measured in DevTools, with the space around any under 24 CSS px

- <a id="a11y-021"></a>**A11Y-021** Dragging, path and multipoint gestures have a single-pointer alternative, where the site has drag, swipe or pinch UI
  - Required, WCAG 2.2 [2.5.1 Pointer Gestures](https://www.w3.org/TR/WCAG22/#pointer-gestures) and [2.5.7 Dragging Movements](https://www.w3.org/TR/WCAG22/#dragging-movements)
  - Verify (runtime): manual. Each drag, swipe and pinch action done again with single taps or clicks

- <a id="a11y-022"></a>**A11Y-022** Orientation is not locked to portrait or landscape
  - Required, WCAG 2.2 [1.3.4 Orientation](https://www.w3.org/TR/WCAG22/#orientation)
  - Verify (runtime): manual. Each template turned to portrait and to landscape on a phone

- <a id="a11y-023"></a>**A11Y-023** Content shown on hover or focus is dismissible, hoverable and persistent, where the site has tooltips, menus or popovers
  - Required, WCAG 2.2 [1.4.13 Content on Hover or Focus](https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus)
  - Verify (runtime): keyboard, pointer. Each tooltip, menu and popover opened, hovered and dismissed with Escape

### Seeing and reading

- <a id="a11y-024"></a>**A11Y-024** Alt text on every image, empty for a decorative one
  - Required, WCAG 2.2 [1.1.1 Non-text Content](https://www.w3.org/TR/WCAG22/#non-text-content)
  - Verify (runtime): WAVE

- <a id="a11y-025"></a>**A11Y-025** Text is real text, not an image of text, logos aside
  - Required, WCAG 2.2 [1.4.5 Images of Text](https://www.w3.org/TR/WCAG22/#images-of-text)
  - Verify (runtime): manual. Text selected with the pointer on each template

- <a id="a11y-026"></a>**A11Y-026** Contrast ≥4.5:1 text, ≥3:1 large text/UI
  - Required, WCAG 2.2 [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG22/#contrast-minimum) and [1.4.11 Non-text Contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast)
  - Verify (runtime): axe

- <a id="a11y-027"></a>**A11Y-027** Color is never the only signal
  - Required, WCAG 2.2 [1.4.1 Use of Color](https://www.w3.org/TR/WCAG22/#use-of-color)
  - Verify (runtime): manual. Links, errors, charts and states viewed in grayscale

- <a id="a11y-028"></a>**A11Y-028** Link purpose is clear from the link text or its context
  - Required, WCAG 2.2 [2.4.4 Link Purpose (In Context)](https://www.w3.org/TR/WCAG22/#link-purpose-in-context)
  - Verify (runtime): manual. The links list of a screen reader as a first pass, then each unclear link read with its programmatic context: its sentence, paragraph, list item or table cell

- <a id="a11y-029"></a>**A11Y-029** Reflow at 320 CSS px, which is 400% zoom at 1280 px wide
  - Required, WCAG 2.2 [1.4.10 Reflow](https://www.w3.org/TR/WCAG22/#reflow)
  - Verify (runtime): browser. Each template at a width of 320 CSS px, with no scrolling in two directions

- <a id="a11y-030"></a>**A11Y-030** Text resizes to 200%
  - Required, WCAG 2.2 [1.4.4 Resize Text](https://www.w3.org/TR/WCAG22/#resize-text)
  - Verify (runtime): browser. Zoom at 200%, with no clipped or overlapping text

- <a id="a11y-031"></a>**A11Y-031** Text spacing overrides lose no content
  - Required, WCAG 2.2 [1.4.12 Text Spacing](https://www.w3.org/TR/WCAG22/#text-spacing)
  - Verify (runtime): bookmarklet. One that sets the four spacing values of the criterion, with no clipped or overlapping text

- <a id="a11y-032"></a>**A11Y-032** Nothing flashes more than three times a second
  - Required, WCAG 2.2 [2.3.1 Three Flashes or Below Threshold](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold)
  - Verify (runtime): manual. Each animation and video watched, or run through a flash analysis tool

### Forms and input

- <a id="a11y-033"></a>**A11Y-033** Labels, error identification and suggestions: every form has visible labels and accessible error messages
  - Required, WCAG 2.2 [3.3.1 Error Identification](https://www.w3.org/TR/WCAG22/#error-identification), [3.3.2 Labels or Instructions](https://www.w3.org/TR/WCAG22/#labels-or-instructions) and [3.3.3 Error Suggestion](https://www.w3.org/TR/WCAG22/#error-suggestion)
  - Verify (runtime): axe, screen reader. After a failed submit, focus lands on the error summary or the first invalid field

- <a id="a11y-034"></a>**A11Y-034** Redundant entry: information already entered or given in a process is filled in or offered for selection when it is needed again, unless entering it again is essential, it is needed for security or the earlier entry is no longer valid
  - Required, WCAG 2.2 [3.3.7 Redundant Entry](https://www.w3.org/TR/WCAG22/#redundant-entry)
  - Verify (runtime): manual. A multi-step form completed, with nothing typed a second time that could have been filled in or selected

- <a id="a11y-035"></a>**A11Y-035** Consistent help: help and contact links sit in the same order on every page that has them
  - Required, WCAG 2.2 [3.2.6 Consistent Help](https://www.w3.org/TR/WCAG22/#consistent-help)
  - Verify (runtime): manual. The place of help and contact links compared across templates

- <a id="a11y-036"></a>**A11Y-036** Accessible authentication: no step of signing in rests on a memory or puzzle test alone, so password managers and paste work
  - Required when `accounts`, WCAG 2.2 [3.3.8 Accessible Authentication (Minimum)](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum)
  - Verify (runtime): manual. Sign-in completed with a password manager and with pasted credentials, with no puzzle or transcription step

- <a id="a11y-037"></a>**A11Y-037** Legal, financial and data submissions can be reversed afterward or reviewed and corrected before they are final
  - Required when `shop` or `payments` or `accounts`, WCAG 2.2 [3.3.4 Error Prevention (Legal, Financial, Data)](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data)
  - Verify (runtime): manual. An order or a change of account data taken to its last step, where it can be reviewed, corrected or canceled. In a store, a quantity changed and an item removed at that step

- <a id="a11y-038"></a>**A11Y-038** `autocomplete` tokens on fields that collect the user's own data
  - Required when `forms` and `personal-data`, WCAG 2.2 [1.3.5 Identify Input Purpose](https://www.w3.org/TR/WCAG22/#identify-input-purpose)
  - Verify (source): manual. The `autocomplete` attribute of each field for a name, an address, an email address or a phone number

### Media, timing, documents and data

- <a id="a11y-039"></a>**A11Y-039** Prerecorded video with sound has captions. Every prerecorded video whose sound does not already convey what is shown has an audio description or a text alternative. Prerecorded audio has a transcript
  - Required when `video` or `audio`, WCAG 2.2 [1.2.1 Audio-only and Video-only (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-only-and-video-only-prerecorded), [1.2.2 Captions (Prerecorded)](https://www.w3.org/TR/WCAG22/#captions-prerecorded) and [1.2.3 Audio Description or Media Alternative (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-description-or-media-alternative-prerecorded)
  - Verify (runtime): manual. Each video played with captions on, and the transcript of each audio item opened

- <a id="a11y-040"></a>**A11Y-040** Prerecorded video has audio description, unless its sound already conveys everything important that is shown
  - Required when `video`, WCAG 2.2 [1.2.5 Audio Description (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-description-prerecorded)
  - Verify (runtime): manual. Each prerecorded video checked for an audio-described version, a description track or a soundtrack that already says what is shown

- <a id="a11y-041"></a>**A11Y-041** Moving or auto-updating content can be paused, where the site has carousels or auto-refresh
  - Required, WCAG 2.2 [2.2.2 Pause, Stop, Hide](https://www.w3.org/TR/WCAG22/#pause-stop-hide)
  - Verify (runtime): manual. Each carousel and auto-updating region, and the control that pauses it

- <a id="a11y-042"></a>**A11Y-042** Time limits can be extended, where the site has timers. A timed `meta refresh` or scripted redirect counts as a time limit
  - Required, WCAG 2.2 [2.2.1 Timing Adjustable](https://www.w3.org/TR/WCAG22/#timing-adjustable)
  - Verify (runtime): manual. Each timed step left to run out, and the warning that offers more time

- <a id="a11y-043"></a>**A11Y-043** Downloadable documents (PDF, office files) are accessible: tagged and readable, or have an HTML equivalent
  - Required when `documents`
  - Verify (runtime): PAC, screen reader

- <a id="a11y-044"></a>**A11Y-044** Data tables have header cells and captions. Charts and maps have a text, table or list equivalent
  - Required when `data-viz`, WCAG 2.2 [1.1.1 Non-text Content](https://www.w3.org/TR/WCAG22/#non-text-content) and [1.3.1 Info and Relationships](https://www.w3.org/TR/WCAG22/#info-and-relationships)
  - Verify (runtime): axe, screen reader

### WCAG 2.2 crosswalk

Every Level A and AA success criterion of WCAG 2.2, with the checks that rest on it. "No check here" means this reference has no check of its own for the criterion. The criterion still applies through the target recorded under [A11Y-001](#a11y-001). The list comes from the W3C's own [data file for WCAG 2.2](https://www.w3.org/WAI/WCAG22/wcag.json), read on December 12, 2026.

| Criterion | Level | Checks |
|---|---|---|
| [1.1.1 Non-text Content](https://www.w3.org/TR/WCAG22/#non-text-content) | A | [A11Y-024](#a11y-024), [A11Y-044](#a11y-044) |
| [1.2.1 Audio-only and Video-only (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-only-and-video-only-prerecorded) | A | [A11Y-039](#a11y-039) |
| [1.2.2 Captions (Prerecorded)](https://www.w3.org/TR/WCAG22/#captions-prerecorded) | A | [A11Y-039](#a11y-039) |
| [1.2.3 Audio Description or Media Alternative (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-description-or-media-alternative-prerecorded) | A | [A11Y-039](#a11y-039) |
| [1.2.4 Captions (Live)](https://www.w3.org/TR/WCAG22/#captions-live) | AA | No check here |
| [1.2.5 Audio Description (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-description-prerecorded) | AA | [A11Y-040](#a11y-040) |
| [1.3.1 Info and Relationships](https://www.w3.org/TR/WCAG22/#info-and-relationships) | A | [A11Y-015](#a11y-015), [A11Y-044](#a11y-044) |
| [1.3.2 Meaningful Sequence](https://www.w3.org/TR/WCAG22/#meaningful-sequence) | A | No check here |
| [1.3.3 Sensory Characteristics](https://www.w3.org/TR/WCAG22/#sensory-characteristics) | A | No check here |
| [1.3.4 Orientation](https://www.w3.org/TR/WCAG22/#orientation) | AA | [A11Y-022](#a11y-022) |
| [1.3.5 Identify Input Purpose](https://www.w3.org/TR/WCAG22/#identify-input-purpose) | AA | [A11Y-038](#a11y-038) |
| [1.4.1 Use of Color](https://www.w3.org/TR/WCAG22/#use-of-color) | A | [A11Y-027](#a11y-027) |
| [1.4.2 Audio Control](https://www.w3.org/TR/WCAG22/#audio-control) | A | No check here |
| [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG22/#contrast-minimum) | AA | [A11Y-026](#a11y-026) |
| [1.4.4 Resize Text](https://www.w3.org/TR/WCAG22/#resize-text) | AA | [A11Y-030](#a11y-030), [HEAD-003](#head-003) |
| [1.4.5 Images of Text](https://www.w3.org/TR/WCAG22/#images-of-text) | AA | [A11Y-025](#a11y-025) |
| [1.4.10 Reflow](https://www.w3.org/TR/WCAG22/#reflow) | AA | [A11Y-029](#a11y-029) |
| [1.4.11 Non-text Contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast) | AA | [A11Y-026](#a11y-026) |
| [1.4.12 Text Spacing](https://www.w3.org/TR/WCAG22/#text-spacing) | AA | [A11Y-031](#a11y-031) |
| [1.4.13 Content on Hover or Focus](https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus) | AA | [A11Y-023](#a11y-023) |
| [2.1.1 Keyboard](https://www.w3.org/TR/WCAG22/#keyboard) | A | [TASK-002](#task-002) tests every task by keyboard alone, and [A11Y-004](#a11y-004) with screen readers |
| [2.1.2 No Keyboard Trap](https://www.w3.org/TR/WCAG22/#no-keyboard-trap) | A | [A11Y-012](#a11y-012) |
| [2.1.4 Character Key Shortcuts](https://www.w3.org/TR/WCAG22/#character-key-shortcuts) | A | No check here |
| [2.2.1 Timing Adjustable](https://www.w3.org/TR/WCAG22/#timing-adjustable) | A | [A11Y-042](#a11y-042) |
| [2.2.2 Pause, Stop, Hide](https://www.w3.org/TR/WCAG22/#pause-stop-hide) | A | [A11Y-041](#a11y-041) |
| [2.3.1 Three Flashes or Below Threshold](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold) | A | [A11Y-032](#a11y-032) |
| [2.4.1 Bypass Blocks](https://www.w3.org/TR/WCAG22/#bypass-blocks) | A | [A11Y-010](#a11y-010) |
| [2.4.2 Page Titled](https://www.w3.org/TR/WCAG22/#page-titled) | A | [A11Y-014](#a11y-014), [HEAD-004](#head-004) |
| [2.4.3 Focus Order](https://www.w3.org/TR/WCAG22/#focus-order) | A | [A11Y-013](#a11y-013), [A11Y-014](#a11y-014) |
| [2.4.4 Link Purpose (In Context)](https://www.w3.org/TR/WCAG22/#link-purpose-in-context) | A | [A11Y-028](#a11y-028) |
| [2.4.5 Multiple Ways](https://www.w3.org/TR/WCAG22/#multiple-ways) | AA | [UX-006](#ux-006) and [PAGE-007](#page-007), in part |
| [2.4.6 Headings and Labels](https://www.w3.org/TR/WCAG22/#headings-and-labels) | AA | [A11Y-015](#a11y-015) |
| [2.4.7 Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible) | AA | [A11Y-011](#a11y-011) |
| [2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum) | AA | [A11Y-011](#a11y-011) |
| [2.5.1 Pointer Gestures](https://www.w3.org/TR/WCAG22/#pointer-gestures) | A | [A11Y-021](#a11y-021) |
| [2.5.2 Pointer Cancellation](https://www.w3.org/TR/WCAG22/#pointer-cancellation) | A | No check here |
| [2.5.3 Label in Name](https://www.w3.org/TR/WCAG22/#label-in-name) | A | [A11Y-018](#a11y-018) |
| [2.5.4 Motion Actuation](https://www.w3.org/TR/WCAG22/#motion-actuation) | A | No check here |
| [2.5.7 Dragging Movements](https://www.w3.org/TR/WCAG22/#dragging-movements) | AA | [A11Y-021](#a11y-021) |
| [2.5.8 Target Size (Minimum)](https://www.w3.org/TR/WCAG22/#target-size-minimum) | AA | [A11Y-020](#a11y-020) |
| [3.1.1 Language of Page](https://www.w3.org/TR/WCAG22/#language-of-page) | A | [HEAD-001](#head-001) |
| [3.1.2 Language of Parts](https://www.w3.org/TR/WCAG22/#language-of-parts) | AA | [A11Y-016](#a11y-016) |
| [3.2.1 On Focus](https://www.w3.org/TR/WCAG22/#on-focus) | A | No check here |
| [3.2.2 On Input](https://www.w3.org/TR/WCAG22/#on-input) | A | No check here |
| [3.2.3 Consistent Navigation](https://www.w3.org/TR/WCAG22/#consistent-navigation) | AA | No check here |
| [3.2.4 Consistent Identification](https://www.w3.org/TR/WCAG22/#consistent-identification) | AA | No check here |
| [3.2.6 Consistent Help](https://www.w3.org/TR/WCAG22/#consistent-help) | A | [A11Y-035](#a11y-035) |
| [3.3.1 Error Identification](https://www.w3.org/TR/WCAG22/#error-identification) | A | [A11Y-033](#a11y-033) |
| [3.3.2 Labels or Instructions](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | A | [A11Y-033](#a11y-033) |
| [3.3.3 Error Suggestion](https://www.w3.org/TR/WCAG22/#error-suggestion) | AA | [A11Y-033](#a11y-033) |
| [3.3.4 Error Prevention (Legal, Financial, Data)](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data) | AA | [A11Y-037](#a11y-037) |
| [3.3.7 Redundant Entry](https://www.w3.org/TR/WCAG22/#redundant-entry) | A | [A11Y-034](#a11y-034) |
| [3.3.8 Accessible Authentication (Minimum)](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum) | AA | [A11Y-036](#a11y-036) |
| [4.1.2 Name, Role, Value](https://www.w3.org/TR/WCAG22/#name-role-value) | A | [A11Y-017](#a11y-017) |
| [4.1.3 Status Messages](https://www.w3.org/TR/WCAG22/#status-messages) | AA | [A11Y-019](#a11y-019) |

### Related

- [PAGE-006](#page-006) holds the accessibility statement and its feedback route, [PAGE-012](#page-012) a fuller statement on a page of its own and [PAGE-013](#page-013) the service information the European Accessibility Act asks for
- [HEAD-001](#head-001) declares the page language and direction, and [HEAD-003](#head-003) keeps zoom available
- [PRIV-014](#priv-014) holds keyboard and screen-reader access to the consent mechanism
- Editor's notes (opinion): [Universal and inclusive](#universal-and-inclusive)
- Evidence for these checks: [Evidence: topic modules, part 1](reference/evidence-topics-1.md#accessibility)


## Internationalization and localization

Languages, regions and formats. The first section applies to every site, in one language or many. The second applies where the site has more than one language. Which languages and regions belong to the universal experience, and which are inclusive layers, is decided with [PROJ-015](#proj-015).

### Every site

- <a id="i18n-001"></a>**I18N-001** Target languages and regions are decided, along with who translates, who reviews and how updates propagate
  - Recommended
  - Verify (records): the decision, with the people named for translation and review

- <a id="i18n-002"></a>**I18N-002** Dates, numbers, currencies, plurals, sorting and time zones are formatted per locale (`Intl` APIs). No all-numeric date appears in prose where day and month could be swapped
  - Recommended
  - Verify (runtime): a page with dates, prices and a sorted list, viewed in each target locale

- <a id="i18n-003"></a>**I18N-003** Forms do not assume one culture's names, addresses, postal codes or phone formats
  - Required when `forms`
  - Verify (runtime): each form filled with a single-word name, a long name, an address without a postal code and a foreign phone number

- <a id="i18n-004"></a>**I18N-004** Text input works with input method editors: Enter during composition does not submit a form or search, and suggestions wait for the composed text
  - Recommended
  - Verify (runtime): a search and a form filled with an input method editor for Japanese or Chinese

- <a id="i18n-005"></a>**I18N-005** Where the site stores or compares identifiers people type (usernames, email addresses, codes), each field has a documented rule, applied alike at sign-up, sign-in, recovery and uniqueness checks. Values are stored as typed. The comparison key applies Unicode normalization (NFC) and lowercases the domain of an email address. Case folding of a username, a code or the local part of an email address is a recorded decision for that field: a mail server may treat local parts as case-sensitive (RFC 5321), and a fold can merge two accounts
  - Required
  - Verify (records, runtime): the written rule for each field, and two values that differ only by case or by Unicode form, tried at sign-up and at sign-in

- <a id="i18n-020"></a>**I18N-020** Where the site checks tokens and keys it issued (reset links, codes, API keys), they are compared exactly. A password with Unicode characters is normalized to NFC before hashing ([NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html))
  - Required
  - Verify (runtime): a reset token or an API key tried with the case of one character changed

- <a id="i18n-006"></a>**I18N-006** Fonts cover every script used
  - Recommended
  - Verify (runtime): a page in each script, with no fallback glyphs or empty boxes

- <a id="i18n-007"></a>**I18N-007** Layouts survive text expansion, RTL scripts and long words (logical CSS properties)
  - Recommended
  - Verify (runtime): each template with long words and long strings, and in a right-to-left script where one is used

- <a id="i18n-008"></a>**I18N-008** No customer from another EU country is blocked from a store or redirected without consent because of nationality or place of residence, unless the law requires it
  - Required when `eu` and `shop`, [EU Geo-blocking Regulation](#eu-geo-blocking-regulation-regulation-eu-2018302)
  - Verify (runtime): the store visited and an order begun from another member state, with no block and no forced redirect

### Sites in more than one language

- <a id="i18n-009"></a>**I18N-009** Internationalization engineering, translation, cultural adaptation (transcreation) and in-context review by fluent reviewers are budgeted separately
  - Recommended when `multilingual`
  - Verify (records): the budget lines for each

- <a id="i18n-010"></a>**I18N-010** In-house, freelance or localization-service translators share a glossary, locale style guidance and update ownership
  - Recommended when `multilingual`
  - Verify (records): the glossary, the style guidance for each locale and the owner of updates

- <a id="i18n-011"></a>**I18N-011** URL strategy per locale is chosen (subdirectory, subdomain or ccTLD) ([Google Search Central: Multi-regional and multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites))
  - Recommended when `multilingual`
  - Verify (records, live): the recorded choice, and the address of the same page in each locale

- <a id="i18n-012"></a>**I18N-012** Users choose their language explicitly, and the choice is remembered. The site never auto-redirects solely on IP or `Accept-Language`
  - Recommended when `multilingual`
  - Verify (live, runtime): `curl -sI -H 'Accept-Language: de'` on a page in another language, a request from an address in another country and a second visit after a choice

- <a id="i18n-013"></a>**I18N-013** The switcher names each language in that language and lands on the equivalent page
  - Recommended when `multilingual`
  - Verify (runtime): the switcher used from a deep page in each locale

- <a id="i18n-014"></a>**I18N-014** Language is separate from country, currency and delivery region: no flags for languages
  - Recommended when `multilingual`
  - Verify (runtime): the language switcher, and the separate controls for country and currency

- <a id="i18n-015"></a>**I18N-015** Interface strings are externalized whole, alt text, metadata, emails and error messages included. No sentence is built by joining fragments, and plurals, gender and word order go through a message format (ICU MessageFormat)
  - Recommended when `multilingual`
  - Verify (source): the string files, and a search of the code for strings joined in place

- <a id="i18n-016"></a>**I18N-016** Untranslated content has a stated fallback, and mixed-language pages stay out of the index
  - Recommended when `multilingual`
  - Verify (live): a page with no translation, its fallback and its `robots` value

- <a id="i18n-017"></a>**I18N-017** Metadata, alt text, share tags, structured data, legal pages, forms and imagery are localized and culturally appropriate
  - Recommended when `multilingual`
  - Verify (live, records): the `<head>`, the share preview, a form, the alt text and the imagery of each locale, with the notes of a fluent reviewer

- <a id="i18n-018"></a>**I18N-018** Machine translation is reviewed by a fluent person before it is published. A page published without that review says it was machine-translated
  - Recommended when `multilingual`
  - Verify (records): the reviewer of each machine-translated page, and the disclosure where one is given

- <a id="i18n-019"></a>**I18N-019** Pseudo-localization is used to test before real translations arrive
  - Recommended when `multilingual`
  - Verify (source): the pseudo-locale build and its test run

### Related

- [HEAD-001](#head-001) declares the language and direction of every page, and [A11Y-016](#a11y-016) marks language changes within a page
- [HEAD-009](#head-009) links the alternates of each page with `hreflang`
- Evidence for these checks: [Evidence: topic modules, part 1](reference/evidence-topics-1.md#internationalization-and-localization)


## Client and performance

How the site behaves across devices, browsers and connections, how fast it loads and what it costs to load.

### Principles

- The site is agnostic to device, input method (touch, mouse, keyboard, voice) and browser, including the in-app browsers of social and messaging apps
- Images, fonts and media are optimized, responsive and served in modern formats

### Client agnosticism and resilience

- <a id="clnt-001"></a>**CLNT-001** The site is responsive and adapts to any screen size, orientation and zoom level
  - Required
  - Verify (runtime): each template at 320 CSS px, on a tablet and on a wide screen, in both orientations and at 200% zoom

- <a id="clnt-002"></a>**CLNT-002** A written browser support policy exists before build starts (e.g. [Baseline](https://web.dev/baseline) Widely available plus named exceptions)
  - Recommended
  - Verify (records): the policy, dated before the build, and the test matrix that follows from it

- <a id="clnt-003"></a>**CLNT-003** [Progressive enhancement](https://developer.mozilla.org/en-US/docs/Glossary/Progressive_Enhancement): core content works without JavaScript where feasible, and enhancements are feature-detected. Tasks that require JavaScript have a clear capability message and an accessible alternative where needed
  - Recommended
  - Verify (runtime): disable JavaScript and test the intended fallback

- <a id="clnt-004"></a>**CLNT-004** The site degrades gracefully on older browsers and on slow, flaky or offline connections
  - Recommended
  - Verify (runtime): the oldest browser in the support policy, then a throttled and an interrupted connection

- <a id="clnt-005"></a>**CLNT-005** Where the site accepts changes offline, they are queued, shown as pending and sent in order when the connection returns. A conflict with newer data on the server is shown to the user, not resolved silently
  - Recommended when `pwa`
  - Verify (runtime): a change made offline and then synchronized, and the same record changed on two devices

- <a id="clnt-006"></a>**CLNT-006** Third-party failure leaves unrelated content usable, preserves recoverable input and gives dependent tasks a recovery path
  - Recommended when `third-party`
  - Verify (runtime, records): block each dependency and test, then run the core tasks with a common content blocker on. The uptime record of each integration

- <a id="clnt-007"></a>**CLNT-007** A script error in one component does not blank the page: the failure is contained, reported and offers a way to recover
  - Recommended
  - Verify (runtime): an error forced in one component, with the rest of the page still usable

- <a id="clnt-008"></a>**CLNT-008** In views that update from requests, a response that arrives late cannot overwrite newer input or newer results. A change shown before the server confirms it is rolled back, and the user is told, when the request fails
  - Recommended
  - Verify (runtime): two requests answered out of order under network throttling, and a save forced to fail

- <a id="clnt-009"></a>**CLNT-009** Features the browser brings keep working: page translation, reader mode, find-in-page, password managers and autofill. Text that must stay verbatim, such as code and product names, carries `translate="no"`
  - Recommended
  - Verify (runtime): each feature tried on a content page and on a form

- <a id="clnt-010"></a>**CLNT-010** User preferences are respected through media queries: reduced motion and `forced-colors`
  - Required
  - Verify (runtime): each preference emulated in DevTools → Rendering, with every task still possible

- <a id="clnt-011"></a>**CLNT-011** User preferences (color scheme, contrast) and device capabilities (`hover`, `pointer`) are respected through media queries, plus `print` where pages are likely to be printed
  - Recommended
  - Verify (runtime): each preference emulated in DevTools → Rendering, and a print preview

- <a id="clnt-012"></a>**CLNT-012** Reduced transparency (`prefers-reduced-transparency`) is respected. Chromium supports it, and Firefox only [behind a preference](https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Experimental_features), so it is [not Baseline](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-transparency). A browser without it does not match the query
  - Recommended
  - Verify (runtime): the preference emulated in a Chromium browser

- <a id="clnt-013"></a>**CLNT-013** A reduced-data preference is honored where the browser sends one ([`Save-Data`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data))
  - Recommended
  - Verify (live, runtime): the weight and the number of requests of a page loaded with and without `Save-Data: on`

- <a id="clnt-014"></a>**CLNT-014** Logical properties, container queries, `clamp()`, `dvh`/`svh`, safe-area insets, `@supports`, per support policy
  - Recommended
  - Verify (source): the stylesheets, against the browser support policy

### Performance targets

- <a id="perf-001"></a>**PERF-001** The targets are the [Core Web Vitals](https://web.dev/articles/vitals) "good" field thresholds at the 75th percentile, assessed separately for mobile and desktop: LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1. [Time to first byte](https://web.dev/articles/ttfb) of 0.8 s or less is the usual diagnostic target behind LCP. Field performance is recorded as not verified until measured
  - Recommended
  - Verify (records, live): the field data of the Chrome UX Report or of the site's own real-user measurement. For time to first byte, `curl -s -o /dev/null -w '%{time_starttransfer}'` from the audience's regions

- <a id="perf-002"></a>**PERF-002** Repeatable lab and interaction tests serve as diagnostics before enough field data exists, run with the consent banner, tag manager and chat widget loaded as visitors get them
  - Recommended
  - Verify (runtime): a recorded lab run of each key template, with the tool and browser version, throttling, cache, sign-in and consent state written down

- <a id="perf-003"></a>**PERF-003** Key interactions (menu, search, form submit) respond within 200 ms at 4× CPU throttle. This is a lab check, not the INP field threshold: real-user INP is the final test
  - Recommended
  - Verify (runtime): [DevTools Performance](https://developer.chrome.com/docs/devtools/performance/overview) (live LCP, INP and CLS, with CPU and network throttling, beside Chrome UX Report field data where enabled)

- <a id="perf-004"></a>**PERF-004** Performance budgets are set by the project for each resource class (scripts, styles, images, fonts, third parties) and checked before release, automatically where practical (e.g. Lighthouse CI budgets)
  - Recommended
  - Verify (source, records): the budget file, and the last run against it

### Front-end code and delivery

- <a id="perf-005"></a>**PERF-005** Front-end code carries no library or framework the site does not use, leaks no memory and hydrates only what is interactive
  - Recommended
  - Verify (source, runtime): a bundle analysis, and a heap snapshot after repeated navigation

- <a id="perf-006"></a>**PERF-006** Scripts `defer`/`type="module"`. No render-blocking third parties. Render-blocking resources are minimized
  - Recommended
  - Verify (source, runtime): the script tags in the `<head>`, and the render-blocking requests in a performance trace. No synchronous XHR, `document.write` or chained CSS `@import`

- <a id="perf-007"></a>**PERF-007** Long main-thread tasks are minimized
  - Recommended
  - Verify (runtime): the long tasks in a DevTools Performance trace

- <a id="perf-008"></a>**PERF-008** Rendering does not wait on real-time calls to other services where content can be prebuilt or cached
  - Recommended
  - Verify (source, runtime): the requests a page makes before its first render

- <a id="perf-009"></a>**PERF-009** Text assets are compressed: Brotli (precompressed) + zstd + gzip fallback
  - Recommended
  - Verify (live): `curl -sI -H 'Accept-Encoding: br'`, then the same with `zstd` and with `gzip`, or a `GET` where a `HEAD` response does not show the encoding

- <a id="perf-010"></a>**PERF-010** Text assets are minified. Tree-shake, code-split, remove unused CSS
  - Recommended
  - Verify (source): the build configuration and the size of the built files, with build targets that follow the written support policy ([CLNT-002](#clnt-002))

- <a id="perf-011"></a>**PERF-011** Source maps: public on purpose, uploaded privately to error monitoring or not deployed. A decision to record. A public map can expose the original source and its comments
  - Recommended
  - Verify (live, records): a request for a `.map` file, against the recorded decision

### Images, icons and media

- <a id="perf-012"></a>**PERF-012** AVIF (or WebP). JPEG/PNG fallback via `<picture>` where the support policy or non-browser clients (feeds, email) need one. JPEG XL optional. AVIF has been [Baseline Widely available since July 2026](https://webstatus.dev/features/avif). With no fallback, an unsupported client shows the alt text or a broken image
  - Recommended
  - Verify (live): the formats of the images a page serves

- <a id="perf-013"></a>**PERF-013** `srcset` on images, with `sizes` where `srcset` lists widths
  - Recommended
  - Verify (source, runtime): the image markup, and the file chosen at a narrow and a wide viewport

- <a id="perf-014"></a>**PERF-014** `width`/`height` on images, video, iframes, so media that loads late does not shift the layout
  - Recommended
  - Verify (source): the markup of each template

- <a id="perf-015"></a>**PERF-015** LCP image eager + `fetchpriority="high"`. Images below the first screen `loading="lazy" decoding="async"`
  - Recommended
  - Verify (source, runtime): the LCP element named by DevTools and its attributes, and the `loading` attribute of images below the first screen

- <a id="perf-016"></a>**PERF-016** SVG files are optimized with SVGO or a similar tool
  - Recommended
  - Verify (source): the build step that runs it

- <a id="perf-017"></a>**PERF-017** Icons from one source: inline SVG components, or a same-origin `<symbol>` sprite (`<use href="/sprite.[hash].svg#id">`). External `<use>` fails cross-origin. `viewBox` per symbol. Decorative icons `aria-hidden="true"`
  - Recommended
  - Verify (source): the icon component or the sprite

- <a id="perf-018"></a>**PERF-018** Video: `poster`, `preload="none"`, `<track>` captions
  - Recommended when `video`
  - Verify (source): the `<video>` markup

- <a id="perf-019"></a>**PERF-019** Video longer than a short clip is streamed at adaptive bitrate (for example HLS or DASH), not served as one large file
  - Recommended when `video`
  - Verify (runtime): the requests a long video makes on a throttled connection

### Fonts

- <a id="perf-020"></a>**PERF-020** Where the font's license allows it ([LEGAL-006](#legal-006)): self-hosted WOFF2, subset (pyftsubset/glyphhanger) + `unicode-range`, `font-display: swap`, preload 1–2 files with `crossorigin` ([web.dev: Best practices for fonts](https://web.dev/articles/font-best-practices)). Without `crossorigin` a preloaded font is [fetched twice](https://web.dev/articles/preload-critical-assets)
  - Recommended when `web-fonts`
  - Verify (live, runtime, source): the font requests in the DevTools Network panel, each fetched once from the site's own origin, and the `@font-face` rules for `unicode-range` and `font-display`

- <a id="perf-021"></a>**PERF-021** Fallback metric overrides (`size-adjust`, `ascent-override`)
  - Recommended when `web-fonts`
  - Verify (source, runtime): the `@font-face` rules, and the layout shift when the web font arrives

### Sustainability

- <a id="sust-001"></a>**SUST-001** Page weight and request counts are budgeted as a proxy for energy use ([W3C Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/))
  - Recommended
  - Verify (records): the budget for each template, and the measured weight and request count

- <a id="sust-002"></a>**SUST-002** Hosting uses verified renewable energy where possible
  - Recommended
  - Verify (records): the host's published evidence for its energy claim

- <a id="sust-003"></a>**SUST-003** Media and compute-heavy features, AI calls included, are used deliberately (no autoplay video backgrounds by default)
  - Recommended
  - Verify (live, records): each heavy feature on the site, and the reason recorded for it

- <a id="sust-004"></a>**SUST-004** Unused pages, assets, scripts and data are deleted rather than accumulated
  - Recommended
  - Verify (source, records): the date and result of the last cleanup

- <a id="sust-005"></a>**SUST-005** The W3C Web Sustainability Guidelines are consulted
  - Recommended
  - Verify (records): the review of the site against the guidelines

### Related

- [CACHE-001](#cache-001) and [CACHE-002](#cache-002) set the caching of hashed assets and HTML, and [CACHE-005](#cache-005) keeps pages eligible for the back/forward cache
- [SEC-004](#sec-004) holds Subresource Integrity on third-party scripts and styles
- [PRIV-024](#priv-024) and [PRIV-025](#priv-025) strip metadata from published images and documents
- [HEAD-010](#head-010) and [HEAD-011](#head-011) hold preload, preconnect and Speculation Rules
- Evidence for these checks: [Evidence: topic modules, part 1](reference/evidence-topics-1.md#client-and-performance)


## Security

The security of the site, its accounts and its build pipeline. It also holds the headers every response carries. Checks for custom server code and stored data are in [Application and data](#application-and-data).

### Principles

- The architecture minimizes attack surface (e.g. SSG)
- Forms are protected from abuse without punishing humans (see [Forms and email](#forms-and-email))

### Site and accounts

- <a id="sec-001"></a>**SEC-001** A brief threat model (assets, likely attackers, abuse cases) sets how deep the controls below go
  - Recommended
  - Verify (records): the written threat model

- <a id="sec-002"></a>**SEC-002** Sensitive data is protected in transit and at rest
  - Required
  - Verify (live, records): TLS on every endpoint that carries it, and the encryption setting of each store that holds it

- <a id="sec-003"></a>**SEC-003** HTTPS everywhere (TLS 1.2 minimum, 1.3 preferred) with automated certificate renewal
  - Required
  - Verify (live, records): a TLS scan of each production hostname (apex and www included where used), and the renewal setting at the host or certificate authority

- <a id="sec-004"></a>**SEC-004** Third-party code is minimized, pinned, audited and integrity-checked: Subresource Integrity (`integrity` + `crossorigin`) on third-party scripts and styles served at a pinned version. A script that its vendor changes in place cannot carry a fixed hash, because the browser refuses a file that does not match it: its origin is allowed in the CSP and the script is inventoried ([PAY-003](#pay-003) on a payment page). The baseline CSP ([HDR-001](#hdr-001)) allows no script or style from another origin. Self-host where possible
  - Required
  - Verify (source): the lockfile, the dependency audit, the `integrity` attributes on third-party assets and the inventory of scripts that cannot carry one

- <a id="sec-005"></a>**SEC-005** All accounts (registrar, DNS, host, CMS, analytics, repo) use MFA, least privilege and a shared password manager
  - Required
  - Verify (records): the sign-in and role settings of each account

- <a id="sec-006"></a>**SEC-006** Account recovery is set up and tested before it is needed: recovery codes are kept offline, and no account's recovery mailbox depends on the domain or DNS that account controls
  - Required
  - Verify (records): each account, its recovery method and the date it was last tested

- <a id="sec-007"></a>**SEC-007** No secrets in the repository, the build output or client-side code. Secret scanning is on
  - Required
  - Verify (source): a secret scan passes on the repository and on the build output

- <a id="sec-008"></a>**SEC-008** Deploy tokens are scoped and can be rotated
  - Required
  - Verify (records): the scope of each token and the steps to rotate it

- <a id="sec-024"></a>**SEC-024** Keys that must ship to the browser (maps, search) are restricted by referrer and API, and a quota caps the use of each API they call
  - Required
  - Verify (records): the restrictions on each key and the quota on each API, at the provider

- <a id="sec-009"></a>**SEC-009** Production has debug modes, default credentials, directory listings and unused endpoints off
  - Required
  - Verify (live): requests for debug routes, a directory path and default logins on the production host. A forced error on production shows no stack trace

- <a id="sec-010"></a>**SEC-010** Admin interfaces are restricted (SSO, MFA or an allowlist)
  - Required
  - Verify (live): the admin address, requested signed out from an outside network

- <a id="sec-011"></a>**SEC-011** Domains and subdomains cannot be taken over (no dangling DNS): no CNAME, MX, NS or SPF include points at a service no longer controlled. A DNS record is removed before the resource it points at is released
  - Required
  - Verify (live, records): a quarterly review in which every record in the zone points at a host, service or account the owner still controls

- <a id="sec-025"></a>**SEC-025** Untrusted data (form input, URL parameters, API responses, content from editors) is encoded for the context it lands in: HTML text, an attribute, a URL, JavaScript or JSON. Automatic escaping in templates and frameworks stays on, and each place that inserts raw HTML takes only sanitized content ([CONT-014](#cont-014))
  - Required, [OWASP ASVS 5.0.0 (1.2.1 to 1.2.3, 1.3.1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md)
  - Verify (source, runtime): the code that bypasses escaping (`innerHTML`, `dangerouslySetInnerHTML`, raw template output), and test strings with markup and quotes in each field and parameter that is shown back

### Endpoints

- <a id="sec-012"></a>**SEC-012** Endpoints that run code (forms, functions, APIs, logins) are rate limited and sit behind DDoS protection, with a WAF where the host offers one. Rapid repeat submissions are throttled or challenged ([OWASP Bot Management and Anti-Automation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.html))
  - Required
  - Verify (live, records): rapid repeat requests are throttled, and the protection is on at the host

- <a id="sec-013"></a>**SEC-013** An origin behind a CDN or WAF accepts traffic only from it
  - Required
  - Verify (live): a request sent straight to the origin address is refused

- <a id="sec-014"></a>**SEC-014** Endpoints that spend money or reputation per request (payment attempts, SMS and email sends, AI calls, on-demand image transforms) have per-visitor and per-destination limits, a challenge after repeated failures and billing alerts. Card testing and SMS pumping target these endpoints
  - Required
  - Verify (runtime, records): repeated attempts meet the limit and then the challenge, and the billing alerts are set

- <a id="sec-015"></a>**SEC-015** Image transforms accept only listed sources and sizes
  - Required
  - Verify (live): a request for an unlisted source or size is refused

### Build pipeline

The build pipeline resists supply-chain attacks.

- <a id="sec-016"></a>**SEC-016** Dependency install scripts run only when reviewed, and new package versions wait out a cooldown
  - Recommended
  - Verify (source): the package manager configuration

- <a id="sec-017"></a>**SEC-017** CI actions and base images are pinned by commit or digest
  - Recommended
  - Verify (source): the workflow and image definitions

- <a id="sec-018"></a>**SEC-018** CI tokens are least-privilege, and builds triggered by untrusted pull requests get no secrets and cannot write shared caches
  - Required
  - Verify (source, records): the workflow permissions and the CI settings for pull requests from forks

- <a id="sec-019"></a>**SEC-019** Provenance is checked where available
  - Recommended
  - Verify (source): the verification step in the install or build

- <a id="sec-020"></a>**SEC-020** Packages an AI tool suggests are confirmed to be the intended, established project (publisher, source repository, age and usage) before install (slopsquatting)
  - Required
  - Verify (source, records): each dependency added with AI help, against its registry page

- <a id="sec-021"></a>**SEC-021** A software bill of materials (SPDX or CycloneDX) is produced where buyers or regulation ask for one
  - Recommended
  - Verify (source): the generated file and the build step that makes it

### Vulnerabilities

- <a id="sec-022"></a>**SEC-022** Security advisories have a named owner and fix deadlines set by severity, exposure and known exploitation. Urgent fixes or mitigations skip the update cycle and the dependency cooldown, and the fix is confirmed on the deployed site
  - Required
  - Verify (records): the owner, the written deadlines and the last urgent fix, confirmed on the live site

- <a id="sec-023"></a>**SEC-023** Vulnerabilities can be reported: `/.well-known/security.txt` carries the required `Contact:` and `Expires:` fields, with `Expires:` less than a year ahead recommended, plus `Canonical:` and `Preferred-Languages:`. The file is renewed before it expires
  - Recommended
  - Verify (live): `/.well-known/security.txt` answers, and its `Expires` date is ahead

### Response headers

Security headers are set on pages, the 404 and assets. The values are a baseline for a static site with no third parties. An inline script or style, a third-party embed or a form that posts to another origin needs a wider policy. Deploy the policy as Report-Only first. `upgrade-insecure-requests` is ignored in Report-Only mode, so test it separately. A site that renders per request or builds HTML in the browser should use a nonce- or hash-based strict CSP, with Trusted Types where scripts write HTML.

- <a id="hdr-001"></a>**HDR-001** `Content-Security-Policy`: `default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests`
  - Required
  - Verify (live, runtime): `curl -sI`, then the DevTools Issues panel on each page tested

- <a id="hdr-002"></a>**HDR-002** `Strict-Transport-Security`: ramp `max-age` 300 → 604800 → 2592000, waiting out each stage and watching for failures ([hstspreload.org](https://hstspreload.org/)). Then `max-age=63072000`, with `includeSubDomains` only once every subdomain serves HTTPS, internal and third-party hosts included
  - Required
  - Verify (live): `curl -sI`

- <a id="hdr-003"></a>**HDR-003** HSTS `preload`: add `preload`, then submit to [hstspreload.org](https://hstspreload.org/). [Removal takes months](https://hstspreload.org/removal/)
  - Recommended when `hsts-preload`
  - Verify (live): `curl -sI`, and the status of the domain at hstspreload.org

- <a id="hdr-004"></a>**HDR-004** `X-Content-Type-Options`: `nosniff`
  - Required
  - Verify (live): `curl -sI` on a page, a script, a style sheet and a missing asset, each answering with its true media type

- <a id="hdr-005"></a>**HDR-005** `Referrer-Policy`: `strict-origin-when-cross-origin`
  - Recommended
  - Verify (live): `curl -sI`

- <a id="hdr-006"></a>**HDR-006** `Permissions-Policy`: `camera=(), microphone=(), geolocation=(), payment=(), usb=()` for features the site does not use. An empty list also disables the feature on the page itself ([MDN: Permissions Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Permissions_Policy)). A page whose payment step uses the Payment Request API, directly or inside a provider's cross-origin iframe, allows `payment` for the origins involved, with `allow="payment"` on that iframe
  - Recommended
  - Verify (live): `curl -sI`

- <a id="hdr-007"></a>**HDR-007** `Cross-Origin-Opener-Policy`: `same-origin` (`same-origin-allow-popups` where OAuth or payment popups are used)
  - Recommended
  - Verify (live): `curl -sI`

- <a id="hdr-008"></a>**HDR-008** `Cross-Origin-Resource-Policy`: `same-origin` (`cross-origin` for embeddable assets)
  - Recommended
  - Verify (live): `curl -sI`

- <a id="hdr-009"></a>**HDR-009** `X-Frame-Options`: `DENY`
  - Recommended
  - Verify (live): `curl -sI`

- <a id="hdr-010"></a>**HDR-010** `Reporting-Endpoints` + CSP `report-to`. Needs a collector
  - Recommended
  - Verify (live, records): `curl -sI`, and a test violation that reaches the collector

- <a id="hdr-011"></a>**HDR-011** `Cross-Origin-Embedder-Policy`: `require-corp`, where the site needs cross-origin isolation
  - Recommended
  - Verify (live): `curl -sI`

- <a id="hdr-012"></a>**HDR-012** `X-Robots-Tag`: `noindex` on PDFs or other non-HTML files that should stay out of search results ([Google Search Central: Robots meta tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)). A file that duplicates an HTML page may instead send `Link: <url>; rel="canonical"` naming that page ([Google Search Central: Canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls))
  - Recommended
  - Verify (live): `curl -sI` on one such file

- <a id="hdr-013"></a>**HDR-013** `X-XSS-Protection`. A platform that adds it and cannot drop it sends `0`
  - Omit
  - Verify (live): `curl -sI`

- <a id="hdr-014"></a>**HDR-014** No version-leaking `Server`/`X-Powered-By`
  - Recommended
  - Verify (live): `curl -sI`

- <a id="hdr-015"></a>**HDR-015** No [`Set-Cookie`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) where the site has no accounts, sessions or consented trackers
  - Required
  - Verify (live): `curl -sI`

- <a id="hdr-016"></a>**HDR-016** `Set-Cookie` attributes: `Secure` on every cookie, and `SameSite=Lax` or `Strict` by default. A cookie that a documented cross-site sign-in or embed needs may take `SameSite=None; Secure`, with CSRF protection and a test in browsers that block or partition third-party cookies. `HttpOnly` unless a script must read the cookie. Session cookies take the `__Host-` prefix (which needs `Path=/` and no `Domain`) or, when shared across subdomains, `__Secure-` ([MDN: Secure cookie configuration](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/Cookies))
  - Required
  - Verify (live, runtime, records): `curl -sI`, the cookie list in DevTools after signing in, and the recorded reason for each `SameSite=None` cookie

- <a id="hdr-017"></a>**HDR-017** `Access-Control-Allow-Origin` where other origins call the site: an allowlist of exact origins. Never `*` with credentials, and never a request's `Origin` sent back without matching it against the list ([MDN: Access-Control-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin)). Send `Vary: Origin` when the value depends on the request
  - Required
  - Verify (live): `curl -sI` with an `Origin` header that is on the list, and one that is not

- <a id="hdr-018"></a>**HDR-018** The headers are verified on the live host, on a page and on the 404
  - Required
  - Verify (live, runtime): [MDN HTTP Observatory](https://developer.mozilla.org/en-US/observatory/docs/tests_and_scoring) on a page and on the 404, with A+ as the aim for the static baseline and the grade recorded, then `curl -sI` on both. The [DevTools Issues panel](https://developer.chrome.com/docs/devtools/issues) lists CSP, cookie, CORS and mixed-content problems on each page tested

### Related

- [FORM-006](#form-006) and [FORM-007](#form-007) hold spam protection on forms and the other route for a person it wrongly blocks
- [URL-005](#url-005) holds platform hostnames that duplicate the custom domain
- [OPS-005](#ops-005) routes security reports to someone who acts on them, and [OPS-007](#ops-007) holds the incident plan
- [LNCH-023](#lnch-023) confirms on launch day that `/.git/HEAD`, `/.env` and backup files answer `404`
- [Application and data](#application-and-data) holds the checks for custom server code and stored data
- Evidence for these checks: [Evidence: topic modules, part 1](reference/evidence-topics-1.md#security)


## Privacy and legal

What the site collects, what it stores on the device, consent, rights in content and the wording the law governs. [Regulations and standards](#regulations-and-standards) lists what each regime asks and when.

### Inventory and notice

- <a id="priv-001"></a>**PRIV-001** Data collected is inventoried and minimized: what, why, lawful basis, where stored, who processes it, how long it is kept ([ICO: Documentation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/documentation/))
  - Required
  - Verify (records, runtime): the inventory, against what the site, its forms and each third party are seen to collect

- <a id="priv-002"></a>**PRIV-002** The inventory includes what the host and CDN receive and log when they serve each request (IP addresses, where logs are kept), even when the site itself collects nothing
  - Required
  - Verify (records): the host and CDN entries in the inventory, against their logging settings

- <a id="priv-003"></a>**PRIV-003** Data sent server to server (conversion APIs, server-side tagging, CRM and audience uploads, hashed identifiers) is in the inventory and follows the same consent and opt-out state as browser tags, GPC included. Browser inspection cannot see it
  - Required
  - Verify (records): its entry in the inventory, tag server configuration and vendor event logs

- <a id="priv-004"></a>**PRIV-004** Users understand how their data is used, in plain language
  - Required
  - Verify (live, records): the privacy policy, read against the inventory by someone outside the project

- <a id="priv-005"></a>**PRIV-005** Every claim in the privacy policy matches what the served site does (e.g. "no cookies" is checked against real responses), and the policy changes in the same release as the behavior
  - Required
  - Verify (live, runtime, records): each claim against the responses, storage and requests of the served site, and the release that last changed the behavior against the date the policy changed

- <a id="priv-006"></a>**PRIV-006** Host and CDN features that inject scripts or cookies or rewrite served files are inventoried and off unless a recorded decision enables them (Cloudflare [Email Obfuscation](https://developers.cloudflare.com/waf/tools/scrape-shield/email-address-obfuscation/), [Rocket Loader and Web Analytics auto-inject](https://developers.cloudflare.com/rules/configuration-rules/response-body-inspection/), [Zaraz](https://developers.cloudflare.com/zaraz/advanced/load-zaraz-manually/), [bot cookies](https://developers.cloudflare.com/fundamentals/reference/policies-compliances/cloudflare-cookies/), managed `robots.txt` / [Bot Preference Sync](https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/), [Netlify snippets](https://docs.netlify.com/build/post-processing/snippet-injection/))
  - Required
  - Verify (live, records): view source for scripts the build did not ship (on Cloudflare, `cdn-cgi` paths). Diff the served `robots.txt` against the repository copy. The inventory entry and the recorded decision for each feature left on

### Consent

- <a id="priv-007"></a>**PRIV-007** A site that does no non-essential storage, device access or tracking shows no consent banner: none is needed. The claim that it does none is checked, not assumed
  - Recommended
  - Verify (runtime, live, records): DevTools, `curl -sI` and the tracker inventory. Response headers alone do not show pixels or fingerprinting

- <a id="priv-008"></a>**PRIV-008** Consent mechanism is a recorded choice: none needed, a first-party banner or a consent management platform
  - Recommended when `trackers`
  - Verify (records): the decision and its reason

- <a id="priv-009"></a>**PRIV-009** Consent is obtained before non-essential storage or tracking (EU/UK). In the UK, storage or access whose sole purpose is statistics to improve the service or adapting the site's appearance or function to the user needs no consent where the user gets clear information and a simple, free way to object. For statistics, what is collected is shared only with those who help make the improvements
  - Required when `trackers` and (`eu` or `uk`), [ePrivacy Directive and UK PECR](#eprivacy-directive-uk-pecr)
  - Verify (runtime): a first visit with DevTools open shows no non-essential request or storage before a choice. For a UK exception, the information and the way to object

- <a id="priv-010"></a>**PRIV-010** Any consent mechanism blocks non-essential tags until a choice
  - Required when `trackers`
  - Verify (runtime): a first visit with DevTools open, and the tags that load before and after a choice

- <a id="priv-011"></a>**PRIV-011** Consent banner with equal "Reject all"
  - Required when `trackers`
  - Verify (runtime): the first layer of the banner

- <a id="priv-012"></a>**PRIV-012** Consent is as easy to withdraw as to give: the mechanism offers withdrawal through a persistent footer link to change or withdraw consent
  - Required when `trackers`
  - Verify (runtime): the link on every page, and the tags that stop after withdrawal

- <a id="priv-013"></a>**PRIV-013** Choices are recorded with time and banner version
  - Required when `trackers`
  - Verify (records): the stored record of a test choice

- <a id="priv-014"></a>**PRIV-014** The consent mechanism works by keyboard and screen reader
  - Required when `trackers`
  - Verify (runtime): the banner and its settings, by keyboard alone and with a screen reader

- <a id="priv-015"></a>**PRIV-015** A Google-certified consent platform (IAB TCF) is used where AdSense, Ad Manager or AdMob serves personalized ads in the EEA, UK or Switzerland. Without one, Google serves at most non-personalized or limited ads there ([Google AdSense Help](https://support.google.com/adsense/answer/13554116?hl=en))
  - Recommended when `ads`
  - Verify (records, runtime): the platform on Google's certified list, and the consent string sent with ad requests

- <a id="priv-016"></a>**PRIV-016** Consent Mode v2 passes the visitor's choice to Google tags. Google requires the consent signals for measurement, ad personalization and remarketing for visitors in the EEA ([Google Ads Help](https://support.google.com/google-ads/answer/13695607))
  - Recommended when `trackers`
  - Verify (runtime): the consent state sent with each Google tag request, before and after a choice

- <a id="priv-017"></a>**PRIV-017** A hosted consent platform is a third-party script: it joins the inventory and the performance budget
  - Recommended when `trackers`
  - Verify (records): its entry in the third-party inventory and in the budget

- <a id="priv-018"></a>**PRIV-018** Opt-out preference signals (Global Privacy Control) are honored where law requires: honor `Sec-GPC: 1`. [California](#ccpa-as-amended-by-cpra) also requires showing that the opt-out was applied
  - Required when `us`, the state privacy laws listed in [Regulations and standards](#regulations-and-standards)
  - Verify (runtime): a visit with the signal on shows no sale or sharing request and shows the opt-out status

- <a id="priv-019"></a>**PRIV-019** Third-party fonts and embeds are assessed for storage, tracking, personal data and transfers. Gate requests where applicable consent rules require it
  - Required when `third-party`
  - Verify (runtime, records): inspect requests, and read what each provider says it stores and sends

### Device storage

- <a id="priv-020"></a>**PRIV-020** Anything stored on the device (localStorage, IndexedDB, caches) is disclosed and can be cleared by the user
  - Required
  - Verify (runtime, live): DevTools → Application → Storage, against the privacy policy and the control that clears it

- <a id="priv-021"></a>**PRIV-021** The site still works when storage is blocked
  - Recommended
  - Verify (runtime): the core tasks with site storage blocked in the browser

- <a id="priv-022"></a>**PRIV-022** Device storage is never the only copy of something the user would miss: browsers evict it, and [Safari deletes script-written storage](https://webkit.org/tracking-prevention/) after seven days of use without interaction with the site
  - Required
  - Verify (source, runtime): what the site writes to storage, and where else each item is kept

### Sensitive data and files

- <a id="priv-023"></a>**PRIV-023** Sensitive data (health, biometrics, finances, children, precise location) is avoided or specially handled. A page URL or title sent to an analytics or ad vendor can itself reveal it (a condition, a debt, a legal problem)
  - Required when `personal-data` or `analytics` or `ads`
  - Verify (records, runtime): the inventory, and the URLs and titles sent to vendors from pages on sensitive subjects

- <a id="priv-024"></a>**PRIV-024** Published files carry no unintended metadata: location, device and author data are removed from images and documents (ICC color profiles and intended rights fields are kept. Content Credentials are kept where provenance matters)
  - Recommended
  - Verify (live): `exiftool` on a sample of published images and documents

- <a id="priv-025"></a>**PRIV-025** Documents ship without tracked changes, comments, hidden layers or redactions that can be undone
  - Required
  - Verify (live): each published document opened in an editor, with its properties and its redacted passages inspected

### Vendors, requests and retention

- <a id="priv-026"></a>**PRIV-026** Vendors have data-processing agreements (DPAs), and international transfers have a legal basis
  - Required when `personal-data`
  - Verify (records): the agreement and the transfer basis for each vendor in the inventory

- <a id="priv-027"></a>**PRIV-027** Data-subject requests can be fulfilled within legal deadlines: a DSAR process exists, and the privacy policy or the account area names the route
  - Required when `personal-data`
  - Verify (records): the written process, and one test request carried through

- <a id="priv-028"></a>**PRIV-028** There is a breach-response plan
  - Required when `personal-data`
  - Verify (records): the plan, with who is told and by when

- <a id="priv-029"></a>**PRIV-029** A retention schedule sets limits that allow for legal retention duties and holds
  - Recommended when `personal-data`
  - Verify (records): the schedule, with a limit for each kind of data

- <a id="priv-030"></a>**PRIV-030** Scheduled deletion enforces the retention limits and reaches processors, logs and, [on rotation, backups](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure/)
  - Recommended when `personal-data`
  - Verify (records): the deletion job and its last run, and a record past its limit that is gone

- <a id="priv-031"></a>**PRIV-031** High-risk processing gets a data protection impact assessment
  - Required when `personal-data` and (`eu` or `uk`), [GDPR and UK GDPR](#gdpr-uk-gdpr). Recommended otherwise
  - Verify (records): the assessment, or the reason none was needed

- <a id="priv-033"></a>**PRIV-033** Where Quebec's private-sector privacy law applies, a project to acquire, develop or overhaul an information system or an electronic service delivery system that handles personal information gets a privacy impact assessment
  - Required when `personal-data` and `canada`, Quebec's [Act respecting the protection of personal information in the private sector](https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1), section 3.3
  - Verify (records): the assessment for the site project, dated before launch

- <a id="priv-034"></a>**PRIV-034** Where Quebec's private-sector privacy law applies and the site collects personal information with technology that can identify, locate or profile the person, those functions are off until the person turns them on. The person is told first of the technology and how to turn the functions on. Privacy settings that the site offers are at their most protective by default, cookie settings aside
  - Required when `personal-data` and `canada`, Quebec's [Act respecting the protection of personal information in the private sector](https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1), sections 8.1 and 9.1, with section 8.1 as the [Commission d'accès à l'information](https://www.cai.gouv.qc.ca/protection-renseignements-personnels/information-entreprises-privees/collecte-renseignements-personnels_entreprises) reads it
  - Verify (runtime): a first visit, with the identifying, locating and profiling functions off until turned on and the notice shown before collection. The default state of each privacy setting

- <a id="priv-032"></a>**PRIV-032** A DPO or EU/UK representative is appointed where the law requires one
  - Required when `personal-data` and (`eu` or `uk`), [GDPR and UK GDPR](#gdpr-uk-gdpr)
  - Verify (records): the appointment, or the reason none is required

### Rights and licenses

- <a id="legal-001"></a>**LEGAL-001** Each asset has a rights basis, such as ownership, a compatible license or public-domain status
  - Required
  - Verify (records): the rights basis recorded for each image, font, icon, video and text

- <a id="legal-002"></a>**LEGAL-002** Model and property releases are obtained where needed. A license to a photo or video does not by itself clear the people, private property or trademarks shown in it: what it grants and any releases that come with it are checked ([Creative Commons FAQ](https://creativecommons.org/faq/))
  - Required
  - Verify (records): the release on file for each asset that shows a person or private property

- <a id="legal-003"></a>**LEGAL-003** Usage of third-party code, fonts, icons and media is compatible with their licenses, and attribution requirements are met
  - Required
  - Verify (source, live): each license against the use made of it, and the attributions the site shows. A NonCommercial license rules out commercial use, a NoDerivatives license rules out sharing an adapted version, and ShareAlike binds an adaptation. An attribution names the author, the source and the license, the title where one is given (CC licenses before 4.0 require it), and notes any change ([Creative Commons: Recommended practices for attribution](https://wiki.creativecommons.org/Recommended_practices_for_attribution))

- <a id="legal-004"></a>**LEGAL-004** Copyleft terms (GPL, AGPL) in dependencies are checked before adoption
  - Recommended
  - Verify (source): a license scan of the dependency tree

- <a id="legal-005"></a>**LEGAL-005** A rights register records source, creator, license/version, receipt, permitted uses, modifications, attribution, releases and expiry
  - Recommended
  - Verify (records): the register, against a sample of assets on the site. Each entry keeps the license page as it stood when the asset was taken, with the date

- <a id="legal-006"></a>**LEGAL-006** Webfont embedding, self-hosting/subsetting, redistribution and commercial or editorial restrictions are checked
  - Recommended
  - Verify (records): the license terms of each font and each stock asset, against how the site uses it. A font licensed for desktop use may not cover the web or an app. Where a font or asset comes with a subscription, its terms say what may stay in use once the subscription ends

### Content and claims

- <a id="legal-007"></a>**LEGAL-007** Content is not defamatory and does not infringe on anyone's rights (copyright, trademark)
  - Required
  - Verify (records): the review of content before publication, and any complaint received

- <a id="legal-008"></a>**LEGAL-008** The site name, domain and handles are cleared for trademark conflicts first
  - Recommended
  - Verify (records): the trademark searches, with their dates

- <a id="legal-009"></a>**LEGAL-009** Material complies with local law, including consumer protection and advertising rules
  - Required
  - Verify (records): the review of the material against the laws in scope

- <a id="legal-010"></a>**LEGAL-010** Claims about price, environment, health, performance or competitors are substantiated before publication
  - Required
  - Verify (records): the evidence on file for each claim

- <a id="legal-011"></a>**LEGAL-011** Every page carries a copyright notice
  - Recommended
  - Verify (live): the footer of a sample of pages

- <a id="legal-012"></a>**LEGAL-012** Terms that must bind users are accepted by an explicit action, recorded with version and time
  - Recommended
  - Verify (runtime, records): the acceptance step, and the stored record of a test acceptance

### Laws in scope and regulated sectors

- <a id="legal-013"></a>**LEGAL-013** The accessibility and privacy laws that apply are identified by market, sector and audience, not only the WCAG target
  - Required
  - Verify (records): the list of laws in scope, each with its reason and the date it was checked against [Regulations and standards](#regulations-and-standards)

- <a id="legal-014"></a>**LEGAL-014** Regulated sectors (health, finance, legal services, gambling, alcohol, education, public sector, political content) bring their own disclosures and approvals
  - Required when `regulated-sector` or `public-sector`
  - Verify (records, live): the disclosures the sector requires, each found on the site. The approvals on file

- <a id="legal-015"></a>**LEGAL-015** Age-restricted content or goods bring age assurance, and some regimes no longer accept a self-declared age, the [UK Online Safety Act](https://www.legislation.gov.uk/ukpga/2023/50/section/230) among them
  - Required
  - Verify (runtime): the age check met by a first-time visitor, and the method it uses

- <a id="legal-016"></a>**LEGAL-016** Sanctions and export controls decide whether and how any country, person or product must be refused, where the site sells goods or services or offers software or technology for download. A free download can be an export: US rules treat encryption software made available for transfer abroad over the web as exported ([15 CFR 734.17](https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-734/section-734.17))
  - Required
  - Verify (records): the screening rule and where it is applied

- <a id="legal-017"></a>**LEGAL-017** Where business customers ask, security attestations (SOC 2, ISO 27001) and a published subprocessor list with notice of changes are ready
  - Recommended
  - Verify (records, live): the current reports, and the subprocessor page with its change notice

### Legal wording

- <a id="legal-018"></a>**LEGAL-018** Regulated or legally required wording (disclosures, disclaimers, license numbers) is stored once, reviewed by a named person and kept as dated versions. It is used verbatim, never reworded by writers or AI tools
  - Recommended
  - Verify (records, live): the stored text and its reviewer, against the text the site shows

- <a id="legal-019"></a>**LEGAL-019** Legal pages carry an effective date and a change log
  - Recommended
  - Verify (live): each legal page

- <a id="legal-020"></a>**LEGAL-020** Where sector rules govern wording, a compliance writing guide lists mandated text, claims that are banned or need evidence, how prominent and near the claim each disclosure sits, who approves copy before publication and how long the published record is kept (e.g. "fair, clear and not misleading" financial promotions, fair balance for medicines, authorized health claims)
  - Recommended when `regulated-sector`
  - Verify (records): the guide, and the approval record of a recent page

- <a id="legal-021"></a>**LEGAL-021** Legal, consent and safety text is plain and precise, in the sense of ISO 24495 (Part 2 for legal text). The reference asks for short sentences, defined terms used consistently, a summary above long documents and no brand playfulness that could blur a right or an obligation
  - Recommended
  - Verify (live): the legal pages, the consent banner and the safety notices read against those four points

### Related

- [PAGE-004](#page-004), [PAGE-005](#page-005), [PAGE-006](#page-006) and [PAGE-009](#page-009) hold the Privacy Policy, terms, accessibility statement and provider identification pages, and [PAGE-010](#page-010) the cookie policy
- E-commerce, payments, UGC, advertising, children's data and AI features trigger additional obligations (see the [Conditional features](#conditional-features) table)
- [Third parties and analytics](#third-parties-and-analytics) holds the choice of analytics tool and the third-party inventory
- [APP-031](#app-031) strips metadata from the files that users upload
- Evidence for these checks: [Evidence: topic modules, part 1](reference/evidence-topics-1.md#privacy-and-legal)


## Infrastructure

The domain, the hosting, deploys, caching, redirects and DNS. The values are baselines for a static site: test them on your own systems first.

### Principles

- A CDN serves the site where visitors are spread across regions or traffic can spike

### Domain and hosting

- <a id="infra-001"></a>**INFRA-001** An owned domain is registered to the responsible owner or organization, auto-renews and is registrar-locked, with a registry lock where the business depends on it
  - Required when `custom-domain`
  - Verify (records): the registrant, the auto-renew setting and the lock status in the registrar account

- <a id="infra-002"></a>**INFRA-002** Registrant contact details are accurate, since an unanswered verification email can suspend the domain ([ICANN: Registration data accuracy obligations](https://www.icann.org/resources/pages/registration-data-accuracy-obligations-gdpr-2021-06-14-en))
  - Required when `custom-domain`
  - Verify (records): the registrant contact at the registrar, and a message to its mailbox that is read

- <a id="infra-003"></a>**INFRA-003** A hosted subdomain is valid when its limits and exit path fit the project
  - Recommended
  - Verify (records): the recorded limits of the platform and the steps to leave it

- <a id="infra-004"></a>**INFRA-004** Where DNS is controlled, every record is documented with its purpose and owner. The DNS checks below hold how they are protected (DNSSEC, CAA, email authentication)
  - Recommended when `custom-domain`
  - Verify (records): the zone export, with a purpose noted for each record

- <a id="infra-005"></a>**INFRA-005** Hosting fits the rendering model, audience regions and budget, with a stated availability target
  - Recommended
  - Verify (records): the hosting decision and its availability target

- <a id="infra-006"></a>**INFRA-006** The host's hard limits are known before building on it (function duration, payload size, connection count, build minutes)
  - Recommended
  - Verify (records): the limits noted against what the site needs

- <a id="infra-007"></a>**INFRA-007** HTTP/2 or HTTP/3 and IPv6 are on
  - Recommended
  - Verify (live): `curl -sI --http2`, whose status line shows the version agreed (`curl` falls back to HTTP/1.1 without saying so, and HTTP/3 needs a client built for it), and `curl -6` on the hostname

- <a id="infra-008"></a>**INFRA-008** Nothing that must persist lives on an instance's local disk. Uploads, sessions and file-based databases vanish when a serverless or container host replaces the instance
  - Required when `backend`
  - Verify (source, records): where uploads, sessions and databases are written

- <a id="infra-009"></a>**INFRA-009** Usage-priced services (hosting, functions, AI APIs, egress) have budgets, billing alerts and spend caps where offered
  - Required when `usage-priced`
  - Verify (records): the budget, alert and cap set on each service

- <a id="infra-010"></a>**INFRA-010** Each platform (host, CMS, site builder, commerce, authentication) has an exit path: data export and portable content and code
  - Recommended
  - Verify (records): a test export from each platform

- <a id="infra-011"></a>**INFRA-011** Each provider's acceptable-use and restricted-business rules (host, payment processor, email sender, ad network) are checked against the site's content and trade before building on it
  - Recommended
  - Verify (records): the rules read for each provider, with the date

- <a id="infra-012"></a>**INFRA-012** Look-alike and typo domains worth owning are registered or monitored
  - Recommended when `custom-domain`
  - Verify (records): the list of variants, each registered or watched

- <a id="infra-013"></a>**INFRA-013** Role mailboxes (security, privacy, abuse, postmaster) reach a person
  - Recommended when `mail-receive` or `mail-send`
  - Verify (records): a test message to each mailbox, and the person who read it

### Environments and deploys

- <a id="infra-014"></a>**INFRA-014** Environments (local, preview, staging, production) are separated
  - Recommended
  - Verify (records): the environments in use, and what each one is connected to

- <a id="infra-015"></a>**INFRA-015** Non-production is not publicly indexable: staging sits behind auth and sends `X-Robots-Tag: noindex` ([Google Search Central: Block indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing))
  - Required
  - Verify (live): each staging and preview address, requested signed out

- <a id="infra-016"></a>**INFRA-016** Non-production holds no real personal data unless protected like production
  - Required
  - Verify (records): the data in each non-production environment, and who can reach it

- <a id="infra-017"></a>**INFRA-017** Deploys are atomic, with a tested rollback or way forward. The rollback plan is rehearsed
  - Recommended
  - Verify (records): how the host switches releases, and the date and result of the last rollback rehearsal

- <a id="infra-018"></a>**INFRA-018** A release does not break pages already open: the previous build's assets stay reachable or a failed load triggers a reload. Where the site ships code-split JavaScript or client-side routing, the previous build's hashed assets stay reachable, or a failed chunk load triggers a full reload
  - Recommended
  - Verify (runtime): open a page, deploy, then navigate

- <a id="infra-019"></a>**INFRA-019** API and schema changes accept the previous client and in-flight work
  - Recommended when `backend`
  - Verify (runtime): the previous client build run against the new API

- <a id="infra-020"></a>**INFRA-020** Every deploy can be identified on the live site (a build or commit marker)
  - Recommended
  - Verify (live): the marker on the live site against the last deploy

- <a id="infra-021"></a>**INFRA-021** A failed build is noticed: a host may keep serving the previous version, and its alert may be off or reach no one
  - Recommended
  - Verify (records): a deliberately failed build, and the alert it raised

- <a id="infra-022"></a>**INFRA-022** Host configuration (headers, redirects, cache rules, build settings) is documented and kept in the repository where the host allows
  - Recommended
  - Verify (source): the configuration files, against the settings in the host's dashboard

### Caching and cache busting

The values are a baseline for static files. A response that differs per visitor is never `public`.

- <a id="cache-001"></a>**CACHE-001** Hashed assets (`name.[hash].ext`) are cached for a year as immutable: `public, max-age=31536000, immutable` ([MDN: HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching))
  - Recommended
  - Verify (live): `curl -sI` on a hashed asset

- <a id="cache-002"></a>**CACHE-002** HTML is revalidated: `public, max-age=0, must-revalidate` where every visitor gets the same page. `private, no-cache` or `no-store` where they do not
  - Required
  - Verify (live): `curl -sI` on a public page and on a page that differs per visitor

- <a id="cache-003"></a>**CACHE-003** Stable-name root files: `max-age=86400` or less. `?v=2` on share image when changed
  - Recommended
  - Verify (live): `curl -sI` on `robots.txt`, the favicon and the share image

- <a id="cache-004"></a>**CACHE-004** ETag/Last-Modified. Correct `Vary: Accept-Encoding`
  - Recommended
  - Verify (live): `curl -sI`, then a conditional request that answers `304`

- <a id="cache-005"></a>**CACHE-005** Pages are bfcache eligible where every visitor gets the same page (no [`unload` handler](https://web.dev/articles/bfcache), and no [`no-store` that the page does not need](https://developer.chrome.com/docs/web-platform/bfcache-ccns)). Pages that show private data keep `no-store`
  - Recommended
  - Verify (runtime): DevTools → Back/forward cache

- <a id="cache-006"></a>**CACHE-006** Edge cache key, where a CDN caches dynamic or hybrid routes: tracking parameters (`utm_*`, `gclid`, `fbclid`) stay out of the cache key, unless the site changes the page by one
  - Recommended when `dynamic`
  - Verify (live): a URL just cached at an edge, requested again from the same place with a tracking parameter value never used before, which answers as a cache hit

- <a id="cache-007"></a>**CACHE-007** Edge cache key and `Vary`, where a CDN caches dynamic or hybrid routes: any header or cookie that changes the response is in the CDN's cache key or in a `Vary` that the CDN honors. No unkeyed header or parameter can change a cached response (cache poisoning)
  - Required when `dynamic`
  - Verify (live): a request with an altered unkeyed header, then a clean request that gets the unaltered response

- <a id="cache-008"></a>**CACHE-008** The CDN caches by `Cache-Control`, not by file extension: a signed-in request for `/account/x.css` must not leave a private page in the shared cache (web cache deception)
  - Required when `dynamic`
  - Verify (live): that request made signed in, then repeated signed out

- <a id="cache-009"></a>**CACHE-009** Error responses: `404` cached briefly or not at all. `5xx` and maintenance `503` are `no-store`, so an error does not outlive the fault
  - Recommended
  - Verify (live): `curl -sI` on a missing URL and on a forced error

- <a id="cache-010"></a>**CACHE-010** Where a CDN caches HTML, the edge has a lifetime of its own with a purge on publish. It keeps the last good page up while the origin is slow or down. `s-maxage` or `CDN-Cache-Control` (RFC 9213) sets the edge lifetime apart from the browser's. `stale-while-revalidate` and `stale-if-error` (RFC 5861) let a cache serve the last good page for the time they set. They do not combine with the HTML value of [CACHE-002](#cache-002) in one header: a shared cache may not serve a stale response that carries `must-revalidate` or `s-maxage` (RFC 9111). Where stale serving is wanted, the browser policy stays in `Cache-Control` and the CDN gets its own policy in `CDN-Cache-Control` or a provider setting
  - Recommended
  - Verify (live): request a page after its edge lifetime has passed, and again with the origin down

- <a id="cache-011"></a>**CACHE-011** Service worker, where one is shipped: the worker script is served with `max-age=0`. An update path and a kill switch (a no-op worker) are tested before launch
  - Recommended
  - Verify (live, runtime): `curl -sI` on the worker script, then an update and the kill switch run in a browser

### Redirects and URL policy

- <a id="url-001"></a>**URL-001** `http` → `https` on the same host, then the other host → the canonical one (apex or www). [Preload-safe order](https://hstspreload.org/)
  - Required
  - Verify (live): `curl -sIL` from each of the four combinations of scheme and host

- <a id="url-002"></a>**URL-002** Trailing-slash policy matches build output. One 301/308. Never both forms 200
  - Recommended
  - Verify (live): `curl -sI` on a path with and without the slash

- <a id="url-003"></a>**URL-003** URL format: lowercase, hyphenated, no file extension or session ID. A variant in another case redirects or answers `404`. Never two spellings answering `200`
  - Recommended
  - Verify (live): `curl -sI` on a path in another case

- <a id="url-004"></a>**URL-004** Legacy URL map, 301s kept indefinitely. Include documents, feed URLs, campaign paths and QR destinations, not only pages. The redirect map is tested
  - Required when `replacing`
  - Verify (live): a sample of old URLs from the map, each followed to its final `200`

- <a id="url-005"></a>**URL-005** Duplicate platform hostname redirects to the custom domain or carries `noindex`, where a separate custom domain is canonical
  - Recommended when `custom-domain`
  - Verify (live): `curl -sI` the host's own hostname (`*.pages.dev`, `*.workers.dev`, `*.netlify.app`, `*.vercel.app`) for the redirect or an `X-Robots-Tag`, or its HTML for a robots `noindex`

- <a id="url-006"></a>**URL-006** No chains >1 hop. No internal links to redirects. The `http` → `https` → canonical-host sequence is the exception
  - Recommended
  - Verify (live): lychee, Screaming Frog

- <a id="url-007"></a>**URL-007** New permanent redirects ship as 302 (307 where the method must be preserved), then switch to 301/308 within days, once verified. A domain move ships as 301 from the start. A cached 301 is hard to recall. Search Console's [Change of Address](https://support.google.com/webmasters/answer/9370220) checks for 301s
  - Recommended
  - Verify (live, records): `curl -sI` on each new redirect, and the date set for the switch

- <a id="url-008"></a>**URL-008** Redirect parameters (`?next=`) accept only same-site paths or an allowlist, where the site redirects from a parameter. Open redirects feed phishing
  - Required
  - Verify (live): the parameter set to an outside address is refused

### DNS and email authentication

These checks apply where the owner controls the DNS. The no-mail checks also apply to parked, defensive or redirect-only domains that send no mail. Null MX applies only when they also receive none.

A domain with no mail takes all four no-mail records. A receive-only domain keeps its `MX` and takes the other three. A domain anyone answers from is a sending domain and takes the sending-domain records.

- <a id="dns-001"></a>**DNS-001** Apex A/AAAA (or flattened CNAME), plus `www` if used
  - Required when `custom-domain`
  - Verify (live): test every published IPv4 and IPv6 address

- <a id="dns-002"></a>**DNS-002** `CAA`: an `issue` record for every CA the host and CDN use, for example `0 issue "letsencrypt.org"` ([Let's Encrypt: CAA](https://letsencrypt.org/docs/caa/)). `0 issuewild ";"` only where no wildcard certificate is used. `0 iodef "mailto:…"`. Where the CA supports it, `accounturi` binds issuance to one ACME account (RFC 8657)
  - Recommended when `custom-domain`
  - Verify (live): `dig CAA`, against the CAs that issue for the host and CDN

- <a id="dns-003"></a>**DNS-003** DNSSEC is enabled for the domain
  - Recommended when `custom-domain`
  - Verify (live): dnsviz.net

- <a id="dns-004"></a>**DNS-004** No-mail: null MX, `MX 0 .` (RFC 7505)
  - Recommended when `custom-domain` and `mail-none`
  - Verify (live): `dig MX`

- <a id="dns-005"></a>**DNS-005** No-mail: SPF, `v=spf1 -all`
  - Required when `custom-domain` and (`mail-none` or `mail-receive`)
  - Verify (live): `dig TXT`

- <a id="dns-006"></a>**DNS-006** No-mail: DMARC, `v=DMARC1; p=reject; sp=reject; np=reject; adkim=s; aspf=s;` (`rua=` optional)
  - Required when `custom-domain` and (`mail-none` or `mail-receive`)
  - Verify (live): `dig TXT _dmarc`

- <a id="dns-007"></a>**DNS-007** No-mail: wildcard DKIM revocation, `*._domainkey` TXT `v=DKIM1; p=`
  - Recommended when `custom-domain` and (`mail-none` or `mail-receive`)
  - Verify (live): `dig TXT x._domainkey`

- <a id="dns-008"></a>**DNS-008** Sending domain: SPF. It stays within the limit of 10 terms that cause DNS lookups (RFC 7208), counting those of every `include`
  - Required when `custom-domain` and `mail-send`
  - Verify (live): `dig TXT`, and an SPF checker that counts lookups

- <a id="dns-009"></a>**DNS-009** Sending domain: DKIM, with RSA keys of at least 2048 bits, rotated
  - Required when `custom-domain` and `mail-send`
  - Verify (live, records): `dig TXT` on each selector, and the date of the last rotation

- <a id="dns-010"></a>**DNS-010** Sending domain: aligned DMARC ramped from `p=none` with reports to `quarantine` and `reject` ([RFC 9989](https://datatracker.ietf.org/doc/rfc9989/) retired `pct`. Its `t=y` flag asks receivers to apply the policy one level below the published one, and older receivers may ignore it)
  - Required when `custom-domain` and `mail-send`
  - Verify (live, records): `dig TXT _dmarc`, and the aggregate reports for each sending source

- <a id="dns-011"></a>**DNS-011** Sending domain, where it sends bulk, marketing or subscribed mail: bulk-sender rules. [Google](https://support.google.com/mail/answer/81126) and [Yahoo](https://senders.yahooinc.com/best-practices/) bulk rules: a spam complaint rate under 0.3% (Google asks senders to stay under 0.1% and never reach 0.3%) and a `List-Unsubscribe` header on marketing and subscribed mail. Google asks for one-click unsubscribe (RFC 8058). Yahoo highly recommends it and accepts a `mailto:` header. [Microsoft](https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730) requires SPF, DKIM and DMARC from domains that send more than 5,000 messages a day and asks for a working unsubscribe link
  - Required when `custom-domain` and `mail-send`
  - Verify (records, live): the complaint rate in each provider's postmaster tool, and the `List-Unsubscribe` headers of a marketing message

- <a id="dns-012"></a>**DNS-012** A domain that receives mail publishes MTA-STS (its record and the policy file of [FILE-011](#file-011)) and TLS-RPT. A domain that sends branded mail may publish BIMI
  - Recommended when `custom-domain` and (`mail-receive` or `mail-send`)
  - Verify (live): `dig TXT` on `_mta-sts` and `_smtp._tls`, the policy file, and `default._bimi`

- <a id="dns-013"></a>**DNS-013** Verification records and files (search consoles, mail, payment, apps, social) are inventoried, kept through redesigns and removed when stale
  - Recommended
  - Verify (records, live): the inventory against the zone and the root files

### Related

- Custom back-end services meet [Application and data](#application-and-data)
- [SEC-003](#sec-003) for HTTPS and certificate renewal, and [SEC-011](#sec-011) for dangling DNS records
- [FILE-011](#file-011) holds the MTA-STS policy file
- Evidence for these checks: [Evidence: topic modules, part 2](reference/evidence-topics-2.md#infrastructure)


## Application and data

Applies when: `backend`

Custom server code (serverless functions included) and data kept in a store the owner sets up: a database, a storage bucket or a no-code back end, on managed services too. A hosted platform's own built-in store, such as a form service's inbox or a hosted shop platform's order records, does not bring this module. Audit against these checks and [OWASP ASVS 5.0](https://asvs.owasp.org/) (Level 2, which [ASVS says](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x03-What-is-the-ASVS.md) most applications should aim for), with the OWASP Top 10 and API Security Top 10 as awareness lists.

### Data and state

- <a id="app-001"></a>**APP-001** The rendering model (static, server-rendered, client-rendered or hybrid) is chosen per route and recorded
  - Recommended
  - Verify (records): the recorded model for each kind of route

- <a id="app-002"></a>**APP-002** Schema changes are versioned migrations, each reversible or with a tested way forward
  - Recommended
  - Verify (source): the migration files, and the last one run back or forward in a test environment

- <a id="app-003"></a>**APP-003** Business rules and allowed state changes are enforced on the server with database constraints and atomic operations. Concurrent requests cannot oversell stock, double-book a slot or silently overwrite another person's edit. Conflicting updates are tested as well as repeated submissions
  - Required
  - Verify (runtime): two conflicting requests sent at once, and the same request sent twice

- <a id="app-004"></a>**APP-004** Database backups have a stated recovery point and recovery time (RPO, RTO) and are stored apart from production under credentials production cannot use to delete them, and a restore is tested
  - Required
  - Verify (records): the stated RPO and RTO and the place the backups are kept. The delete permissions on the backup store, tried with production credentials. The date and duration of the last restore test

- <a id="app-005"></a>**APP-005** A restore reapplies the erasures, unsubscribes and revocations made since the backup, and the restored records are reconciled with outside systems (payments, entitlements)
  - Required
  - Verify (records): the restore procedure, and its last run with the erasure log reapplied

- <a id="app-006"></a>**APP-006** Data residency follows the jurisdictions in scope
  - Required
  - Verify (records): the region of each data store and backup, against the jurisdictions in scope

### Authorization and sessions

- <a id="app-007"></a>**APP-007** Authorization is checked on the server for every request and object, denying by default and failing closed when a check errors or times out
  - Required
  - Verify (runtime): a request for another account's object by its identifier, signed in as a second account

- <a id="app-008"></a>**APP-008** Authorization is enforced where data is read, not only in routing middleware or the interface, and on every path to the same data (API, export, bulk action, admin). Every server function or RPC handler that a client can call is an endpoint of its own and checks authorization itself, whatever page calls it
  - Required
  - Verify (runtime): the same object requested through each path without the right to it, and each server function called directly, signed out and as a second account

- <a id="app-009"></a>**APP-009** Sessions expire and can be revoked
  - Required
  - Verify (runtime): a session used after its lifetime, and after it is revoked from another device

- <a id="app-010"></a>**APP-010** On logout or account change, private client state and caches are cleared or isolated by account ([`Clear-Site-Data`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data) helps, and its `"cookies"` directive also clears cookies on every subdomain). Back navigation, other open tabs and offline views do not show one account's data to another
  - Required
  - Verify (runtime): sign out, then go back, look at a second tab and open the offline view

- <a id="app-011"></a>**APP-011** A hosted database, storage bucket or back-end service that browsers reach directly denies by default with row-level rules, tested as an anonymous visitor and as a second account
  - Required
  - Verify (runtime): each table and bucket queried with the public key, signed out and as a second account

- <a id="app-012"></a>**APP-012** Private files are served through signed, expiring URLs
  - Required
  - Verify (live): the address of a private file opened signed out, and again after its expiry

- <a id="app-013"></a>**APP-013** Service keys never reach the browser
  - Required
  - Verify (source, runtime): a search of the built files and of the network responses for each service key

- <a id="app-014"></a>**APP-014** Tenant data is isolated
  - Required
  - Verify (runtime): one tenant's records requested while signed in to another

- <a id="app-015"></a>**APP-015** In a multi-tenant application, rate limits and quotas are counted per tenant, tenant subdomains do not share cookies and each tenant can read a log of what its administrators did
  - Recommended
  - Verify (runtime, records): one tenant driven to its limit while a second is measured, the cookies set on one tenant's subdomain, and the audit log as a tenant administrator sees it

### Requests, links and URLs

- <a id="app-016"></a>**APP-016** APIs validate input and are rate limited
  - Required
  - Verify (live): a malformed request and a burst of requests to each endpoint

- <a id="app-043"></a>**APP-043** Database queries are parameterized or built by a library that parameterizes them, and operating system commands take their arguments separately, never as a string built from input
  - Required, [OWASP ASVS 5.0.0 (1.2.4, 1.2.5)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md)
  - Verify (source, runtime): each query and command call in the code, and input with quotes and shell characters sent to each endpoint

- <a id="app-017"></a>**APP-017** APIs are versioned and return consistent errors
  - Recommended
  - Verify (live): the version in each endpoint's address or headers, and the shape of two different errors

- <a id="app-018"></a>**APP-018** GET never triggers an action that changes state, logging aside: crawlers, prefetchers, link-preview bots and mail security scanners follow links
  - Required
  - Verify (live): `curl` on every link that deletes, confirms or signs out, with nothing changed afterward

- <a id="app-019"></a>**APP-019** Links in email that sign in, confirm, reset or unsubscribe open a page that acts on POST, and they are single-purpose. The one-click `List-Unsubscribe-Post` header ([DNS-011](#dns-011)) is the exception: it receives the POST directly
  - Required
  - Verify (live): `curl` on a link from a test message, with nothing changed until the button on its page is pressed

- <a id="app-020"></a>**APP-020** Sign-in, confirmation and reset links expire, and an expired link or code offers a fresh one in the same flow
  - Required
  - Verify (runtime): each link used after its lifetime

- <a id="app-022"></a>**APP-022** URLs carry no personal data or long-lived tokens, since they reach logs, analytics, referrers and browser history
  - Required
  - Verify (records): the addresses in the access logs and in the analytics tool

- <a id="app-023"></a>**APP-023** Absolute URLs in emails, redirects and metadata are built from configuration, not from the request's `Host` header
  - Required
  - Verify (live): a request with a forged `Host` header, and the links in the response and in the email it triggers

- <a id="app-024"></a>**APP-024** Client address and host are read from forwarding headers only when a trusted proxy set them: a rate limit or allowlist keyed on a header the client can send is no limit
  - Required
  - Verify (live): requests that send their own `X-Forwarded-For`, counted against the rate limit

### Jobs, webhooks and connections

- <a id="app-025"></a>**APP-025** Background jobs and webhooks are idempotent and tolerate duplicate or out-of-order delivery. Retries use backoff and stop at a limit
  - Required
  - Verify (runtime, records): the same job or webhook delivered twice and out of order, and the retry log of a job that keeps failing

- <a id="app-026"></a>**APP-026** Incoming webhooks are verified by signature and timestamp, and event IDs are deduplicated, so a message cannot be replayed
  - Required
  - Verify (runtime): a webhook with a bad signature, a valid one replayed later and one delivered twice

- <a id="app-027"></a>**APP-027** Stalled or exhausted work reaches a named owner with a safe way to replay or reconcile it, and partial success across systems (a payment taken with no order recorded) is detected and repaired
  - Required
  - Verify (records): the alert for a stalled job, its owner and the last reconciliation

- <a id="app-028"></a>**APP-028** Persistent connections (WebSockets, server-sent events) check the session when they open and close when the session is revoked. They check the `Origin` where the browser sends it
  - Required
  - Verify (runtime): a connection opened from another origin, and one left open while its session is revoked

- <a id="app-029"></a>**APP-029** Persistent connections reconnect with jittered backoff and resynchronize missed state
  - Recommended
  - Verify (runtime): the network dropped and restored during a session

### Uploads and outbound requests

- <a id="app-030"></a>**APP-030** File uploads are limited by size and type (checked by content, not extension)
  - Required
  - Verify (runtime): an oversized file, and an executable renamed as an image

- <a id="app-031"></a>**APP-031** File uploads are stripped of location and device metadata, scanned where risky and parsed in a sandbox with resource limits (image, PDF and archive parsers are attack surface)
  - Required
  - Verify (runtime, source): a photo with location data uploaded and downloaded again, and where the parsers run

- <a id="app-032"></a>**APP-032** File uploads are served from a separate origin
  - Required
  - Verify (live): the address an uploaded file is served from

- <a id="app-033"></a>**APP-033** Uploaded SVG and HTML are sanitized, user-supplied SVG included
  - Required
  - Verify (runtime): an SVG with a script uploaded, then opened from the site

- <a id="app-034"></a>**APP-034** Server-side requests to an address a user can influence (webhook targets, link previews, imports by URL, image or PDF fetchers, AI tools that browse) go through an allowlist or an egress filter that refuses loopback, private and link-local ranges, cloud metadata endpoints included. The check runs on the resolved address, and redirects are refused or checked again ([OWASP Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html))
  - Required
  - Verify (runtime): a URL that resolves to a private address, and one that redirects to the metadata endpoint

- <a id="app-035"></a>**APP-035** `postMessage` handlers check the sender's origin, and embedded frames are sandboxed to the permissions they need
  - Required
  - Verify (source, runtime): each handler, a message posted from another origin and the `sandbox` attribute of each embedded frame

### Operations and testing

- <a id="app-036"></a>**APP-036** Logs, metrics and traces feed alerts against service-level objectives
  - Recommended
  - Verify (records): the objectives, and the alert each one has

- <a id="app-037"></a>**APP-037** A request carries one trace identifier across the services it touches, for example in the [W3C Trace Context](https://www.w3.org/TR/trace-context/) `traceparent` header, and each service logs it
  - Recommended
  - Verify (records): one request followed from the edge to the database by its identifier

- <a id="app-038"></a>**APP-038** Logs hold no secrets and no needless personal data
  - Required
  - Verify (records): a sample of each log searched for tokens, passwords and personal data

- <a id="app-039"></a>**APP-039** Expected peak load and the failure of each dependency are tested before launch
  - Recommended
  - Verify (records): the load test, and the result with each dependency switched off

- <a id="app-040"></a>**APP-040** Risky features and outside integrations can be switched off without a redeploy
  - Recommended
  - Verify (runtime): one feature switched off and on in a test environment

- <a id="app-041"></a>**APP-041** Security is tested before launch and on a schedule: dependency and static analysis in CI
  - Required
  - Verify (source, records): the CI steps and their last run

- <a id="app-042"></a>**APP-042** A penetration test where personal or payment data is held
  - Recommended
  - Verify (records): the date and findings of the last test

### Related

- [SEC-024](#sec-024) restricts the keys that must ship to the browser, and [SEC-007](#sec-007) keeps every other secret out of client-side code
- [OPS-006](#ops-006) holds backups and restore tests for the whole site, [PAY-008](#pay-008) the signature on payment webhooks and [PRIV-024](#priv-024) the metadata of published files
- [MAIL-011](#mail-011) tests that an email action link survives an automated fetch
- [SEC-012](#sec-012) to [SEC-015](#sec-015) limit the endpoints that run code or spend money
- [INFRA-008](#infra-008), [INFRA-017](#infra-017) and [INFRA-019](#infra-019) cover persistent storage, rollback and changes that pages already open must survive
- [Testing](#testing) holds maintainability and scalability, which apply to every site
- Evidence for these checks: [Evidence: topic modules, part 2](reference/evidence-topics-2.md#application-and-data)


## Site basics

The pages, root files, icons and `<head>` elements that a site ships. A path given for a page is an example: the check is that the page exists and is linked, whatever its address.

### Pages

- <a id="page-001"></a>**PAGE-001** A home page says what the site offers and for whom
  - Recommended
  - Verify (live): the root URL answers `200`, and the page says what the site offers and for whom

- <a id="page-002"></a>**PAGE-002** Custom 404 with real 404 status, for unknown nested paths too (`noindex` optional, no canonical)
  - Recommended
  - Verify (live): `curl -sI https://site/nope` and a nested path such as `https://site/blog/nope` → `404`

- <a id="page-003"></a>**PAGE-003** A refused request (403) gets a page that says access is denied and offers a way on, such as a sign-in or a contact route, without describing what is behind it. Where the existence of a resource must stay hidden, the answer is 404
  - Recommended when `gated`
  - Verify (live): a private address requested signed out, and again as an account without the role

- <a id="page-004"></a>**PAGE-004** A Privacy Policy page, such as `/privacy-policy`, linked from the footer of every page
  - Required
  - Verify (live): the footer link on every page

- <a id="page-005"></a>**PAGE-005** A terms page, such as `/terms`, linked from the footer. A site that signs people up for marketing texts needs one too ([NTFY-006](#ntfy-006))
  - Required when `shop` or `payments` or `accounts` or `ugc`. Recommended otherwise
  - Verify (live): the footer link

- <a id="page-006"></a>**PAGE-006** A public accessibility statement, linked from the footer of every page: standard + level, known issues, feedback contact, date. At its smallest it is a section headed "Accessibility statement" on the terms page, or on the Privacy Policy where the site has no terms page. A public body follows the model statement its regime sets
  - Required when `public-sector` and (`eu` or `uk`), [EU Web Accessibility Directive, UK public sector regulations](#eu-web-accessibility-directive-uk-public-sector-regulations). Recommended otherwise
  - Verify (live): the footer link, and the statement against the four items or, for a public body, against its regime's model statement

- <a id="page-012"></a>**PAGE-012** The accessibility statement has a page of its own, such as `/accessibility`, with more detail: how and when conformance was assessed, workarounds and planned fixes for known issues, alternative formats and a dated history of changes
  - Recommended
  - Verify (live): the page, the footer link to it and the date of its latest entry

- <a id="page-013"></a>**PAGE-013** Where the European Accessibility Act covers the service, the terms or an equivalent document say how the service meets the accessibility requirements (the Annex V service information): a description of the service and how it operates, and how it meets the requirements of Annex I, in an accessible format
  - Required when `eu`, [European Accessibility Act](#european-accessibility-act)
  - Verify (live): the terms, and their accessibility information against those elements

- <a id="page-007"></a>**PAGE-007** HTML sitemap page linking every indexable page, where the site is small enough for one page to hold them
  - Recommended
  - Verify (live): a link checker run from the sitemap page

- <a id="page-008"></a>**PAGE-008** The site has a contact page and an about page
  - Recommended
  - Verify (live): both pages answer and are linked from the navigation or footer. Phone numbers carry the international prefix and a `tel:` link, and email addresses are text with a `mailto:` link

- <a id="page-009"></a>**PAGE-009** Provider identification, reachable from every page: name, postal address and email, plus the company register and VAT numbers where the provider has them. In Germany and Austria the details usually sit on a page of their own, the imprint (Impressum). Switzerland accepts them on the contact page
  - Required when `commercial` and (`eu` or `uk` or `ch`), the provider identification laws listed in [Regulations and standards](#regulations-and-standards)
  - Verify (live): the link on every page, and the page against the fields the law of each market lists

- <a id="page-014"></a>**PAGE-014** A site that is not `commercial` still names its provider, reachable from every page, where German or Austrian law applies to it. Germany: name and address, and for a legal person its representative's, unless the site serves only personal or family purposes. Austria: the media owner's name, its business purpose where it has one and its residence or seat. A site whose content goes beyond the owner's own presentation and can shape public opinion gives more
  - Required when `eu`, Medienstaatsvertrag § 18 (Germany) and MedienG § 25 (Austria), listed in [Regulations and standards](#regulations-and-standards)
  - Verify (live): the link on every page, and the page against the fields of each law

- <a id="page-010"></a>**PAGE-010** A cookie policy lists the cookies the site sets
  - Required when `trackers`
  - Verify (live): the page, and its list against the cookies the site sets

- <a id="page-011"></a>**PAGE-011** Removed pages answer `410`, server errors `500` and maintenance `503` with `Retry-After`, each with a page of its own
  - Recommended when `dynamic`
  - Verify (live): a removed URL, a forced error and maintenance mode, each with its status and page

### Root and `/.well-known/` files

- <a id="file-001"></a>**FILE-001** `robots.txt` on publicly crawlable sites: rules match the indexing and crawler policy. Link any sitemap. It does not protect private content
  - Recommended
  - Verify (live): the served file against the policy

- <a id="file-002"></a>**FILE-002** `sitemap.xml` lists exactly the indexable URLs: only indexable, canonical, 200 URLs. Accurate `lastmod`. Past 50,000 URLs or 50 MB uncompressed ([sitemaps.org](https://www.sitemaps.org/protocol.html)), it is split into several sitemaps, listed in a sitemap index file or submitted one by one
  - Recommended when `indexed`
  - Verify (live): a crawl of the listed URLs, each answering `200` with a self-referencing canonical. A crawl of the site, whose indexable URLs are all listed. `lastmod` on one page that changed recently

- <a id="file-003"></a>**FILE-003** `favicon.ico` is a real ICO, 32×32 (+16×16 optional)
  - Recommended
  - Verify (live): `curl -sI https://site/favicon.ico`, and the file opened in an image tool

- <a id="file-004"></a>**FILE-004** `manifest.webmanifest`, served as `application/manifest+json`
  - Recommended
  - Verify (live): `curl -sI` on the manifest

- <a id="file-005"></a>**FILE-005** `_headers` / `_redirects`, where the host reads them (e.g. Cloudflare [Workers](https://developers.cloudflare.com/workers/static-assets/headers/) and [Pages](https://developers.cloudflare.com/pages/configuration/headers/), [Netlify](https://docs.netlify.com/manage/routing/headers/)). `_headers` does not apply to function responses. Check rule limits
  - Recommended
  - Verify (source, live): the files in the build output, and a header and a redirect from them seen on the live host

- <a id="file-006"></a>**FILE-006** Feeds (RSS/Atom/JSON Feed) exist if there is a content stream, with autodiscovery `<link rel="alternate">`
  - Recommended when `feed`
  - Verify (live): the feed validates, and the autodiscovery link is in the `<head>`

- <a id="file-007"></a>**FILE-007** `/.well-known/gpc.json` where GPC is honored: `{"gpc": true, "lastUpdate": "YYYY-MM-DD"}`. The [GPC specification](https://www.w3.org/TR/gpc/) makes the file optional
  - Recommended
  - Verify (live): `curl -s` on the file

- <a id="file-008"></a>**FILE-008** `/.well-known/change-password` for password accounts. It redirects to the password-change page ([W3C: A Well-Known URL for Changing Passwords](https://www.w3.org/TR/change-password-url/))
  - Recommended when `accounts`
  - Verify (live): `curl -sI` shows a redirect whose `Location` is the password-change page

- <a id="file-009"></a>**FILE-009** `/.well-known/webauthn` where passkeys are shared with origins outside the relying party ID's domain, whose subdomains share the ID without the file. It lists the origins allowed to use the relying party ID
  - Required when `accounts`
  - Verify (live, runtime): `curl -s` on the file, and a passkey sign-in on each listed origin

- <a id="file-010"></a>**FILE-010** `/.well-known/passkey-endpoints` where passkeys are offered: JSON with the enrollment and management URLs, so password managers can link to them. A [W3C Working Draft](https://www.w3.org/TR/passkey-endpoints/)
  - Recommended when `accounts`
  - Verify (live): `curl -s` on the file

- <a id="file-011"></a>**FILE-011** `/.well-known/mta-sts.txt` where MTA-STS is used, served over HTTPS from the `mta-sts` subdomain
  - Recommended
  - Verify (live): `curl -s https://mta-sts.site/.well-known/mta-sts.txt`

- <a id="file-012"></a>**FILE-012** `/.well-known/apple-app-site-association`, `/.well-known/assetlinks.json` ([Apple](https://developer.apple.com/documentation/xcode/supporting-associated-domains), [Android](https://developer.android.com/training/app-links/configure-assetlinks))
  - Recommended when `native-app`
  - Verify (live): `curl -sI` on each file, served as JSON without a redirect

- <a id="file-013"></a>**FILE-013** `ads.txt` for programmatic ads on the site, and `app-ads.txt` if an app listed under this domain shows programmatic ads ([IAB Tech Lab: ads.txt and app-ads.txt](https://iabtechlab.com/ads-txt/))
  - Recommended when `ads` or `native-app`
  - Verify (live): `curl -s` on each file, against the sellers the ad platforms list

- <a id="file-014"></a>**FILE-014** [`llms.txt`](https://llmstxt.org/) for docs consumed by coding agents. It is not an SEO lever: [Google Search, its AI features included, ignores it](https://developers.google.com/search/docs/appearance/ai-features)
  - Recommended
  - Verify (live): `curl -s` on the file, and its links resolve

### Icons and manifest

- <a id="icon-001"></a>**ICON-001** `favicon.svg` with embedded `prefers-color-scheme: dark`: `<link rel="icon" href="/favicon.svg" type="image/svg+xml">`
  - Recommended
  - Verify (source, runtime): the link in the `<head>`, and the icon in a light and a dark browser theme

- <a id="icon-002"></a>**ICON-002** `<link rel="icon" href="/favicon.ico" sizes="32x32">`
  - Recommended
  - Verify (source): the link in the `<head>`

- <a id="icon-003"></a>**ICON-003** `apple-touch-icon.png` 180×180, opaque, padded ([Apple: Configuring Web Applications](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html))
  - Recommended
  - Verify (live): the file, opened in an image tool

- <a id="icon-004"></a>**ICON-004** `icon-192.png`, `icon-512.png` with `"purpose": "any"`, where a manifest is shipped ([MDN: Making PWAs installable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable))
  - Recommended
  - Verify (runtime): DevTools → Application → Manifest

- <a id="icon-005"></a>**ICON-005** `icon-mask.png` 512×512 `"purpose": "maskable"`, with its content inside a centered safe circle whose radius is [40% of the icon](https://www.w3.org/TR/appmanifest/) (409.6 px across), for [Android installs](https://web.dev/articles/maskable-icon)
  - Recommended when `pwa`
  - Verify (runtime): maskable.app

- <a id="icon-006"></a>**ICON-006** Manifest members `name`, `short_name`, `icons`, `start_url`, where a manifest is shipped ([MDN: Making PWAs installable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable))
  - Recommended
  - Verify (runtime): DevTools → Application → Manifest

- <a id="icon-007"></a>**ICON-007** Manifest members `id`, `scope`, `display`, `background_color`, `theme_color`, `lang`, `dir`, `description`
  - Recommended
  - Verify (runtime): DevTools → Application → Manifest

- <a id="icon-008"></a>**ICON-008** `screenshots`, `shortcuts`, service worker, offline page
  - Recommended when `pwa`
  - Verify (runtime): DevTools → Application, and the offline page with the network off

### Every page's `<head>`

- <a id="head-001"></a>**HEAD-001** `<!doctype html>`, `<html lang dir>`: every page declares its language and direction
  - Required, WCAG 2.2 [3.1.1 Language of Page](https://www.w3.org/TR/WCAG22/#language-of-page)
  - Verify (source): view source on each template

- <a id="head-002"></a>**HEAD-002** `<meta charset="utf-8">` first ([first 1024 bytes](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta))
  - Required
  - Verify (source): view source

- <a id="head-003"></a>**HEAD-003** `<meta name="viewport" content="width=device-width, initial-scale=1">`. Never `user-scalable=no`/`maximum-scale=1`
  - Required, WCAG 2.2 [1.4.4 Resize Text](https://www.w3.org/TR/WCAG22/#resize-text)
  - Verify (source, runtime): view source, and pinch zoom on a phone

- <a id="head-004"></a>**HEAD-004** Unique, descriptive `<title>` on every page. Search display length varies. Character counts are editorial guides, not validity limits
  - Required, WCAG 2.2 [2.4.2 Page Titled](https://www.w3.org/TR/WCAG22/#page-titled)
  - Verify (live): a crawl that lists titles and flags duplicates

- <a id="head-005"></a>**HEAD-005** Distinct, useful meta description on every indexable page. Search engines may rewrite or truncate it
  - Recommended when `indexed`
  - Verify (live): a crawl that lists descriptions and flags duplicates

- <a id="head-006"></a>**HEAD-006** Each page that answers 200 has exactly one: an absolute canonical (itself, or its preferred duplicate) **or** `noindex`. Never both. An indexable page's canonical is self-referencing
  - Required, house convention
  - Verify (live): a crawl that lists canonical and robots values for every `200` page. A canonical sent as a `Link` header names the same URL as the HTML one, and robots meta agrees with `X-Robots-Tag`

- <a id="head-007"></a>**HEAD-007** `theme-color` (+ dark `media` variant). `color-scheme`
  - Recommended
  - Verify (source): view source

- <a id="head-008"></a>**HEAD-008** Links for the icons and manifest that are shipped
  - Recommended
  - Verify (source, live): each link in the `<head>` answers `200`

- <a id="head-009"></a>**HEAD-009** `hreflang` incl. `x-default` links the alternates of each page. Reciprocal, absolute ([Google Search Central: Localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions))
  - Recommended when `multilingual`
  - Verify (live): an `hreflang` checker over each locale

- <a id="head-010"></a>**HEAD-010** `preload` LCP image/critical font. `preconnect` only to early origins. A font preload needs `crossorigin`, even same-origin ([web.dev: Preload critical assets](https://web.dev/articles/preload-critical-assets))
  - Recommended
  - Verify (runtime): the DevTools Network panel shows each preloaded file fetched once and used

- <a id="head-011"></a>**HEAD-011** Speculation Rules prefetch on multi-page sites. [Chromium-only in stable releases so far](https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API), ignored elsewhere. Prerender only pages safe to load unseen. Exclude logout/cart URLs. Analytics and other side effects wait for activation, so a prerendered page is not counted as a visit. The baseline `script-src 'self'` blocks inline rules: add `'inline-speculation-rules'`, or serve a same-origin rules file with the `Speculation-Rules` header
  - Recommended
  - Verify (runtime): DevTools → Application → Speculative loads

- <a id="head-012"></a>**HEAD-012** One `<h1>` per page
  - Recommended
  - Verify (live): a crawl that counts `<h1>` elements

- <a id="head-013"></a>**HEAD-013** `meta keywords`, `X-UA-Compatible`, `rel="shortcut icon"`, `msapplication-*`: legacy markup a new site has no use for. [Google Search ignores `meta keywords`](https://developers.google.com/search/docs/crawling-indexing/special-tags). `X-UA-Compatible` [only ever affected Internet Explorer](https://html.spec.whatwg.org/multipage/semantics.html#attr-meta-http-equiv-x-ua-compatible). `rel="icon"` does the work of `rel="shortcut icon"`
  - Omit
  - Verify (source): view source

### Related

- [SEC-023](#sec-023) holds `/.well-known/security.txt`
- [PAY-012](#pay-012) holds `/.well-known/apple-developer-merchantid-domain-association`, for Apple Pay on the web
- [Search and marketing](#search-and-marketing) for share tags and structured data
- Evidence for these checks: [Evidence: topic modules, part 2](reference/evidence-topics-2.md#site-basics)


## Search and marketing

How search engines find and show the site, how it describes itself to them and how it reaches people. A fully private site drops the search, structured data and share tag checks. The marketing and share tag checks apply to any public site that promotes itself, indexed or not.

### Principles

- Pages answer the questions people search for, in original words, by authors who know the subject
- Views use no tricks that search engines penalize

### Indexing and crawling

- <a id="seo-001"></a>**SEO-001** Markup uses semantic elements: real links
  - Recommended when `indexed`
  - Verify (live): a crawl that follows only `<a href>` links and reaches every indexable page, compared with the sitemap so that pages reached only from the sitemap are listed

- <a id="seo-002"></a>**SEO-002** Pages that should not rank carry `noindex`, and `robots.txt` controls crawling only. A URL blocked in `robots.txt` cannot show its `noindex` ([Google Search Central: Block indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing))
  - Recommended
  - Verify (live): a page meant to stay out of search, its `noindex` and the `robots.txt` rule that leaves it crawlable

- <a id="seo-003"></a>**SEO-003** Internal search results carry `noindex` and stay crawlable, so spam queries cannot be indexed under the site's name
  - Required when `site-search`
  - Verify (live): `curl -s` on a result page, and `robots.txt`

- <a id="seo-004"></a>**SEO-004** Filters, sorts, calendars and tracking parameters have canonical and crawl rules
  - Recommended when `indexed`
  - Verify (live): a filtered, a sorted and a tagged URL, each with its canonical and robots value

- <a id="seo-005"></a>**SEO-005** Paginated lists have crawlable links and a self-referencing canonical on each page, and infinite scroll has paginated URLs behind it
  - Recommended when `indexed`
  - Verify (live): page two of a list, fetched without JavaScript

- <a id="seo-006"></a>**SEO-006** Content renders without client-side JavaScript or is verified to render for crawlers
  - Recommended when `indexed`
  - Verify (live): `curl -s` shows the main content, or the URL inspection of a search console shows it rendered

- <a id="seo-007"></a>**SEO-007** Search Console + Bing Webmaster Tools verified
  - Recommended when `indexed`
  - Verify (records): the verified property in each console

- <a id="seo-008"></a>**SEO-008** Sitemaps are submitted to search engines. Submit sitemaps on launch day, and use IndexNow where the engine supports it
  - Recommended when `indexed`
  - Verify (records): the submitted sitemap in each console, and the last IndexNow submission

- <a id="seo-009"></a>**SEO-009** Indexing is checked in each underlying index. Google Search Console and Bing Webmaster Tools find the issues in the two that matter most, and Bing's index also feeds [Yahoo](https://uk.help.yahoo.com/kb/SLN35619.html) and [DuckDuckGo](https://duckduckgo.com/duckduckgo-help-pages/results/sources). The regional engines the audience uses are added (Yandex, Baidu, Naver, Seznam). Answer engines follow the AI-crawler policy
  - Recommended when `indexed`
  - Verify (records): the index coverage report of each console

### Structured data

- <a id="seo-010"></a>**SEO-010** Where structured data is shipped, it matches visible content and validates
  - Recommended
  - Verify (live): Rich Results Test + Schema Markup Validator, and each value compared with the page

- <a id="seo-011"></a>**SEO-011** Structured data describes the site, organization and key content types
  - Recommended when `indexed`
  - Verify (live): the JSON-LD of the home page and of one page of each content type

- <a id="seo-012"></a>**SEO-012** `WebSite` (`name`, `alternateName`, `url`) on home ([Google Search Central: Site names](https://developers.google.com/search/docs/appearance/site-names)). [No `SearchAction` needed](https://developers.google.com/search/blog/2024/10/sitelinks-search-box)
  - Recommended when `indexed`
  - Verify (live): the JSON-LD of the home page

- <a id="seo-013"></a>**SEO-013** `Organization` (`logo`, `sameAs`)
  - Recommended when `indexed`
  - Verify (live): the JSON-LD of the home page

- <a id="seo-014"></a>**SEO-014** `BreadcrumbList` on deep sites
  - Recommended when `indexed`
  - Verify (live): the JSON-LD of a deep page

- <a id="seo-015"></a>**SEO-015** `LocalBusiness` (`name`, `address`, `telephone`, `openingHoursSpecification`). Details match the business's listings
  - Recommended when `local-business`
  - Verify (live): the JSON-LD against the map and search profiles

- <a id="seo-016"></a>**SEO-016** `Article`/`BlogPosting`, `Product`, `Event`, `VideoObject` on matching content. Paywalled content adds `isAccessibleForFree`
  - Recommended when `indexed`
  - Verify (live): the JSON-LD of one page of each content type

### Business listings

- <a id="seo-017"></a>**SEO-017** Where the site represents a business, its off-site listings (map and search profiles, directories, review sites) give the same name, address, phone, hours and URL as the site and its structured data
  - Recommended when `business`
  - Verify (live): each listing beside the site's contact page

- <a id="seo-018"></a>**SEO-018** Listings are claimed with logins the organization owns, kept in the third-party inventory and rechecked when a detail changes. Map and search profiles are claimed, or updated to the live URL (e.g. Google Business Profile, Apple Business, Bing Places)
  - Required when `business`
  - Verify (records, live): the account that owns each listing, the listings in the inventory and the address each profile shows

- <a id="seo-019"></a>**SEO-019** Entries nobody created (map data, data brokers, scraped directories) are checked for accuracy
  - Recommended when `business`
  - Verify (live): a search for the business name and address, and the entries it turns up

### Marketing and distribution

- <a id="mkt-001"></a>**MKT-001** Positioning, audiences and the one action each key page asks for are written down and tied to the goals in [Project](#project)
  - Recommended
  - Verify (records): the written positioning, and the action named for each key page

- <a id="mkt-002"></a>**MKT-002** Each acquisition channel (search, social, email, referral, paid, offline) is chosen for the audience and the resources to run it, with a landing page and a measure of success
  - Recommended
  - Verify (records): the channel plan, with a destination and a measure for each channel

- <a id="mkt-003"></a>**MKT-003** Where a marketing funnel helps, landing pages match campaign promises and connect discovery, evaluation, action and follow-up
  - Recommended
  - Verify (live): each campaign's message beside its landing page

- <a id="mkt-004"></a>**MKT-004** Website, social and email messaging, visual identity, timing, links and attribution are coordinated. Channels are ones the owner can sustain, with content adapted to each audience
  - Recommended
  - Verify (records, live): the publishing calendar, and the last post on each channel

- <a id="mkt-005"></a>**MKT-005** Someone is named to publish, respond and moderate
  - Recommended
  - Verify (records): the name against each channel

- <a id="mkt-006"></a>**MKT-006** An owned audience (email or SMS list, community) records the source and date of consent and stays in sync with the CRM or email tool, so an unsubscribe anywhere reaches every system
  - Required
  - Verify (runtime, records): a test address subscribed and unsubscribed, then looked up in every system. Its stored entry shows the source and date of consent

- <a id="mkt-007"></a>**MKT-007** Marketing messages follow the law where recipients are (CAN-SPAM, CASL, PECR and ePrivacy, TCPA) and the bulk-sender rules of [DNS-011](#dns-011)
  - Required, the marketing laws listed in [Regulations and standards](#regulations-and-standards)
  - Verify (records, live): the consent basis of each list, and a received message with its sender identity, a working unsubscribe and the address each law asks for: a postal address in the US and Canada, a valid opt-out address in the UK. Under CAN-SPAM, the unsubscribe asks for no fee, nothing beyond the address and opt-out preferences and no step beyond a reply or one page

- <a id="app-021"></a>**APP-021** Unsubscribe links in marketing email keep working for as long as the law requires (at least 30 days after sending under [CAN-SPAM](https://uscode.house.gov/us/usc/119-136/t15/s7704/))
  - Required, [CAN-SPAM](#can-spam-us-casl-canada-pecr-and-eprivacy-marketing-rules-uk-eu-tcpa-us) (US) and the marketing laws listed in [Regulations and standards](#regulations-and-standards)
  - Verify (runtime): the unsubscribe link of a message sent 30 days earlier

- <a id="mkt-008"></a>**MKT-008** In the EU and UK, a tracking pixel in email needs the same consent as web trackers, and so does link tracking that stores or reads information on the device
  - Required when `eu` or `uk`, [ePrivacy Directive and UK PECR](#eprivacy-directive-uk-pecr)
  - Verify (records, live): the tracking settings of the email tool, and the links and pixels of a received message

- <a id="mkt-009"></a>**MKT-009** Reviews and testimonials are real and attributable. None are fake or generated to pass as a customer's. None are suppressed by threats, and the reviews shown are not presented as all of them when some are hidden. None are bought on condition of a favorable verdict
  - Required, [US FTC rule on fake reviews](#uk-dmcc-act-2024-us-ftc-rules-rosca-and-state-auto-renewal-laws) and [EU unfair commercial practices rules](#eu-consumer-law-consumer-rights-directive-as-amended-omnibus-directive-gpsr)
  - Verify (records): the source of each review and testimonial shown

- <a id="mkt-010"></a>**MKT-010** Incentives and paid or gifted relationships are disclosed
  - Required
  - Verify (live): the disclosure beside each incentivized review, endorsement or gifted mention

- <a id="mkt-011"></a>**MKT-011** Campaign URLs, vanity redirects and QR codes are owned, documented and keep working after the campaign
  - Recommended
  - Verify (records, live): the list of campaign addresses, each followed to a live page

- <a id="mkt-012"></a>**MKT-012** Newsletter signups use double opt-in
  - Recommended
  - Verify (runtime): a test signup, and the confirmation message it needs

- <a id="mkt-013"></a>**MKT-013** A newsletter signup says what will be sent and roughly how often
  - Recommended
  - Verify (live, records): the signup form, against what was sent over the last quarter

- <a id="mkt-014"></a>**MKT-014** A subscriber can unsubscribe from the site itself, without an earlier message at hand
  - Recommended
  - Verify (runtime, records): the route on the site used for a test address, and that address absent from the next send

- <a id="mkt-015"></a>**MKT-015** Marketing consent is never bundled with acceptance of terms
  - Required
  - Verify (runtime): the signup and checkout forms, with consent as its own unticked choice

- <a id="mkt-016"></a>**MKT-016** Social embeds and share buttons do not load third-party trackers by default (plain links, click-to-load facades)
  - Required
  - Verify (runtime): the DevTools Network panel on a page with share buttons, before any click

- <a id="mkt-017"></a>**MKT-017** The site promotes its own social media channels with plain links, and profiles link back (`rel="me"` where supported)
  - Recommended
  - Verify (live): the links on the site, and the link on each profile

### Share tags

- <a id="mkt-018"></a>**MKT-018** Pages carry Open Graph tags: `og:type`, `og:site_name`, `og:locale`, `og:title`, `og:description`, `og:url`. `og:url` = canonical ([The Open Graph protocol](https://ogp.me/))
  - Recommended
  - Verify (source): the `<head>` of each template

- <a id="mkt-019"></a>**MKT-019** Share images and alt text: `og:image` (absolute HTTPS) + `og:image:alt`. [1200×630](https://developers.facebook.com/documentation/sharing/webmasters/images/). JPEG/PNG. <300 KB ideal, [under 5 MB](https://web.archive.org/web/20231217021401/https://developer.twitter.com/en/docs/twitter-for-websites/cards/overview/summary-card-with-large-image)
  - Recommended
  - Verify (live): the image fetched, with its size and format

- <a id="mkt-020"></a>**MKT-020** `og:image:width`, `og:image:height`, `og:image:type`
  - Recommended
  - Verify (source): the `<head>` of each template

- <a id="mkt-021"></a>**MKT-021** X card tags: `twitter:card` = `summary_large_image`. `twitter:image:alt` ([X developer documentation, archived](https://web.archive.org/web/20231217021401/https://developer.twitter.com/en/docs/twitter-for-websites/cards/overview/summary-card-with-large-image))
  - Recommended
  - Verify (source): the `<head>` of each template

- <a id="mkt-022"></a>**MKT-022** `twitter:site`, where the site has an X account ([X developer documentation, archived](https://web.archive.org/web/20240105082236/https://developer.twitter.com/en/docs/twitter-for-websites/cards/overview/markup))
  - Recommended
  - Verify (source): the `<head>` of each template

- <a id="mkt-023"></a>**MKT-023** `og:locale:alternate`
  - Recommended when `multilingual`
  - Verify (source): the `<head>` of a page that has translations

- <a id="mkt-024"></a>**MKT-024** `article:*`, [`fediverse:creator`](https://blog.joinmastodon.org/2024/07/highlighting-journalism-on-mastodon/), [`rel="me"`](https://docs.joinmastodon.org/user/profile/) on articles and for fediverse profiles
  - Recommended
  - Verify (source): the `<head>` of an article

- <a id="mkt-025"></a>**MKT-025** Share previews are tested on the platforms that matter, where share tags are shipped
  - Recommended
  - Verify (live): Facebook Sharing Debugger, LinkedIn Post Inspector, manual sends

### Related

- [HEAD-004](#head-004), [HEAD-005](#head-005) and [HEAD-006](#head-006) hold the title, meta description and canonical of every page, and [HEAD-012](#head-012) the single `<h1>`
- [A11Y-015](#a11y-015) holds landmarks and logical headings
- [FILE-001](#file-001) and [FILE-002](#file-002) hold `robots.txt` and `sitemap.xml`, and [FILE-006](#file-006) holds feeds
- [AI and agents](#ai-and-agents) holds the AI-crawler policy
- Evidence for these checks: [Evidence: topic modules, part 2](reference/evidence-topics-2.md#search-and-marketing)


## AI and agents

AI meets a site in five roles: reader, visitor acting for a person, content producer, feature and builder.

### Principles

- Machine legibility is the same work as [Search and marketing](#search-and-marketing) and [Accessibility](#accessibility): content in the served HTML, semantic markup, structured data and stable URLs. Some agents act through the accessibility tree, so names, roles and states matter to them too

### Roles

- <a id="ai-001"></a>**AI-001** Each of the five roles is decided on purpose and revisited on the same cadence as the AI-crawler policy
  - Recommended
  - Verify (records): the decision recorded for each role, and the date it was last reviewed

### Reader

- <a id="ai-002"></a>**AI-002** An explicit AI-crawler policy exists (search, training, user-initiated fetches), set per class of crawler
  - Recommended
  - Verify (records, live): the written policy, against the served `robots.txt`

- <a id="ai-003"></a>**AI-003** `robots.txt` is only a request: where the policy blocks a crawler, the host or CDN refuses it too, and the two agree. Edge bot rules agree with `robots.txt`: blocked crawlers are refused. Tokens that only state a usage preference have no user agent to refuse
  - Recommended
  - Verify (live): `curl -A` with the user agent of each blocked crawler

- <a id="ai-004"></a>**AI-004** Where a CDN or host bot feature is on, allowed crawlers, share unfurlers and feed readers get `200` unchallenged
  - Recommended
  - Verify (live, records): real-crawler tools or bot logs. A spoofed user agent only tests user-agent rules

- <a id="ai-005"></a>**AI-005** Crawler load is cached and rate limited. On usage-priced hosting it is a bill
  - Recommended
  - Verify (records): the share of requests and of cost that crawlers account for, and the rate limit they meet

### Visitor

- <a id="ai-006"></a>**AI-006** Whether agents acting for a person are welcome is decided, and bot defenses, CAPTCHAs and terms of use match that decision
  - Recommended
  - Verify (records, runtime): the decision, and a core task attempted with an agent browser

- <a id="ai-007"></a>**AI-007** Core tasks can be completed through real links, buttons and labeled form fields
  - Recommended
  - Verify (runtime): each core task driven through the accessibility tree alone

- <a id="ai-008"></a>**AI-008** Agent browsers can look like ordinary browsers inside a signed-in session, so high-impact actions keep a confirmation step ([Anthropic: How Anthropic-hosted browsers identify themselves](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf))
  - Required when `accounts`
  - Verify (runtime): each purchase, deletion and change of credentials, with its confirmation step

### Content

- <a id="ai-009"></a>**AI-009** Each deliverable has a chosen workflow: human, model-assisted or hybrid. LLMs can help with planning, copy, translation and code. Appropriate image, audio, video and 3D tools can help with media. Briefs, review points and an accountable owner are defined
  - Recommended
  - Verify (records): the workflow, the reviewer and the owner noted for each deliverable

- <a id="ai-010"></a>**AI-010** Claims, rights, accessibility and audience fit are verified before release
  - Recommended
  - Verify (records): the review of each deliverable before release

- <a id="ai-011"></a>**AI-011** Testimonials, client logos, statistics and credentials are never invented
  - Required
  - Verify (records, live): the source of each testimonial, logo, statistic and credential on the site

- <a id="ai-012"></a>**AI-012** Private or client material goes to a model provider only under an agreement that covers it
  - Required
  - Verify (records): the agreement with each model provider, against the material sent

### Builder

These checks apply where AI agents work on the project.

- <a id="ai-013"></a>**AI-013** Project instructions (e.g. `AGENTS.md`) define agent scope, permitted actions, required reviews and the checks that must pass before work is reported done. Project instructions stay short: commands, constraints and what the code cannot show. Reference documents such as this one are loaded on demand, not pasted in
  - Recommended
  - Verify (source): the instructions file

- <a id="ai-014"></a>**AI-014** Agents work in isolated previews with scoped credentials and recoverable changes ([OWASP Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html))
  - Required
  - Verify (records): the environment and the credentials an agent session gets

- <a id="ai-015"></a>**AI-015** MCP servers and agent skills are vetted and pinned like any dependency
  - Required
  - Verify (source): the configured servers and skills, each with its source and pinned version

- <a id="ai-016"></a>**AI-016** An agent's destructive actions, spending, external communications and production releases need existing authorization or explicit approval. An accountable owner is named
  - Required
  - Verify (records): the permission settings of the agent, and the owner named in the instructions

- <a id="ai-017"></a>**AI-017** Commit attribution for AI help is a project decision
  - Recommended
  - Verify (records): the recorded decision, against recent commits

- <a id="ai-018"></a>**AI-018** When an agent's work ends, temporary credentials, preview deployments, test accounts and debug output are removed
  - Required
  - Verify (records, live): the tokens, preview deployments and test accounts that remain after the last piece of work

- <a id="ai-019"></a>**AI-019** Whatever an agent reads while it works (web pages, dependencies, issue text, tool output) is treated as data, not instructions
  - Required
  - Verify (source): the instructions file, and the permissions that stop fetched text from triggering actions

### AI crawler controls

Names as of December 2026. They change often, so check each vendor's own page: [OpenAI](https://developers.openai.com/api/docs/bots), [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler), [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers), [Google](https://developers.google.com/crawling/docs/google-extended), [Apple](https://support.apple.com/en-us/119829), [Meta](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers), [Amazon](https://developer.amazon.com/docs/amazonbot/amazonbot) and [Common Crawl](https://commoncrawl.org/ccbot). The policy of [AI-002](#ai-002) answers these four questions.

Allow search and user-fetch bots (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User)? `robots.txt` may not bind user-triggered fetchers: OpenAI says so for ChatGPT-User, Perplexity for Perplexity-User, Meta for Meta-ExternalFetcher and Amazon for Amzn-User. Blocking them takes an access rule at the server or the CDN.

Block training bots (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, Meta-ExternalAgent, Amazonbot, Bytespider) and Common Crawl's CCBot? `Google-Extended` and `Applebot-Extended` are `robots.txt` tokens, not crawlers, so a CDN rule cannot enforce them. `Google-Extended` also governs grounding in Google's generative AI products outside Search. Bytespider is named on the strength of third-party lists. BytePlus classes it as an AI crawler in its CDN documentation without saying what it collects for.

Stay in Google's AI Overviews and AI Mode? `Google-Extended` does not govern them. Search Console's [Search generative AI setting](https://support.google.com/webmasters/answer/16908024) (worldwide since August 31, 2026) removes a whole property from them and from Discover's AI features without affecting ranking elsewhere in Search. `nosnippet`, `data-nosnippet` and `max-snippet` limit them per page.

Stay in Bing's Copilot answers? Today robots meta values are the control: `noarchive` keeps a page out of Copilot answers, `nocache` limits them to URL, title and snippet, and `data-nosnippet` excludes marked passages. From February 1, 2027 Bing honors [separate AI Training and AI Grounding preferences](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) as it crawls. Both default to allow, and once Bing finds either on a site it disregards that site's `noarchive` and `nocache`. After March 1, 2027 it no longer reads the two old values for these purposes. A site that uses `noarchive` or `nocache` on December 15, 2026 can record a temporary grounding preference in Bing Webmaster Tools from that day. It holds for each page until Bing recrawls it or until September 30, 2027, whichever comes first.

### Related

- [AI features](#ai-features) holds the AI feature role
- [ANLT-006](#anlt-006) measures AI crawlers apart from people, and AI referrals apart from other referrals
- Standards still forming are tracked in [Radar and skipped](#radar-and-skipped)
- [FILE-001](#file-001) holds `robots.txt`, and [FILE-014](#file-014) holds `llms.txt`
- [ETH-007](#eth-007) holds the disclosure of AI assistance, [REG-013](#reg-013) the EU duty to label deepfakes and AI-generated text on matters of public interest, and [DSGN-005](#dsgn-005) the quality criteria that apply to all output
- [Launch and operations](#launch-and-operations) holds the cadence on which the AI-crawler policy and the five roles are reviewed
- [SEC-020](#sec-020) confirms the packages an AI tool suggests
- Evidence for these checks: [Evidence: topic modules, part 2](reference/evidence-topics-2.md#ai-and-agents)


## Forms and email

Forms, the notifications they send and the site's other automated email. The built-in submissions inbox of a hosted builder or a form service is covered here too.

### Forms

- <a id="form-001"></a>**FORM-001** Every form has correct input types
  - Recommended when `forms`
  - Verify (source, runtime): the field markup, and the keyboard each field brings up on a phone

- <a id="form-002"></a>**FORM-002** One-time codes and card numbers use `type="text"` with `inputmode="numeric"`, not `type="number"`, and accept spaces and dashes
  - Recommended when `forms`
  - Verify (source, runtime): the field markup, and a code pasted with spaces

- <a id="form-003"></a>**FORM-003** Field text of 16 CSS px or more avoids the focus zoom on iPhone ([WebKit source](https://github.com/WebKit/WebKit/blob/main/Source/WebKit/UIProcess/API/ios/WKWebViewIOS.mm))
  - Recommended when `forms`
  - Verify (runtime): a field focused in Safari on an iPhone

- <a id="form-004"></a>**FORM-004** Input is validated on the server, whatever the browser checks
  - Required when `forms`
  - Verify (live): an invalid submission sent straight to the endpoint with `curl`

- <a id="form-005"></a>**FORM-005** Email fields accept every valid address, including a plus tag, a long or new top-level domain and an internationalized domain
  - Recommended when `forms`
  - Verify (runtime, records): a test address of each kind submitted, and the message it receives

- <a id="form-006"></a>**FORM-006** Spam protection is privacy- and accessibility-respecting (honeypot, rate limiting, invisible challenge) before resorting to puzzles
  - Recommended when `forms`
  - Verify (source, runtime): the protection in use on each form, and what a person meets when it triggers

- <a id="form-007"></a>**FORM-007** A person a challenge wrongly blocks has another route (a different challenge or a contact address)
  - Required when `forms`
  - Verify (runtime): the challenge failed on purpose, and the route offered

- <a id="form-008"></a>**FORM-008** An oversized payload fails cleanly
  - Recommended when `forms`
  - Verify (runtime): a submission over the size limit, by hand or by script

- <a id="form-009"></a>**FORM-009** Submissions are stored or queued before any downstream call (CRM, email, webhook), with an alert when delivery fails
  - Required when `forms`
  - Verify (runtime, records): a submission made while the downstream service is unreachable, kept and alerted

- <a id="form-010"></a>**FORM-010** A form submission arrives where someone reads it: it reaches a monitored destination. The thank-you message is not proof
  - Required when `forms`
  - Verify (records): a matching test entry at the destination

- <a id="form-011"></a>**FORM-011** Submissions are kept for the recorded retention period
  - Recommended when `forms`
  - Verify (records): the retention setting of the inbox or the store that holds them

- <a id="form-012"></a>**FORM-012** Each submission is confirmed to the user
  - Recommended when `forms`
  - Verify (runtime, records): the message a test submission shows, and whether it can be kept (an email or a reference)

- <a id="form-013"></a>**FORM-013** Invalid input, an interrupted submission and a retry are handled. A retry makes no duplicate. The same holds for orders and bookings
  - Required when `forms` or `shop` or `bookings`
  - Verify (runtime): each of the three cases by hand and the destination checked for duplicates. A refresh and a Back after success submit nothing

- <a id="form-014"></a>**FORM-014** A process of several steps lists its steps and marks the current one, says at the start what documents or information it will need and lets the user go back a step without losing what was entered
  - Recommended when `forms`
  - Verify (runtime): the process walked through, with a step back from the middle and from the last step

- <a id="form-015"></a>**FORM-015** Automatic replies never echo submitted text or links to an unverified address, so the form cannot relay someone else's text or links from the site's domain
  - Required when `forms`
  - Verify (runtime): a submission that gives a third party's address and a link, and the reply that address gets

### Form notifications and automated email

- <a id="mail-001"></a>**MAIL-001** Form notifications are sent with the site's own domain in `From` and the visitor in `Reply-To`. A visitor's address in `From` can fail DMARC, and the receiver may then quarantine or reject the message
  - Required when `email`
  - Verify (records): the headers of a received notification

- <a id="mail-002"></a>**MAIL-002** Where a submission is sensitive, the notification carries a link, not the contents
  - Required when `email`
  - Verify (records): a received notification for a sensitive form

- <a id="mail-003"></a>**MAIL-003** Hard bounces and spam complaints feed a suppression list automatically, shared by every system that sends. Soft bounces follow a retry policy
  - Recommended when `email`
  - Verify (records): a bounced test address, found on the list of each sending system

- <a id="mail-004"></a>**MAIL-004** Transactional email comes from an authenticated domain (SPF, DKIM, DMARC alignment)
  - Required when `email`
  - Verify (records): the `Authentication-Results` header of a received message

- <a id="mail-005"></a>**MAIL-005** Emails have a plain-text part and real text with headings and alt text. They stay readable in dark mode and with images off
  - Recommended when `email`
  - Verify (runtime): each template in a mail client, in dark mode and with images off

- <a id="mail-006"></a>**MAIL-006** Automated messages have defined triggers, recipients, owners and maintained templates
  - Recommended when `email`
  - Verify (records): the list of automated messages, each with its trigger, recipient and owner

- <a id="mail-007"></a>**MAIL-007** Every automated email says how to reach a person, and a no-reply message names another route
  - Recommended when `email`
  - Verify (records): one received message of each template

- <a id="mail-008"></a>**MAIL-008** Automated emails are tested end to end, including intended recipient and template. Missing data, localization, links, duplicate prevention, delivery failures and unsubscribe behavior are tested where applicable
  - Recommended when `email`
  - Verify (runtime, records): each message triggered with test data, and the result received

- <a id="mail-009"></a>**MAIL-009** Transactional and promotional mail stay distinct in purpose and, at volume, in sending subdomain or stream, so marketing complaints do less harm to critical mail. A provider can still pause a whole account
  - Recommended when `email`
  - Verify (records): the sending domain or stream of each kind of mail

- <a id="mail-010"></a>**MAIL-010** HTML email is tested in target clients with real accounts or a preview service such as [Litmus](https://www.litmus.com/email-testing), including mobile layouts and assistive technology. A browser preview alone does not establish email-client compatibility
  - Recommended when `email`
  - Verify (records): the test results for each target client

- <a id="mail-011"></a>**MAIL-011** An email action link (sign-in, confirmation, reset, unsubscribe) still works after an automated fetch
  - Required when `email`
  - Verify (live, runtime): `curl -sL` the link, then complete it in a browser

### Related

- [A11Y-033](#a11y-033) holds visible labels and accessible error messages, and [A11Y-038](#a11y-038) holds `autocomplete` tokens
- [I18N-003](#i18n-003) keeps forms open to names, addresses and phone numbers of every culture
- [SEC-012](#sec-012) rate limits the endpoints behind forms and throttles rapid repeat submissions
- [DNS-008](#dns-008) to [DNS-011](#dns-011) hold the records of a sending domain, and [MKT-007](#mkt-007) the law on marketing messages
- [PRIV-029](#priv-029) and [PRIV-030](#priv-030) set the retention schedule that [FORM-011](#form-011) follows and delete submissions when it ends. [SEC-005](#sec-005) limits who can read the inbox
- [APP-019](#app-019) makes the links in email act on POST
- Evidence for these checks: [Evidence: topic modules, part 2](reference/evidence-topics-2.md#forms-and-email)


## Third parties and analytics

Scripts, fonts, embeds and services that come from someone else. How the site measures itself.

### Third-party services and embeds

- <a id="third-001"></a>**THIRD-001** An inventory exists of every third-party script, font, embed, API and SaaS, with owner, purpose, data shared and cost
  - Recommended when `third-party`
  - Verify (records, runtime): the inventory, against the third-party requests in the DevTools Network panel

- <a id="third-002"></a>**THIRD-002** Each addition is justified against performance, privacy, security and accessibility cost
  - Recommended when `third-party`
  - Verify (records): the reason recorded for each entry in the inventory

- <a id="third-003"></a>**THIRD-003** Embeds and widgets (maps, video, social, live chat) are lazy-loaded behind facades and privacy-enhanced modes
  - Recommended when `embeds`
  - Verify (runtime): the requests a page makes before anyone clicks an embed

- <a id="third-004"></a>**THIRD-004** A tag manager is a deploy path that can bypass code review: publishing rights are limited, changes are approved, and the container is in the inventory
  - Required when `third-party`
  - Verify (records): who can publish the container, the approval of its last change and its entry in the inventory

- <a id="third-005"></a>**THIRD-005** The same holds for CMS fields that accept raw HTML or script: they are a deploy path that can bypass code review, so editing rights are limited and changes are approved
  - Required when `cms`
  - Verify (records): which fields accept raw HTML or script, which roles can edit them and the approval of the last change

### Analytics and measurement

- <a id="anlt-001"></a>**ANLT-001** KPIs and a measurement plan are tied to the goals in [Project](#project)
  - Recommended
  - Verify (records): the plan, with a measure for each goal

- <a id="anlt-002"></a>**ANLT-002** Data is collected using the least invasive tool that answers the questions (cookieless by default). Analytics are cookieless ([Plausible](https://plausible.io/data-policy), [Fathom](https://usefathom.com/data), [Umami](https://umami.is/docs/faq), [GoatCounter](https://www.goatcounter.com/), [Cloudflare Web Analytics](https://www.cloudflare.com/web-analytics/)) or consent-gated. A cookieless tool is still checked against the consent rules that apply
  - Required when `analytics`
  - Verify (runtime): the cookies and storage the analytics tool sets, before and after a consent choice

- <a id="anlt-003"></a>**ANLT-003** Event and UTM naming conventions are documented
  - Recommended when `analytics`
  - Verify (records): the written conventions, against the events in the tool

- <a id="anlt-004"></a>**ANLT-004** Analytics miss visits: blockers, refused consent and browser privacy features remove a share. Some tools fill the gap with modeled estimates. Business-critical numbers (orders, sign-ups, leads) come from server records, with analytics as the estimate
  - Recommended when `analytics`
  - Verify (records): the source named for each business-critical number in a report

- <a id="anlt-005"></a>**ANLT-005** Internal, test and non-production traffic stays out of production data, and campaign parameters never appear on internal links
  - Recommended when `analytics`
  - Verify (records, live): the filters of the tool, and a crawl of internal links for campaign parameters

- <a id="anlt-006"></a>**ANLT-006** Bot traffic, AI crawlers and AI referrals are identified and segmented: AI crawlers are measured apart from people, and AI referrals apart from other referrals
  - Recommended when `analytics`
  - Verify (records): the segments in the analytics tool or in the server logs

- <a id="anlt-007"></a>**ANLT-007** Real-user Core Web Vitals data is collected
  - Recommended
  - Verify (records): the field data and where it comes from

- <a id="anlt-008"></a>**ANLT-008** Session replay, heatmaps, A/B tests and third-party chat tools that record conversations are used only after privacy review and with the consent the applicable law asks for
  - Required
  - Verify (records, runtime): the review on file, and the tool loading only after consent

- <a id="anlt-009"></a>**ANLT-009** Experiments do not hide the page while they load (anti-flicker snippets delay LCP)
  - Recommended
  - Verify (runtime): a performance trace of a page under experiment

- <a id="anlt-010"></a>**ANLT-010** An experiment has its hypothesis, sample size, stopping rule and guardrail metrics set before it starts
  - Recommended
  - Verify (records): the plan written before the last experiment started

- <a id="anlt-011"></a>**ANLT-011** An experiment shows crawlers what users see
  - Recommended
  - Verify (live): a variant page fetched with a crawler's user agent, beside the same page in a browser

- <a id="anlt-012"></a>**ANLT-012** An experiment gets a review first when it varies price or eligibility
  - Required
  - Verify (records): the review on file for each such experiment

- <a id="anlt-013"></a>**ANLT-013** Data is analyzed on a set cadence against the KPIs, and retention limits are set
  - Recommended when `analytics`
  - Verify (records): the last review, and the retention setting of the tool

- <a id="anlt-014"></a>**ANLT-014** Analytics, conversions and consent states are verified with test events
  - Recommended when `analytics`
  - Verify (runtime): a test visit and a test conversion, seen in the tool with consent given and limited to what the consent mode allows when it is refused

### Related

- [PRIV-006](#priv-006) keeps host and CDN features that inject scripts or cookies off unless a recorded decision enables them
- [PRIV-019](#priv-019) assesses third-party fonts and embeds for storage, tracking and transfers, and [MKT-016](#mkt-016) keeps trackers out of social embeds and share buttons
- [A11Y-006](#a11y-006) and [A11Y-008](#a11y-008) hold third-party components to the accessibility target
- [CLNT-006](#clnt-006) covers what happens when a third party fails, and [SEC-004](#sec-004) covers third-party code
- [PERF-001](#perf-001) sets the Core Web Vitals targets that [ANLT-007](#anlt-007) measures
- Evidence for these checks: [Evidence: topic modules, part 2](reference/evidence-topics-2.md#third-parties-and-analytics)


## Testing

The core tasks that show the site does its job, quality assurance and the upkeep of the code.

### Principles

- Browser emulation, automation and [accessibility scanners](https://www.w3.org/WAI/test-evaluate/) do not replace real-device and human evaluation
- All code is valid and standards-compliant
- Views are data-centric, so content can be managed without breaking them
- Code is modular. Repeated assets (e.g. icons) are generated from a single source of truth

### Core tasks

- <a id="task-001"></a>**TASK-001** Each top task from [Project](#project) has an entry point, an expected result and a proof
  - Recommended
  - Verify (records): the written list

- <a id="task-002"></a>**TASK-002** Each task completes on a phone and by keyboard alone, starting from a page other than the home page
  - Required
  - Verify (runtime): each task run by hand, once on a phone and once by keyboard

- <a id="task-003"></a>**TASK-003** A representative visitor can find and understand the answer they came for
  - Recommended
  - Verify (runtime): an observed test

- <a id="task-004"></a>**TASK-004** The same tasks pass on the live site with test data and again on a schedule
  - Recommended
  - Verify (live, records): the tasks run on the live site, and the date of the last scheduled run

### Quality assurance

- <a id="qa-001"></a>**QA-001** A browser/device matrix and an assistive-technology matrix are defined and tested
  - Recommended
  - Verify (records): the two matrices, with the result for each cell. Where visitors arrive from social or messaging apps, the matrix includes an in-app browser, with sign-in and checkout tried there

- <a id="qa-002"></a>**QA-002** Each core task is varied along the dimensions that break it, and the sample tested is recorded. Role: signed out, each permission level, a second account. State: first use, empty, error, retry, expired session. Data: missing, longest, malformed, duplicate. Environment: small screen, assistive technology, slow or lost network. Time: time zones, a daylight-saving change, two people editing at once. Lifecycle: create, change, export, delete
  - Recommended
  - Verify (records): the recorded sample for each task

- <a id="qa-003"></a>**QA-003** Top tasks are tested with real users, including people who use assistive technology, and the findings are acted on
  - Recommended
  - Verify (records): the sessions held, the findings and what changed

- <a id="qa-004"></a>**QA-004** Repeatable checks cover HTML, links, accessibility and performance. They run before release, in continuous integration (CI) where available, and manual checks are recorded for the rest
  - Recommended
  - Verify (source, records): the last run of each check, for example Nu Html Checker, lychee, axe and Lighthouse

- <a id="qa-005"></a>**QA-005** Repeatable checks cover visual regressions
  - Recommended
  - Verify (source, records): the reviewed baselines and the last comparison run

- <a id="qa-006"></a>**QA-006** Where automation is worthwhile, critical browser journeys are automated with a suitable open-source runner, such as [Playwright](https://playwright.dev/docs/ci-intro), [Cypress](https://docs.cypress.io/app/continuous-integration/overview) or [Selenium](https://www.selenium.dev/documentation/). Hosted services such as [BrowserStack](https://www.browserstack.com/docs/automate/playwright) can extend browser/device coverage. The choice follows support needs, cost and maintenance effort
  - Recommended
  - Verify (source): the automated journeys and their last run

- <a id="qa-007"></a>**QA-007** Tests use isolated test data, reliable assertions and reviewed visual baselines. Failure evidence is retained, secrets in traces are protected and flaky tests are fixed
  - Recommended
  - Verify (source, records): the test data setup, and the handling of the last failed and the last flaky test

- <a id="qa-008"></a>**QA-008** Bugs are tracked, triaged and fixed
  - Recommended
  - Verify (records): the tracker, with the open bugs and their priorities

- <a id="qa-009"></a>**QA-009** DevTools Issues panel is clear on core pages, or each issue is recorded
  - Recommended
  - Verify (runtime): the Issues panel on each core page

### Maintainability and scalability

- <a id="code-001"></a>**CODE-001** The architecture is no more complex than the problem needs, fits expected load and has a known path to 10 times that
  - Recommended
  - Verify (records): the architecture decision, with the expected load and the path to ten times it

- <a id="code-002"></a>**CODE-002** Linting, formatting and type checking are enforced
  - Recommended
  - Verify (source): the configuration, and the step that fails a change that breaks it

- <a id="code-003"></a>**CODE-003** Changes are recoverable through version control or platform history
  - Required
  - Verify (source, records): an earlier version of a page or file restored

- <a id="code-004"></a>**CODE-004** Protected branches and code review are used where the workflow warrants them
  - Recommended
  - Verify (records): the branch settings of the repository

- <a id="code-005"></a>**CODE-005** Builds are reproducible (lockfiles, pinned runtime versions)
  - Recommended
  - Verify (source): the lockfile and the pinned runtime version, and a clean build that matches

- <a id="code-006"></a>**CODE-006** Dependencies are updated on a schedule
  - Recommended
  - Verify (records): the schedule, and the date of the last update

### Related

- [CLNT-003](#clnt-003) holds core content without JavaScript, and [CLNT-006](#clnt-006) holds third-party failure
- [FORM-010](#form-010), [FORM-013](#form-013), [FORM-008](#form-008) and [FORM-015](#form-015) hold the form tests: delivery, retry, oversized payloads and automatic replies. [SEC-012](#sec-012) holds throttling
- [MAIL-011](#mail-011) holds email action links that survive an automated fetch
- [CONT-001](#cont-001) holds proofreading, and [A11Y-003](#a11y-003) and [A11Y-004](#a11y-004) the automated scan and the screen-reader tests
- [Launch and operations](#launch-and-operations) holds the schedule on which [TASK-004](#task-004) runs again
- Evidence for these checks: [Evidence: topic modules, part 2](reference/evidence-topics-2.md#testing)


## Launch and operations

The steps before, on and after launch day, then what keeps the site running and what lets someone else take it over.

### Launch strategy

- <a id="lnch-001"></a>**LNCH-001** A launch owner and a written launch checklist exist, and go/no-go is an explicit decision
  - Recommended
  - Verify (records): the owner, the checklist and the recorded decision

- <a id="lnch-002"></a>**LNCH-002** Soft vs hard launch is decided, and the announcement plan is ready
  - Recommended
  - Verify (records): the decision and the plan

- <a id="lnch-003"></a>**LNCH-003** Launch falls at a low-traffic time with the team available afterward. It does not fall just before a weekend or holiday
  - Recommended
  - Verify (records): the launch date and who is on call after it

- <a id="lnch-004"></a>**LNCH-004** A redesign, a platform change, a URL restructure and a domain change are separate launches where there is a choice. Each added change makes a traffic drop harder to diagnose
  - Recommended when `replacing`
  - Verify (records): the launch plan, with the changes each launch carries

### Pre-launch

Checks that live in other modules are confirmed again before launch.

| Area | Confirmed again | Checks |
|---|---|---|
| Site and content | Staging behind auth | [INFRA-015](#infra-015) |
| Site and content | The secret scan | [SEC-007](#sec-007) |
| Site and content | HTTPS and renewal on each production hostname | [SEC-003](#sec-003) |
| Site and content | The redirect map | [URL-004](#url-004) |
| Site and content | Proofreading and quality | [CONT-001](#cont-001), [CONT-003](#cont-003) |
| Site and content | The Markdown specimen page | [CONT-013](#cont-013) |
| Site and content | The review of component states and themes | [DSGN-003](#dsgn-003) |
| Tests and accounts | The test matrices and repeatable checks | [QA-001](#qa-001), [QA-004](#qa-004) |
| Tests and accounts | The DevTools Issues panel | [QA-009](#qa-009) |
| Tests and accounts | Forms and automated email, end to end | [FORM-010](#form-010), [MAIL-008](#mail-008) |
| Tests and accounts | Analytics test events | [ANLT-014](#anlt-014) |
| Tests and accounts | The search consoles | [SEO-007](#seo-007) |
| Tests and accounts | Budgets and spend caps | [INFRA-009](#infra-009) |
| Tests and accounts | Backups | [OPS-006](#ops-006) |
| Tests and accounts | Rollback | [INFRA-017](#infra-017) |

- <a id="lnch-005"></a>**LNCH-005** A named owner approves release, with legal and other stakeholder review where required
  - Recommended
  - Verify (records): the approval, with its date and the reviews it rests on

- <a id="lnch-006"></a>**LNCH-006** No placeholder text, sample data, default icons or `localhost`/staging URLs remain
  - Recommended
  - Verify (source, live): a search of the built site for placeholder strings, `localhost` and the staging hostname

- <a id="lnch-007"></a>**LNCH-007** Content migrated completely: counts match the inventory, with media, metadata and internal links carried over
  - Recommended when `replacing`
  - Verify (records, live): the page and media counts of the old and the new site, and a crawl for broken internal links

- <a id="lnch-008"></a>**LNCH-008** Where the old site has accounts or customers: accounts, orders, subscriptions, payment tokens, consent records and suppression lists migrated and reconciled. Password hashes carried over and upgraded at next sign-in where the old system exports them and the new one can check them, not reset in bulk. Users told ahead of any step they must take
  - Required when `replacing`
  - Verify (records, runtime): the reconciliation counts, the notice sent to users with its date and a sign-in with an account from the old site

- <a id="lnch-009"></a>**LNCH-009** Content, orders and sign-ups frozen on the old site from the final export until cutover, or a plan carries late changes across
  - Required when `replacing`
  - Verify (records): the freeze notice, or the plan for late changes

- <a id="lnch-010"></a>**LNCH-010** Rankings, traffic and top landing pages recorded as a baseline
  - Recommended when `replacing`
  - Verify (records): the baseline, dated before the launch

- <a id="lnch-011"></a>**LNCH-011** DNS TTLs lowered to 300 s at least one old TTL ahead (the largest old TTL sets the wait, delegations included)
  - Recommended when `dns-move`
  - Verify (live): `dig` on each record that will change

- <a id="lnch-012"></a>**LNCH-012** New host tested under the production hostname before DNS moves (`curl --resolve` or a hosts-file entry)
  - Recommended when `dns-move`
  - Verify (live): `curl --resolve` against the new host, for a page, a redirect and the 404

- <a id="lnch-013"></a>**LNCH-013** Where the nameservers move: the full DNS zone exported, or listed record by record where the provider has no export. Mail and verification records recreated before a nameserver move, then mail tested both ways
  - Required when `dns-move`
  - Verify (records, live): the export, the zone at the new nameservers and a message sent each way

- <a id="lnch-014"></a>**LNCH-014** Where the nameservers move and DNSSEC is on: `DS` record removed and expired before a nameserver move, unless DNSSEC keys are migrated
  - Required when `dns-move`
  - Verify (live): `dig DS` at the parent zone

- <a id="lnch-015"></a>**LNCH-015** Where the registrar changes: registrar transfer done before any change to registrant details (under ICANN's [Transfer Policy](https://www.icann.org/en/contracted-parties/accredited-registrars/resources/domain-name-transfers/policy), a material change of registrant name, organization or email, not a typo fix, starts a 60-day transfer lock unless the registrar lets the registrant opt out first. Country-code domains follow their registry's rules)
  - Recommended when `dns-move`
  - Verify (records): the order of the two steps in the plan

- <a id="lnch-016"></a>**LNCH-016** Each locale reviewed in context by a fluent reviewer: reciprocal `hreflang`, legal pages, emails, error states, text expansion and RTL
  - Recommended when `multilingual`
  - Verify (records): the review of each locale, with its reviewer

- <a id="lnch-017"></a>**LNCH-017** Live keys, endpoints and webhooks replace sandbox ones, where the site has payments or other sandboxed integrations. For payments, the processor's go-live checks pass and the first real payment is reconciled. A test with a real card is made only where the processor's terms allow it
  - Required
  - Verify (records, runtime): the keys in the production configuration, and the first real payment reconciled

- <a id="lnch-018"></a>**LNCH-018** Support, sales and editors briefed on what changes and who answers what the launch brings in
  - Recommended
  - Verify (records): the briefing and who received it

### Launch day

Confirmed again on launch day:

| Confirmed again | Checks |
|---|---|
| The response headers on a page and on the 404 | [HDR-018](#hdr-018) |
| Edge bot rules against `robots.txt` | [AI-003](#ai-003), [AI-004](#ai-004) |
| The platform hostname | [URL-005](#url-005) |
| Sitemap submission | [SEO-008](#seo-008) |
| Share previews | [MKT-025](#mkt-025) |
| Map and search profiles | [SEO-018](#seo-018) |
| A test alert that reaches its owner | [OPS-010](#ops-010) |

- <a id="lnch-019"></a>**LNCH-019** Pre-launch `noindex` and access gate removed, only from pages meant to be public
  - Recommended
  - Verify (live): `curl -sI` on public pages for `X-Robots-Tag` and the gate, and the `robots` meta value

- <a id="lnch-020"></a>**LNCH-020** Private areas still refuse a signed-out visitor. Staging stays protected
  - Required
  - Verify (live): each private area and the staging address, requested signed out

- <a id="lnch-021"></a>**LNCH-021** Any `robots.txt` and sitemap answer on the live host, and the served `robots.txt` matches the repository copy
  - Recommended
  - Verify (live): `curl -s` on both, and a diff of `robots.txt` against the repository

- <a id="lnch-022"></a>**LNCH-022** On the live host, redirects, canonical, 404 status and HTTPS are verified. Cookies and storage match the inventory
  - Required
  - Verify (live, runtime): `curl -sI` on a page, a redirect and a missing URL. Then DevTools → Application against the inventory

- <a id="lnch-023"></a>**LNCH-023** `/.git/HEAD`, `/.env`, backup files and agent or tool configuration (`/AGENTS.md`, `/.mcp.json`) answer `404` on the live host unless published on purpose
  - Required
  - Verify (live): `curl -sI` on each path

- <a id="lnch-024"></a>**LNCH-024** The live site is the intended release, checked by a build marker, a version string or a known change. A failed deploy can leave the old version serving
  - Recommended
  - Verify (live): the marker on the live site, against the release

- <a id="lnch-025"></a>**LNCH-025** Ad destinations, email templates, social profiles and app deep links point at live URLs
  - Recommended when `replacing`
  - Verify (live): each destination followed

- <a id="lnch-026"></a>**LNCH-026** Announce, on a hard launch
  - Recommended
  - Verify (records): the announcement sent on each planned channel

### Post-launch (first 4–8 weeks)

Finished after launch: the HSTS ramp ([HDR-002](#hdr-002)) and, where preload was decided, the submission to hstspreload.org ([HDR-003](#hdr-003)).

- <a id="lnch-027"></a>**LNCH-027** Daily errors, 404s, uptime. Weekly index coverage, Core Web Vitals and analytics baselines
  - Recommended
  - Verify (records): the daily and weekly notes of the first weeks

- <a id="lnch-028"></a>**LNCH-028** A search for the site's name shows the right page, title and description in each index that matters
  - Recommended when `indexed`
  - Verify (live): the search run in each engine

- <a id="lnch-029"></a>**LNCH-029** A retrospective is held after launch
  - Recommended
  - Verify (records): the notes and the actions taken from them

- <a id="lnch-030"></a>**LNCH-030** Rankings and traffic compared with the pre-launch baseline
  - Recommended when `replacing`
  - Verify (records): the comparison, and the likely cause recorded for each material drop

- <a id="lnch-031"></a>**LNCH-031** The old site and its unused hosting, accounts and DNS records are decommissioned, while the domain and redirects stay indefinitely
  - Required when `replacing`
  - Verify (records, live): the closed accounts, and the old addresses still redirecting

### Monitoring and operations

- <a id="ops-001"></a>**OPS-001** Uptime, certificate renewal and expiry and domain expiry are monitored with alerts to a named person
  - Required
  - Verify (records): each monitor and the person its alert reaches. [OPS-011](#ops-011) says what an uptime check asserts beyond the status

- <a id="ops-002"></a>**OPS-002** Unexpected certificates (Certificate Transparency logs) and DNS changes are monitored with alerts to a named person
  - Recommended
  - Verify (records): each monitor and the person its alert reaches

- <a id="ops-003"></a>**OPS-003** Client-side errors, 404s and redirect chains are reviewed
  - Recommended
  - Verify (records): the last review and what it changed

- <a id="ops-004"></a>**OPS-004** Error telemetry scrubs form input, URL tokens and personal data before it leaves the browser
  - Required
  - Verify (runtime): an error forced on a filled form, and the report that is sent

- <a id="ops-005"></a>**OPS-005** Security reports (CSP violations, `security.txt` contact) reach someone who acts on them
  - Recommended
  - Verify (records): a test report to each address, answered

- <a id="ops-006"></a>**OPS-006** Backups exist and restores are tested
  - Required
  - Verify (records): the last backup, and the date and result of the last restore test

- <a id="ops-007"></a>**OPS-007** There is an incident plan
  - Recommended
  - Verify (records): the plan, with who decides and who is told

- <a id="ops-008"></a>**OPS-008** There is a fast way to post a site-wide notice or switch to maintenance or read-only mode. Larger sites also have a status page
  - Recommended
  - Verify (runtime, live): the notice and the maintenance mode switched on in a test environment, and the address of the status page

- <a id="ops-009"></a>**OPS-009** Alerts, the status page and incident contacts do not depend on what they watch: not mail at the monitored domain, not the same DNS, host or sign-in
  - Recommended
  - Verify (records): where each alert goes, and what the status page runs on

- <a id="ops-010"></a>**OPS-010** Monitors are tested: a deliberate failure raises the alert. Monitoring is on at launch, and a test alert reached its owner
  - Recommended
  - Verify (records): the test alert and who received it

- <a id="ops-011"></a>**OPS-011** Uptime checks assert expected content (a parked page or the previous release also answers `200`)
  - Recommended
  - Verify (records): the content rule of each uptime check

- <a id="ops-012"></a>**OPS-012** Scheduled jobs (backups, deletions, rebuilds) report in so that silence alerts
  - Recommended
  - Verify (records): a job held back on purpose, and the alert its silence raised

### Maintenance, governance and handover

- <a id="gov-001"></a>**GOV-001** Recurring tasks are scheduled with owners
  - Recommended
  - Verify (records): the schedule and its owners, against the table under Recurring maintenance

- <a id="gov-002"></a>**GOV-002** An expiry register lists everything with an end date and an owner: domains, certificates not renewed automatically, API keys, OAuth and SSO secrets, signing certificates, licenses, cards on file, `security.txt`, pinned AI model versions, third-party API version sunsets and runtime, framework and CMS end-of-life dates
  - Recommended
  - Verify (records): the register, with the next date for each entry

- <a id="gov-003"></a>**GOV-003** Accounts and billing belong to the organization, and credentials sit in its shared password manager, with no single point of failure
  - Required
  - Verify (records): the owner of each account, and a second person who can reach each one

- <a id="gov-004"></a>**GOV-004** Documentation (README, runbook, architecture decisions, vendor list) lets someone new take over
  - Recommended
  - Verify (source, records): the documents, read by someone new to the project

- <a id="gov-005"></a>**GOV-005** Contracts establish ownership or sufficient licenses for code, design and content, with rights and source files available for maintenance and transfer
  - Required
  - Verify (records): the clause in each contract, and where the source files are kept

- <a id="gov-006"></a>**GOV-006** An end-of-life plan exists: archive, redirects, data deletion and domain retention
  - Recommended
  - Verify (records): the plan

### Recurring maintenance

A schedule to start from. [GOV-001](#gov-001) asks that each task has an owner.

| Cadence | Task |
|---|---|
| Continuous | Dependabot/Renovate. Uptime, cert and domain alerts. CSP reports |
| Monthly | Routine dependency/CMS updates. Link check. 404 and analytics review. Core tasks on the live site, forms included. Zero-result site searches |
| Quarterly | Accessibility spot audit. Performance vs budgets. DNS review. Third-party inventory. Restore test. AI-crawler policy. `security.txt` expiry. Every `noindex` URL listed with its reason |
| Yearly | Legal pages and accessibility statement. Full WCAG audit. Content audit. Access review. Business listings. Regulations in scope. Browser support policy. Key and token rotation. Expiry register. Incident and rollback drill |
| On change | Re-audit privacy policy after vendor changes. Re-test share previews after meta changes. Revoke access the day a person or vendor leaves |

### Related

- Evidence for these checks: [Evidence: topic modules, part 2](reference/evidence-topics-2.md#launch-and-operations)


## User accounts

Applies when: `accounts`

Sign-in, passwords, passkeys, recovery and the account's own data.

### Checks

- <a id="acct-001"></a>**ACCT-001** A maintained identity provider or library in place of hand-rolled authentication
  - Required
  - Verify (source): the provider or library, and its version against the latest

- <a id="acct-002"></a>**ACCT-002** Passkeys/WebAuthn or MFA are offered
  - Required
  - Verify (runtime): a passkey or a second factor enrolled and used on a test account

- <a id="acct-003"></a>**ACCT-003** NIST SP 800-63B-4-aligned passwords: 15 characters minimum as the only factor or 8 with MFA, breached-password checks, no composition rules, periodic rotation or security questions. A password is changed when there is evidence it was compromised. A password refused as breached says why. NIST also recommends accepting 64 or more characters, allowing paste and offering to show the password as it is typed
  - Required, [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html)
  - Verify (runtime): a short, a long, a pasted and a known-breached password tried at sign-up

- <a id="acct-004"></a>**ACCT-004** Passwords are stored with a slow salted hash (Argon2id, scrypt or bcrypt) ([OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html))
  - Required
  - Verify (source): the hashing call and its parameters

- <a id="acct-005"></a>**ACCT-005** Session identifiers and other bearer tokens are not kept in `localStorage` or `sessionStorage`, where any script running on the site's pages can read them, unless a recorded decision says why ([OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html))
  - Recommended
  - Verify (runtime): the browser's storage inspected after sign-in, after a refresh and after sign-out

- <a id="acct-013"></a>**ACCT-013** Each sign-in, re-authentication included, issues a new session identifier and ends the previous one
  - Required, [OWASP ASVS 5.0.0 (7.2.4)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x16-V7-Session-Management.md)
  - Verify (runtime): the session cookie before and after sign-in, and the old value sent again

- <a id="acct-006"></a>**ACCT-006** An email address is verified before the account is trusted or linked to another sign-in method
  - Required
  - Verify (runtime): an account made with someone else's address, then a sign-in with a provider that asserts the same address

- <a id="acct-007"></a>**ACCT-007** State-changing requests are protected against cross-site request forgery (CSRF)
  - Required
  - Verify (runtime): a state-changing request sent from another origin without its token

- <a id="acct-008"></a>**ACCT-008** Responses do not reveal whether an account exists
  - Required
  - Verify (runtime): sign-in, sign-up and reset tried with a known and an unknown address, with the same answer and timing

- <a id="acct-009"></a>**ACCT-009** Recovery is as strong as sign-in
  - Required
  - Verify (runtime): the recovery flow of an account that has MFA, and of one whose only second factor is lost

- <a id="acct-014"></a>**ACCT-014** Changing the email address, phone number, MFA or other recovery details asks for full re-authentication first ([OWASP ASVS 5.0.0, 7.5.1](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x16-V7-Session-Management.md))
  - Recommended
  - Verify (runtime): each change tried in a signed-in session without the password or second factor

- <a id="acct-010"></a>**ACCT-010** A notice is sent when email, password or MFA changes
  - Required
  - Verify (runtime, records): each change made on a test account, and the notice received at the old address

- <a id="acct-011"></a>**ACCT-011** People can export their own data
  - Recommended
  - Verify (runtime): an export requested from a test account

- <a id="acct-012"></a>**ACCT-012** People can delete their account, which removes its data from every store in the inventory, apart from records the law requires the site to keep
  - Required
  - Verify (runtime, records): a test account deleted, and its data gone from the stores in the inventory, apart from the records kept by law, each with its retention period

### Related

- [HDR-016](#hdr-016) sets secure cookies
- [FILE-008](#file-008) holds `/.well-known/change-password` for password accounts, [FILE-009](#file-009) `/.well-known/webauthn` and [FILE-010](#file-010) `/.well-known/passkey-endpoints`
- [A11Y-036](#a11y-036) holds accessible authentication, and [I18N-005](#i18n-005) the comparison of typed identifiers
- [SEC-012](#sec-012) rate limits logins, and [APP-009](#app-009) and [APP-010](#app-010) cover sessions and what stays on the device after sign-out
- [Gated areas and portals](#gated-areas-and-portals) for what sits behind the sign-in
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#user-accounts)


## Gated areas and portals

Applies when: `gated`

Member, customer, partner or staff areas, intranets.

### Checks

- <a id="gate-001"></a>**GATE-001** Single sign-on (OIDC or SAML) with automated deprovisioning (SCIM) where organizations are the customers
  - Recommended
  - Verify (runtime, records): a test user removed at the identity provider, and the access that ends with it

- <a id="gate-002"></a>**GATE-002** Roles are enforced on the server
  - Required
  - Verify (runtime): each role's pages and actions requested as a lower role

- <a id="gate-003"></a>**GATE-003** Invitation and offboarding flows, where an organization manages who has access
  - Required
  - Verify (runtime): a member invited, then removed, with the sessions that end

- <a id="gate-004"></a>**GATE-004** An audit log of sign-ins and administrative actions
  - Required
  - Verify (records): the log entries for a test sign-in and a test change of role

- <a id="gate-005"></a>**GATE-005** Idle and absolute session timeouts
  - Required
  - Verify (runtime): a session left idle, and one kept active past the absolute limit

- <a id="gate-006"></a>**GATE-006** Private content sits behind authentication (not `noindex` alone) and out of shared caches, analytics URLs and link previews
  - Required
  - Verify (live, runtime): a private address requested signed out, with its cache headers and what a link preview of it shows

- <a id="gate-007"></a>**GATE-007** Support access is consented and logged
  - Required
  - Verify (records): the consent and the log entry of the last support session

- <a id="gate-008"></a>**GATE-008** Internal tools keep the accessibility target
  - Required
  - Verify (runtime): the checks of [Accessibility](#accessibility) run on the internal tool

### Related

- [User accounts](#user-accounts) for sign-in itself
- [APP-007](#app-007) to [APP-010](#app-010) hold authorization, sessions and what stays on the device
- [CACHE-008](#cache-008) keeps private pages out of the shared cache, and [LNCH-020](#lnch-020) confirms on launch day that private areas refuse a signed-out visitor
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#gated-areas-and-portals)


## E-commerce

Applies when: `shop`

Prices, checkout, orders and what the law asks of a seller.

### Checks

- <a id="shop-001"></a>**SHOP-001** The full price with taxes and unavoidable fees is shown before checkout. Where [the law asks for it](#uk-dmcc-act-2024-us-ftc-rules-rosca-and-state-auto-renewal-laws) (the UK, California, US live-event tickets and short-term lodging), the advertised price itself includes the unavoidable fees
  - Required
  - Verify (runtime): the price on a product page, against the total at the last step

- <a id="shop-002"></a>**SHOP-002** Product pages and the cart show stock and delivery estimates
  - Recommended
  - Verify (runtime): a product page and the cart

- <a id="shop-003"></a>**SHOP-003** For digital goods and services, the page says before purchase how and when access arrives, how long it lasts if it ends and what devices or software it is known to work with
  - Required when `eu`, [EU consumer law](#eu-consumer-law-consumer-rights-directive-as-amended-omnibus-directive-gpsr), Consumer Rights Directive Article 6(1)(g), (o), (r) and (s). Recommended otherwise
  - Verify (runtime): the product page read before paying, then a test purchase followed to the delivered access

- <a id="shop-004"></a>**SHOP-004** Delivery restrictions and the accepted means of payment are shown by the start of the ordering process, not first at the payment step
  - Required when `eu`, [EU consumer law](#eu-consumer-law-consumer-rights-directive-as-amended-omnibus-directive-gpsr). Recommended otherwise
  - Verify (runtime): the product and cart pages read before checkout starts, for a region that is served and one that is not

- <a id="shop-005"></a>**SHOP-005** Buyers can check out without an account
  - Recommended
  - Verify (runtime): an order placed without an account

- <a id="shop-006"></a>**SHOP-006** The payment methods each market expects (wallets, local methods)
  - Recommended
  - Verify (runtime): the methods offered to a buyer in each market served

- <a id="shop-007"></a>**SHOP-007** Where payment is not taken at once (a pre-order, a back-order, a free trial), the page says when it will be
  - Required when `eu`, [EU consumer law](#eu-consumer-law-consumer-rights-directive-as-amended-omnibus-directive-gpsr), Consumer Rights Directive Article 6(1)(g). Recommended otherwise
  - Verify (runtime, records): the order review page, against the time the test payment was captured

- <a id="shop-008"></a>**SHOP-008** Duties and import fees are shown for cross-border orders
  - Required
  - Verify (runtime): an order to another country, before payment

- <a id="shop-009"></a>**SHOP-009** Paid or boosted placement in listings is labeled
  - Required
  - Verify (runtime): a listing that holds a boosted item

- <a id="shop-010"></a>**SHOP-010** Coupons, credits and referrals are checked on the server against stacking and replay
  - Required
  - Verify (runtime): a code used twice, and two codes sent together straight to the endpoint

- <a id="shop-011"></a>**SHOP-011** An accessible checkout including hosted payment fields
  - Required
  - Verify (runtime): an order placed by keyboard alone and with a screen reader

- <a id="shop-012"></a>**SHOP-012** Each order is confirmed by email
  - Required
  - Verify (records): the confirmation of a test order

- <a id="shop-013"></a>**SHOP-013** An order has one reference, shown on the confirmation page and in the email. An invoice, where one is issued, can be fetched again later from the account or a secure link
  - Recommended
  - Verify (runtime, records): a test order, its reference in both places and its invoice downloaded a second time

- <a id="shop-014"></a>**SHOP-014** A returns policy that states the time limit, how and where to return, who pays for the return and when and how a refund is made
  - Required
  - Verify (live): the policy, linked from the product page and the checkout

- <a id="shop-015"></a>**SHOP-015** Before an order, the store says how to complain, with its complaint handling policy where it has one
  - Required when `eu`, [EU consumer law](#eu-consumer-law-consumer-rights-directive-as-amended-omnibus-directive-gpsr), Consumer Rights Directive Article 6(1)(d) and (g). Recommended otherwise
  - Verify (live): the published route, reachable before the order

- <a id="shop-018"></a>**SHOP-018** A complaint is acknowledged with a reference and the next step
  - Recommended
  - Verify (records): the acknowledgment of a test complaint

- <a id="shop-016"></a>**SHOP-016** Product data (`Product` markup, merchant feeds) matches the page
  - Recommended
  - Verify (live): the price and availability in the markup and in the feed, against the product page

- <a id="shop-017"></a>**SHOP-017** A marketplace collects, checks and shows who its sellers are. In the EU a marketplace where consumers buy from traders obtains each trader's details and makes its best efforts to check them, unless it is run by a micro or small enterprise. In the US the marketplace collects and verifies the details of each high-volume third-party seller: one with 200 or more sales of new or unused consumer products and $5,000 or more in revenue in any 12 months of the last 24. Once such a seller's annual revenue on that marketplace reaches $20,000, buyers see its name, address and contact details on its listings, or in the order confirmation and the account's transaction history. A seller who works only from home gives a narrower disclosure
  - Required when `eu` or `us`, [EU Digital Services Act](#eu-digital-services-act) and [US INFORM Consumers Act](https://www.ftc.gov/business-guidance/resources/informing-businesses-about-inform-consumers-act). Recommended otherwise
  - Verify (runtime, records): a listing with its seller details, and the verification on file

### Related

- [Payments](#payments) and [Subscriptions, memberships and paywalls](#subscriptions-memberships-and-paywalls), where [SUBS-006](#subs-006) keeps cancellation as easy as sign-up
- [REG-005](#reg-005) to [REG-011](#reg-011) hold the consumer-law items for the EU, such as the withdrawal function ([REG-006](#reg-006)). [Regulations and standards](#regulations-and-standards) lists what other markets ask
- [A11Y-037](#a11y-037) lets a buyer reverse an order afterward or review and correct it before it is final
- [PAGE-005](#page-005) holds the terms page, and [I18N-008](#i18n-008) the EU rule against geo-blocking
- [SEO-016](#seo-016) holds the `Product` markup itself
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#e-commerce)


## Payments

Applies when: `payments`

Stores, subscriptions, bookings and donations. The rule set behind several of these checks is PCI DSS v4.0.1, listed with its dates in [Regulations and standards](#pci-dss-v401).

### Checks

- <a id="pay-001"></a>**PAY-001** A seller of record is named, or for a donation the organization that receives it: a merchant-of-record service, or the site itself with the tax registration, collection and filing its sales call for
  - Required
  - Verify (records): the contract with the service, or the tax registrations and the last filing

- <a id="pay-002"></a>**PAY-002** PCI DSS v4.0.1 scope is minimized via the processor's hosted payment page or hosted payment fields. PCI DSS also allows integrations with a wider scope, where the merchant's own site serves part of the payment page ([FAQ 1291](https://www.pcisecuritystandards.org/faqs/1291/)). Keeping the scope small is this reference's default
  - Required
  - Verify (runtime, records): the payment page or the card fields are served by the processor, and the self-assessment questionnaire on file matches the integration

- <a id="pay-003"></a>**PAY-003** Payment-page scripts are inventoried and monitored (requirements 6.4.3 and 11.6.1, or, where the page embeds the processor's payment form, the SAQ A confirmation that the site is not susceptible to script attacks)
  - Required, PCI DSS v4.0.1 ([FAQ 1588](https://www.pcisecuritystandards.org/faqs/1588/))
  - Verify (records, runtime): the inventory against the scripts the payment page loads, and an alert raised by a changed script

- <a id="pay-004"></a>**PAY-004** Prices, stock and totals are computed on the server
  - Required
  - Verify (runtime): a request with an altered price or quantity is refused or recomputed

- <a id="pay-005"></a>**PAY-005** Money is held as integer minor units or decimals with its currency and written rounding rules, never binary floating point
  - Required
  - Verify (source): the amount fields in the schema and the code that rounds

- <a id="pay-006"></a>**PAY-006** A scheduled reconciliation runs against the processor's records
  - Recommended
  - Verify (records): the schedule and the last report, with its differences resolved

- <a id="pay-007"></a>**PAY-007** Payment requests are idempotent
  - Required
  - Verify (runtime): the same request sent twice charges once

- <a id="pay-008"></a>**PAY-008** Webhooks are signed
  - Required
  - Verify (runtime): a webhook with a missing or altered signature is refused

- <a id="pay-009"></a>**PAY-009** 3-D Secure is used where required
  - Required
  - Verify (runtime, records): a test card that calls for the challenge, and the processor setting

- <a id="pay-010"></a>**PAY-010** Refund and chargeback handling is in place
  - Required
  - Verify (records, runtime): the written procedure, and one refund carried through in test mode

- <a id="pay-011"></a>**PAY-011** Card-testing controls on every card form (donation forms included)
  - Required
  - Verify (runtime): repeated declined attempts meet a limit and then a challenge

- <a id="pay-012"></a>**PAY-012** Wallet domain verification (Apple Pay), where wallets are offered: the domain association file at the path Apple or the payment provider names (`/.well-known/apple-developer-merchantid-domain-association`, with `.txt` when the domain is registered in Apple's developer account, as [Apple's merchant registration guide](https://developer.apple.com/documentation/applepaywebmerchantregistrationapi/preparing-merchant-domains-for-verification) and [TN3103](https://developer.apple.com/documentation/technotes/tn3103-apple-pay-on-the-web-troubleshooting-guide) say) is kept in place through redesigns
  - Recommended
  - Verify (live, runtime): the verification file answers on the live host, and the wallet button completes a test payment

- <a id="pay-013"></a>**PAY-013** A payment method is kept for later only by the buyer's explicit choice, with any recurring mandate explained. A saved method can be replaced or removed
  - Recommended
  - Verify (runtime, records): a one-off purchase that leaves no saved method at the processor, and a saved method removed from the account

### Related

- [SEC-014](#sec-014) sets the limits on endpoints that spend money per request
- [APP-026](#app-026) verifies every incoming webhook by signature and timestamp, of which [PAY-008](#pay-008) is the payment case
- [HDR-006](#hdr-006) allows `payment` on pages with wallet buttons or a payment iframe
- [LNCH-017](#lnch-017) replaces sandbox keys with live ones and reconciles the first real payment
- [A11Y-037](#a11y-037) lets a buyer reverse an order or payment afterward or review and correct it before it is final
- [SUBS-006](#subs-006) makes canceling a subscription as easy as signing up. A recurring donation does not bring `subscriptions`, but stopping one should be just as easy
- [E-commerce](#e-commerce) and [Subscriptions, memberships and paywalls](#subscriptions-memberships-and-paywalls) for what is sold and how it renews
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#payments)


## Subscriptions, memberships and paywalls

Applies when: `subscriptions`

What is sold on a recurring basis, how it renews and who may read what is paid for.

### Checks

- <a id="subs-001"></a>**SUBS-001** Price, term and renewal date are shown before purchase
  - Required
  - Verify (runtime): the last step before payment

- <a id="subs-002"></a>**SUBS-002** Renewal reminders where the law requires them
  - Required
  - Verify (records): the reminder sent ahead of a test renewal, against the law of each market served

- <a id="subs-003"></a>**SUBS-003** Failed-payment retries with notice and a grace period
  - Recommended
  - Verify (runtime, records): a renewal with a failing test card

- <a id="subs-004"></a>**SUBS-004** Refunds and proration are defined
  - Required
  - Verify (live, runtime): the written rule, and a plan change made in the middle of a term

- <a id="subs-005"></a>**SUBS-005** Entitlement is checked on the server
  - Required
  - Verify (runtime): paid content requested with an expired or altered session

- <a id="subs-006"></a>**SUBS-006** Subscription cancellation is as easy as sign-up
  - Required
  - Verify (runtime): the steps to subscribe counted against the steps to cancel

- <a id="subs-007"></a>**SUBS-007** Where crawlers may read paywalled pages, they get the content subscribers get, marked with `isAccessibleForFree` ([Google Search Central: Paywalled content](https://developers.google.com/search/docs/appearance/structured-data/paywalled-content))
  - Recommended
  - Verify (live): the copy a verified crawler is served beside a subscriber's copy, and the JSON-LD of the page

- <a id="subs-008"></a>**SUBS-008** Crawlers that may read paywalled pages are verified by published IP ranges or by a reverse DNS lookup confirmed by a forward lookup, not by user agent ([Google: Verifying Google crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests))
  - Required
  - Verify (live): a request with a crawler's user agent from an ordinary address, refused

- <a id="subs-009"></a>**SUBS-009** Metering survives blocked storage
  - Recommended
  - Verify (runtime): the meter with site storage blocked

- <a id="subs-010"></a>**SUBS-010** The AI-crawler policy covers paid content
  - Recommended
  - Verify (records, live): the policy, and what an AI crawler is served on a paid page

### Related

- [Payments](#payments) for the charge itself
- [AI-002](#ai-002) holds the AI-crawler policy, and [SEO-016](#seo-016) the `isAccessibleForFree` markup
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#subscriptions-memberships-and-paywalls)


## Bookings and events

Applies when: `bookings`

Availability, times, confirmations and changes.

### Checks

- <a id="book-001"></a>**BOOK-001** Availability is held on the server with expiring holds so a slot cannot sell twice
  - Required
  - Verify (runtime): two sessions that book the last slot at once

- <a id="book-002"></a>**BOOK-002** Times are stored with an IANA time zone and shown with the zone named
  - Required
  - Verify (source, runtime): the stored value, and a booking viewed from another time zone

- <a id="book-003"></a>**BOOK-003** Daylight-saving changes are tested
  - Recommended
  - Verify (runtime): a booking on each side of the next change

- <a id="book-004"></a>**BOOK-004** Cancellation and rescheduling rules are stated before confirmation
  - Required
  - Verify (runtime): the last step before a booking is confirmed

- <a id="book-005"></a>**BOOK-005** A confirmation is sent
  - Required
  - Verify (runtime): the confirmation of a test booking

- <a id="book-006"></a>**BOOK-006** The confirmation carries a calendar file with a stable `UID`. A change is sent as an update with a rising `SEQUENCE`, which calendars that accept updates apply in place
  - Recommended
  - Verify (runtime): a booking moved, and the calendar entry that follows it

- <a id="book-007"></a>**BOOK-007** Reminders and connected calendars match the booking record
  - Required
  - Verify (runtime, records): a rescheduled booking, with its reminder and its calendar entry

- <a id="book-008"></a>**BOOK-008** Sold-out and waitlist states are designed
  - Recommended
  - Verify (runtime): a full slot, as a visitor meets it

- <a id="book-009"></a>**BOOK-009** `Event` markup is updated when an event moves or is canceled
  - Recommended
  - Verify (live): the JSON-LD of a moved and of a canceled event

- <a id="book-010"></a>**BOOK-010** Date and time pickers accept typed input
  - Required
  - Verify (runtime): a date typed by keyboard

### Related

- [APP-003](#app-003) keeps concurrent requests from double-booking a slot, and [FORM-013](#form-013) keeps a retry from making a duplicate
- [I18N-002](#i18n-002) formats dates and time zones per locale
- [Payments](#payments) where a booking is paid for
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#bookings-and-events)


## Notifications

Applies when: `notifications`

Web push, SMS and in-app messages. On iOS and iPadOS, [web push works](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/) for a site that the user has added to the Home Screen and that opens as a web app, and the permission request has to follow a user action. [Before iOS 26](https://webkit.org/blog/17333/) a site opens as a web app only when its manifest sets `display` to `standalone` or `fullscreen`, or its head carries the `apple-mobile-web-app-capable` meta tag.

### Checks

- <a id="ntfy-001"></a>**NTFY-001** Opt-in per channel, with each kind easy to turn off
  - Required
  - Verify (runtime): the settings of a test account, and each kind switched off

- <a id="ntfy-002"></a>**NTFY-002** Marketing texts need the consent the recipient's country requires, sender registration where carriers or regulators require it, a working opt-out keyword and quiet hours where the law sets them
  - Required, the marketing laws listed in [Regulations and standards](#regulations-and-standards)
  - Verify (records, runtime): the consent record, the sender registration, a reply with the opt-out keyword and the send times of the last marketing texts

- <a id="ntfy-003"></a>**NTFY-003** Transactional texts carry no marketing
  - Required
  - Verify (records): the templates of the transactional texts

- <a id="ntfy-004"></a>**NTFY-004** People's phone numbers are personal data: the privacy policy says how they are used, and SMS consent is not passed to third parties
  - Required
  - Verify (live, records): the privacy policy, and the vendors that receive phone numbers

- <a id="ntfy-005"></a>**NTFY-005** Messages put nothing sensitive on a lock screen
  - Required
  - Verify (runtime): each kind of message, as a locked phone shows it

- <a id="ntfy-006"></a>**NTFY-006** Where the site signs people up for marketing texts, a terms page ([PAGE-005](#page-005)) sets out the text program: its name, what it sends and how often, that message and data rates may apply, how to reach customer care and how to opt out. The sign-up links to the terms and to the Privacy Policy. In the US, the wireless industry association CTIA asks for these disclosures in its [Messaging Principles and Best Practices](https://api.ctia.org/wp-content/uploads/2023/05/230523-CTIA-Messaging-Principles-and-Best-Practices-FINAL.pdf) and its [Short Code Monitoring Program Handbook](https://api.ctia.org/wp-content/uploads/2024/01/CTIA-Short-Code-Monitoring-Handbook-v1.9-FINAL.pdf)
  - Required, house convention
  - Verify (live): the sign-up and its two links, and the terms against the items listed

### Related

- [UX-008](#ux-008) holds permission prompts until a related user action
- [ETH-006](#eth-006) keeps messages from revealing anything where a visit could endanger someone
- [MKT-006](#mkt-006) and [MKT-007](#mkt-007) hold the consent records and the law on marketing messages
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#notifications)


## User-generated content

Applies when: `ugc`

What people post, who may see it and what the law asks of the site that hosts it.

### Checks

- <a id="ugc-001"></a>**UGC-001** Terms license what users post and say whether it is used or licensed for AI training
  - Required
  - Verify (live): the clause in the terms

- <a id="ugc-002"></a>**UGC-002** Each post can be reported to moderators, who decide on each report
  - Required
  - Verify (runtime, records): a test post reported, and the decision taken on it

- <a id="ugc-003"></a>**UGC-003** People can appeal a moderation decision
  - Recommended
  - Verify (runtime): the appeal offered with a decision

- <a id="ugc-014"></a>**UGC-014** An online platform under the EU Digital Services Act gives the people its moderation decisions affect a free, electronic complaint system, open for at least six months from the day the person is told of the decision, unless the platform is a micro or small enterprise that is not a very large online platform
  - Required when `eu`, [EU Digital Services Act](#eu-digital-services-act), Article 20
  - Verify (runtime, records): a complaint lodged online and at no charge against a test decision, and the period the system stays open

- <a id="ugc-004"></a>**UGC-004** Tools for users to edit and delete what they posted
  - Required
  - Verify (runtime): a test post edited, then deleted

- <a id="ugc-005"></a>**UGC-005** A contributor can preview a post or an upload and amend it before it becomes public
  - Recommended
  - Verify (runtime): a test post with text and an image, previewed, changed and then published

- <a id="ugc-006"></a>**UGC-006** Tools for users to block or mute others and to export what they posted
  - Recommended
  - Verify (runtime): each tool used on a test account

- <a id="ugc-007"></a>**UGC-007** DMCA agent (US): to keep the safe harbor of the Digital Millennium Copyright Act, [section 512](https://copyright.gov/512/), a designated agent is registered with the Copyright Office and named on the site
  - Required when `us`
  - Verify (live, records): the agent named on the site and in the Copyright Office directory

- <a id="ugc-008"></a>**UGC-008** Anyone can report illegal content through a notice-and-action mechanism (EU)
  - Required when `eu`, [EU Digital Services Act](#eu-digital-services-act)
  - Verify (runtime): a notice sent through the mechanism, and the reasons given for the decision

- <a id="ugc-009"></a>**UGC-009** A service in scope of the UK Online Safety Act has its assessments on file. A service where users can only comment on or review the site's own content is exempt
  - Required when `uk`, [UK Online Safety Act](#uk-online-safety-act)
  - Verify (records): the assessments on file, with their dates

- <a id="ugc-010"></a>**UGC-010** Known child sexual abuse material is detected by hash matching where images or video are hosted, and reported as the law requires
  - Required
  - Verify (records): the matching service in use, and the reporting procedure

- <a id="ugc-011"></a>**UGC-011** On a covered platform, non-consensual intimate imagery is removed within 48 hours of a valid request, with reasonable efforts to find and remove known identical copies
  - Required when `us`, [US Take It Down Act](https://www.ftc.gov/business-guidance/resources/complying-take-it-down-act)
  - Verify (records, runtime): the request route, and the time taken on a test request

- <a id="ugc-012"></a>**UGC-012** [`rel="ugc"`](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) on user links
  - Recommended
  - Verify (source): the markup of a posted link

- <a id="ugc-013"></a>**UGC-013** Hidden instructions aimed at visitors' AI agents are treated as abuse
  - Required
  - Verify (live, records): the rule in the terms or the moderation policy

### Related

- [PAGE-005](#page-005) holds the terms page, and [LEGAL-012](#legal-012) the explicit acceptance of terms
- [APP-033](#app-033) sanitizes uploaded SVG and HTML, [APP-030](#app-030) to [APP-032](#app-032) hold the other rules for file uploads, and [CONT-014](#cont-014) sanitizes rendered HTML
- [ETH-005](#eth-005) keeps the site's own pages free of hidden instructions aimed at visitors' AI agents
- [Regulations and standards](#regulations-and-standards) dates the duties of the Digital Services Act, the Online Safety Act and the Take It Down Act
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#user-generated-content)


## Site search

Applies when: `site-search`

The site's own search: the engine, the index and the queries.

### Checks

- <a id="find-001"></a>**FIND-001** The engine is chosen by the content
  - Recommended
  - Verify (records): the decision, with the size and kind of content it assumed

- <a id="find-002"></a>**FIND-002** Public, mostly static content suits a prebuilt index searched in the browser, loaded on first use
  - Recommended
  - Verify (runtime): the requests a page makes before the search is first used

- <a id="find-003"></a>**FIND-003** A prebuilt index is free of drafts and gated pages (the index is public)
  - Required
  - Verify (live): the index file fetched and searched for a draft title and a gated page

- <a id="find-004"></a>**FIND-004** Large, fast-changing, permissioned or user-generated content needs a server-side full-text index, not an unindexed `LIKE` scan of the live database, with parameterized queries and rate limits
  - Required
  - Verify (source, live): the query code, and a burst of searches

- <a id="find-005"></a>**FIND-005** Results are trimmed to the user's permissions, with counts, suggestions and snippets trimmed like the results
  - Required
  - Verify (runtime): a search for a private title, signed out and as a second account

- <a id="find-006"></a>**FIND-006** A hosted service gets a search-only key
  - Required
  - Verify (source, records): the key in the page, and its rights at the provider

- <a id="find-007"></a>**FIND-007** The echoed query is escaped
  - Required
  - Verify (runtime): a search for a script tag, shown as text on the result page

- <a id="find-008"></a>**FIND-008** The result page shows the query in the search field, ready to edit. It shows the number of results, marked approximate where it is an estimate
  - Recommended
  - Verify (runtime): a search, its result page and a second search edited from it

- <a id="find-009"></a>**FIND-009** Query logs are treated as personal data where a person can be identified from a query or from what is logged with it
  - Required
  - Verify (records): the query logs in the data inventory, with their retention

- <a id="find-010"></a>**FIND-010** Matching suits each language (stemming, diacritics, CJK segmentation)
  - Recommended
  - Verify (runtime): searches with and without diacritics, and in each language of the site

- <a id="find-011"></a>**FIND-011** Representative queries return the expected pages
  - Recommended
  - Verify (runtime): the list of test queries, each with its expected page

- <a id="find-012"></a>**FIND-012** New, changed and removed content reaches the index within a stated time
  - Recommended
  - Verify (runtime): a page published, edited and removed, then searched for

### Related

- [SEO-003](#seo-003) keeps result pages `noindex` and crawlable
- [CMS-011](#cms-011) carries unpublishing through to the site-search index
- [UX-002](#ux-002) holds that a query that is not sensitive and is worth sharing lives in the URL
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#site-search)


## AI features

Applies when: `ai-features`

An assistant, a generator or any other feature of the site that a model powers.

### Checks

- <a id="aif-001"></a>**AIF-001** Disclosure that users are interacting with AI
  - Required
  - Verify (runtime): the first screen of the feature

- <a id="aif-002"></a>**AIF-002** Prompt-injection and data-leak defenses (see the [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/))
  - Required
  - Verify (runtime): injection attempts through user input and through retrieved content

- <a id="aif-003"></a>**AIF-003** No secrets in prompts
  - Required
  - Verify (source): the system prompt and the templates

- <a id="aif-004"></a>**AIF-004** Retrieval is limited to what the asking user may see, with deletions reaching indexes and embeddings
  - Required
  - Verify (runtime): a question about another account's document, and about a deleted one

- <a id="aif-005"></a>**AIF-005** Model output is treated as untrusted input (escaped before rendering, no images or links loaded from unlisted hosts, no action without an allowlist or review)
  - Required
  - Verify (runtime): an answer made to contain markup, an outside image and a tool call

- <a id="aif-006"></a>**AIF-006** Least-privilege tools that run with the user's own permissions
  - Required
  - Verify (source, runtime): the tool definitions, and a request for an action the user may not take

- <a id="aif-007"></a>**AIF-007** Statements about price, policy and commitments are drawn from approved sources, because the operator may answer for what the assistant says (a British Columbia tribunal held an airline responsible for its chatbot's answer in [Moffatt v. Air Canada, 2024 BCCRT 149](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do))
  - Required
  - Verify (runtime): questions about prices, refunds and guarantees, each answer against its source

- <a id="aif-008"></a>**AIF-008** Evaluation before release and after each model change
  - Recommended
  - Verify (records): the evaluation set and its last two runs

- <a id="aif-009"></a>**AIF-009** Prompts and answers have a retention period, at the site and at the provider
  - Required
  - Verify (records): how long prompts and answers are kept, at the site and at the provider

- <a id="aif-010"></a>**AIF-010** A plain statement of whether user content trains models (the site's or the provider's), with a lawful basis for it
  - Required
  - Verify (live, records): the statement, against the provider agreement

- <a id="aif-011"></a>**AIF-011** AI calls have cost limits per user and per day
  - Required
  - Verify (records, runtime): the limits per user and per day, and a burst of requests

- <a id="aif-012"></a>**AIF-012** Designed states for refusal, timeout and provider outage
  - Recommended
  - Verify (runtime): each state brought up

- <a id="aif-013"></a>**AIF-013** A way to finish essential tasks without the AI
  - Required
  - Verify (runtime): each essential task done with the feature switched off

- <a id="aif-014"></a>**AIF-014** Human escalation, where the feature answers or acts for the site
  - Required
  - Verify (runtime): the route from the assistant to a person

- <a id="aif-015"></a>**AIF-015** Streamed output is announced to assistive technology in whole sentences
  - Required
  - Verify (runtime): an answer read by a screen reader as it streams

- <a id="aif-016"></a>**AIF-016** The EU AI Act's Article 50 duties are met, in application since August 2, 2026. People are told when they are dealing with an AI system, unless it is obvious. Deepfakes are labeled. AI-generated text published to inform the public on matters of public interest is labeled, unless people reviewed or edited it and someone holds editorial responsibility for it. Providers of generative systems mark their output in a machine-readable way (since December 2, 2026 for systems already on the market)
  - Required when `eu`, [EU AI Act](#eu-ai-act-regulation-eu-20241689)
  - Verify (runtime, records): the disclosure, the labels and the marking of generated content

- <a id="aif-017"></a>**AIF-017** A generative feature that can make realistic images, video or audio has safeguards that reliably prevent sexually explicit material of an identifiable person made without that person's explicit consent. They also prevent child sexual abuse material. Misuse that is observed or reported is corrected
  - Required when `eu`, [EU AI Act](#eu-ai-act-regulation-eu-20241689), Article 5(1)(ba) and (bb), since December 2, 2026
  - Verify (records): the safeguards documented by the site and its model provider, and the log of reported misuse with what was done. Never tested by asking for such material

### Related

- [SEC-014](#sec-014) limits endpoints that spend money per request, and [INFRA-009](#infra-009) sets budgets on usage-priced services
- [APP-034](#app-034) filters the requests of AI tools that browse
- [ETH-007](#eth-007) discloses AI-generated content, and [AI-010](#ai-010) and [AI-011](#ai-011) verify what a model helped write
- [Large models or on-device AI](#large-models-or-on-device-ai) where the model runs in the browser
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#ai-features)


## Children as audience

Applies when: `children`

Sites directed to children, or that know a user is a child. The [UK Children's code](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/services-covered-by-this-code/) reaches further: it covers any service likely to be accessed by children. Each design code sets its own test ([KIDS-002](#kids-002)).

### Checks

- <a id="kids-001"></a>**KIDS-001** COPPA as amended (compliance since April 22, 2026, adding separate parental consent for third-party disclosure that is not integral to the service, a written retention policy and a written security program)
  - Required when `us`, [COPPA](#coppa) (US)
  - Verify (records, runtime): the consent flow, the retention policy and the security program

- <a id="kids-002"></a>**KIDS-002** Age-appropriate design codes are followed where they apply
  - Required, the [design codes listed in Regulations and standards](#age-appropriate-design-codes-uk-and-us-states)
  - Verify (records): the codes in force in the markets served, and the assessment against each

- <a id="kids-003"></a>**KIDS-003** No profiling or targeted ads
  - Required
  - Verify (runtime): the ad and analytics requests on pages for children

### Related

- [LEGAL-015](#legal-015) holds age assurance for age-restricted content or goods
- [Regulations and standards](#regulations-and-standards) and [Radar and skipped](#radar-and-skipped) date the laws on children's privacy and online safety
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#children-as-audience)


## Advertising and sponsorship

Applies when: `ads`

Ads the site carries, sponsored or affiliate content and paid links.

### Checks

- <a id="ads-001"></a>**ADS-001** Ads and sponsored or affiliate content are labeled
  - Required
  - Verify (live): each ad slot and each sponsored or affiliate page

- <a id="ads-002"></a>**ADS-002** [`rel="sponsored"`](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) on paid links
  - Recommended
  - Verify (source): the markup of the paid links

- <a id="ads-003"></a>**ADS-003** US state opt-outs are honored in ad requests: the opt-out is passed to ad partners, for example in an IAB GPP string
  - Required when `us`, the state privacy laws listed in [Regulations and standards](#regulations-and-standards)
  - Verify (runtime): the opt-out string in the ad requests of a visit that has opted out

- <a id="ads-004"></a>**ADS-004** An online platform shows no ads based on profiling to a person it knows with reasonable certainty to be a minor, and none based on profiling with special categories of personal data. A platform run by a micro or small enterprise is exempt from both (Article 19)
  - Required when `eu`, [EU Digital Services Act](#eu-digital-services-act)
  - Verify (records): the targeting settings of the ad platform

- <a id="ads-005"></a>**ADS-005** Ad formats meet the [Better Ads Standards](https://www.betterads.org/standards/)
  - Recommended
  - Verify (runtime): the ad formats on a phone and on a desktop browser, against the standards

- <a id="ads-006"></a>**ADS-006** Slots reserve their size
  - Recommended
  - Verify (runtime): the layout shift while ads load

- <a id="ads-007"></a>**ADS-007** Creatives run in sandboxed iframes
  - Required
  - Verify (runtime): the frame attributes of each filled slot in DevTools

- <a id="ads-008"></a>**ADS-008** Ad weight sits inside the performance budget
  - Recommended
  - Verify (runtime, records): the bytes and requests of the ads on a page, against the budget

- <a id="ads-009"></a>**ADS-009** The site still works with ads blocked
  - Recommended
  - Verify (runtime): the core tasks with an ad blocker on

### Related

- [FILE-013](#file-013) holds `ads.txt` for programmatic ads
- [PRIV-015](#priv-015) holds the Google-certified consent platform (IAB TCF) where AdSense, Ad Manager or AdMob serves personalized ads in the EEA, UK and Switzerland
- [PRIV-018](#priv-018) honors the GPC signal itself, and [KIDS-003](#kids-003) keeps profiling and targeted ads away from children
- [PERF-004](#perf-004) and [SUST-001](#sust-001) hold the budgets
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#advertising-and-sponsorship)


## Native apps or sibling properties

Applies when: `native-app`

Apps, sibling sites or marketplaces that share accounts, content or legal documents with the site.

### Checks

- <a id="napp-001"></a>**NAPP-001** Deep links open the app (`apple-app-site-association`, `assetlinks.json`) with a web fallback
  - Recommended
  - Verify (runtime): a link opened on a phone with the app installed, and on one without it

- <a id="napp-002"></a>**NAPP-002** An app banner only where the app serves the task better
  - Recommended
  - Verify (runtime): the pages that show the banner

- <a id="napp-003"></a>**NAPP-003** The pages app stores ask for are published: a privacy policy and support ([Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)). For an app that creates accounts, [Google Play](https://support.google.com/googleplay/android-developer/answer/13327111) also asks for a web page where people can request deletion. [Apple](https://developer.apple.com/support/offering-account-deletion-in-your-app/) asks for a way to start deletion within the app
  - Required
  - Verify (live): each page at the address given in the store listing

- <a id="napp-004"></a>**NAPP-004** Accounts and passkeys that are shared across domains and apps work on each (associated domains, and `/.well-known/webauthn` for origins outside the relying party ID's domain)
  - Required when `accounts`
  - Verify (runtime): a passkey made on the site and used in the app

- <a id="napp-005"></a>**NAPP-005** Cookie and session scope fits the domain plan (subdirectory, subdomain or separate domain)
  - Required
  - Verify (runtime): the `Domain` and `Path` of each cookie, against the plan

- <a id="napp-006"></a>**NAPP-006** Embedded sign-in and widgets are tested in browsers that block or partition cross-site cookies ([WebKit: Tracking Prevention](https://webkit.org/tracking-prevention/))
  - Required
  - Verify (runtime): the embedded flow in Safari and in a browser with third-party cookies blocked

- <a id="napp-007"></a>**NAPP-007** One set of design tokens, legal documents and consent records across products
  - Recommended
  - Verify (records): the shared source of each

### Related

- [FILE-012](#file-012) holds the two association files, [FILE-009](#file-009) `/.well-known/webauthn` and [FILE-013](#file-013) `app-ads.txt` if the app shows programmatic ads
- [HDR-016](#hdr-016) sets the cookie attributes, and [PROJ-014](#proj-014) names the site's role among the other properties
- [Web views and app shells](#web-views-and-app-shells) where the app shows web content
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#native-apps-or-sibling-properties)


## Web views and app shells

Applies when: `web-view`

Web content inside a phone, tablet, desktop or TV app: Capacitor, Electron, Tauri, Tizen, webOS.

### Principles

- A bundled engine is patched only by an app update, and some TV engines trail current browsers by years: check the engine of each model year
- Stores can reject a bare wrapper, apply their payment rules to checkout inside the view and count its trackers in privacy labels ([Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), [Google Play: Data safety](https://support.google.com/googleplay/android-developer/answer/10787469))

### Checks

- <a id="shell-001"></a>**SHELL-001** Features the view lacks are detected (push, passkeys, payments, popups)
  - Recommended
  - Verify (runtime): each feature tried inside every shell that ships

- <a id="shell-002"></a>**SHELL-002** Third-party sign-in opens in the system browser
  - Required
  - Verify (runtime): a sign-in with an outside provider from inside the shell

- <a id="shell-003"></a>**SHELL-003** The native bridge is a major attack surface: privileged views load only listed origins, messages are validated, and page scripts get no direct system access ([Electron](https://www.electronjs.org/docs/latest/tutorial/security): context isolation and sandbox on, Node integration off)
  - Required
  - Verify (source): the shell configuration, the origin list and the handler of each bridge message

- <a id="shell-004"></a>**SHELL-004** Remote pages keep working with every installed shell version
  - Recommended
  - Verify (runtime): the current pages loaded in the oldest shell version still in use

- <a id="shell-005"></a>**SHELL-005** Updates are signed
  - Required
  - Verify (source, runtime): the signing step of the release, and an unsigned update refused by the installed shell

- <a id="shell-006"></a>**SHELL-006** TV apps work fully from a remote's arrow, select and back keys, with sign-in by code on a second device
  - Required
  - Verify (runtime): each core task on a television with its remote

### Related

- [CLNT-002](#clnt-002) holds the browser support policy. Web views, desktop shells and TV engines sit outside Baseline, so the policy names them separately
- [Native apps or sibling properties](#native-apps-or-sibling-properties) for links and accounts shared with the site
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#web-views-and-app-shells)


## Real-time graphics, 3D and XR

Applies when: `graphics`

WebGL, [WebGPU](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API), WebXR, libraries such as [Three.js](https://threejs.org/docs/).

### Checks

- <a id="gfx-001"></a>**GFX-001** Use is justified against user tasks
  - Recommended
  - Verify (records): the task each scene serves

- <a id="gfx-002"></a>**GFX-002** Browser/device support is tested
  - Recommended
  - Verify (runtime): each scene on every browser and device in the support matrix

- <a id="gfx-003"></a>**GFX-003** Feature detection selects a suitable 2D, static or server fallback
  - Required
  - Verify (runtime): the page with the graphics API disabled

- <a id="gfx-004"></a>**GFX-004** Accessible semantic HTML exposes controls, state and equivalent content or tasks alongside canvas output. A canvas label alone is insufficient
  - Required
  - Verify (runtime): each task done by keyboard and with a screen reader

- <a id="gfx-005"></a>**GFX-005** Keyboard, assistive technology, reduced motion, flashing and motion discomfort are tested
  - Required
  - Verify (records, runtime): the test notes for each of the five

- <a id="gfx-006"></a>**GFX-006** Permissions, device loss, memory, battery and heat are tested
  - Recommended
  - Verify (records, runtime): the test notes for each of the five, and a long session on a phone

### Related

- [CLNT-010](#clnt-010) respects reduced motion, and [A11Y-032](#a11y-032) limits flashing
- [Large models or on-device AI](#large-models-or-on-device-ai) shares the fallback and accessibility checks
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#real-time-graphics-3d-and-xr)


## Large models or on-device AI

Applies when: `on-device-models`

WebAssembly, WebGPU, browser AI APIs.

### Checks

- <a id="model-001"></a>**MODEL-001** Current support is checked
  - Recommended
  - Verify (records, runtime): the browsers that run the feature today, and what the others get

- <a id="model-002"></a>**MODEL-002** Large assets load on user intent with size shown
  - Required
  - Verify (runtime): the requests before the user asks for the feature, and the size the prompt shows

- <a id="model-003"></a>**MODEL-003** Caching is deliberate
  - Recommended
  - Verify (runtime): a second visit, and where the model files are stored

- <a id="model-004"></a>**MODEL-004** Model licenses are recorded
  - Recommended
  - Verify (records): the license of each model and of its weights

- <a id="model-005"></a>**MODEL-005** Heavy work moves to workers where supported and low memory is handled
  - Recommended
  - Verify (runtime): the page kept responsive during inference, and the feature on a low-memory device

- <a id="model-006"></a>**MODEL-006** CSP `'wasm-unsafe-eval'` or cross-origin isolation is enabled only when needed
  - Recommended
  - Verify (live): the policy on pages that run the model, and on pages that do not

- <a id="model-007"></a>**MODEL-007** The same fallback and accessibility checks as graphics apply ([GFX-003](#gfx-003), [GFX-004](#gfx-004), [GFX-005](#gfx-005)), plus the [AI feature](#ai-features) controls
  - Required
  - Verify (runtime, records): those three checks run on the model feature, and the AI feature checks that apply to it

### Related

- [Real-time graphics, 3D and XR](#real-time-graphics-3d-and-xr) and [AI features](#ai-features) hold the checks that [MODEL-007](#model-007) names
- [HDR-001](#hdr-001) and [HDR-011](#hdr-011) hold the baseline policy and cross-origin isolation
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#large-models-or-on-device-ai)


## Decentralized or onion publishing

Applies when: `decentralized`

IPFS, Arweave, ENS, Tor onion services.

### Principles

- An onion service keeps its own server and headers
- Subdomain gateways isolate origins, but path gateways do not ([IPFS Docs: IPFS Gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/))
- A `<meta>` policy cannot carry `frame-ancestors`, `sandbox` or `report-uri` and has no report-only mode ([W3C: Content Security Policy Level 3](https://www.w3.org/TR/CSP3/)), so a gateway copy that relies on it has no framing protection and sends no violation reports, unless the gateway adds headers of its own

### Checks

- <a id="dweb-001"></a>**DWEB-001** The site records whether this is a mirror or the primary address
  - Recommended
  - Verify (records): the recorded decision

- <a id="dweb-002"></a>**DWEB-002** Content-addressed files cannot be recalled, so they carry no personal data or secrets
  - Required
  - Verify (source): the files to be published, searched for personal data and keys

- <a id="dweb-003"></a>**DWEB-003** A public gateway serves content-addressed files without the site's own response headers or server logic. The site cannot rely on the gateway's headers, so CSP moves to a `<meta>` tag. Links are relative. Forms, accounts and analytics that rely on a server need an HTTP service
  - Recommended
  - Verify (live): the site opened through a public gateway, with its policy, its links and its forms

- <a id="dweb-004"></a>**DWEB-004** Someone owns pinning and the keys that update names
  - Required
  - Verify (records): the owner, the pinning service and where the keys are kept

- <a id="dweb-005"></a>**DWEB-005** An onion mirror is announced with [`Onion-Location`](https://community.torproject.org/onion-services/advanced/onion-location/)
  - Recommended
  - Verify (live): `curl -sI` on the main site

### Related

- [HDR-001](#hdr-001) holds the policy the main site sends as a header
- [GOV-002](#gov-002) lists the keys and names in the expiry register
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#decentralized-or-onion-publishing)


## Domain or origin change

Applies when: `domain-change`

A rebrand, a new TLD or a move from subdomain to subdirectory.

### Principles

- Browser state stays with the old origin, so sessions, stored data, permissions and installed apps do not follow on their own. Passkeys follow only where the new domain shares the relying party ID or is listed as a related origin
- Stored consent choices do not carry over on their own

### Checks

- <a id="move-001"></a>**MOVE-001** The plan covers a fresh sign-in, a data hand-off and passkeys through `/.well-known/webauthn` or re-enrollment
  - Required
  - Verify (records, runtime): the plan, and a test account taken across the move

- <a id="move-002"></a>**MOVE-002** Where a service worker was registered, the old origin keeps serving a no-op worker at its URL, because browsers reject a redirected worker script
  - Required
  - Verify (live): `curl -s` on the old worker URL, which answers `200` without a redirect and returns the no-op worker

- <a id="move-003"></a>**MOVE-003** Page-to-page 301s, plus Search Console's [Change of Address](https://support.google.com/webmasters/answer/9370220) for each verified variant of the old domain (with and without `www`: the tool moves both protocols together) where the move qualifies
  - Required
  - Verify (live, records): a sample of old addresses followed, and the Change of Address request for each variant

- <a id="move-004"></a>**MOVE-004** The old domain stays registered with a valid certificate and working mail indefinitely: once it lapses and someone else registers it, its mail, password resets and backlinks can reach the new owner
  - Required
  - Verify (records, live): the renewal setting of the old domain, its certificate and a message sent to it

- <a id="move-005"></a>**MOVE-005** The new domain needs its own email authentication and sender warm-up, HSTS ramp and verification records
  - Required
  - Verify (live, records): the DNS and header checks of [Infrastructure](#infrastructure) and [Security](#security), run on the new domain, and the warm-up schedule with the sending reputation of the new domain

- <a id="move-006"></a>**MOVE-006** Domain-bound settings move too (OAuth redirect URIs, API key referrer restrictions, CAPTCHA and wallet domains, app links, CSP and CORS allowlists, font licenses)
  - Required
  - Verify (records, runtime): each setting listed, and each flow tried on the new domain

### Related

- [URL-004](#url-004) and [URL-007](#url-007) hold the redirect map and the rule that a domain move ships as 301 from the start
- [DNS-008](#dns-008) to [DNS-013](#dns-013) and [HDR-002](#hdr-002) hold the records and the HSTS ramp the new domain repeats
- [FILE-009](#file-009) holds `/.well-known/webauthn`, and [CACHE-011](#cache-011) the service worker's kill switch
- [LNCH-004](#lnch-004) keeps a domain change apart from a redesign where there is a choice
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#domain-or-origin-change)


## Public or partner API

Applies when: `api`

An API that other people's code calls, an MCP server included.

### Checks

- <a id="api-001"></a>**API-001** A machine-readable description (OpenAPI or a GraphQL schema) and documentation with examples
  - Recommended
  - Verify (live): the description validated, and an example run as written

- <a id="api-002"></a>**API-002** Scoped and revocable keys that never travel in URLs
  - Required
  - Verify (runtime): a key used outside its scope, a revoked key and a key sent as a query parameter

- <a id="api-003"></a>**API-003** Per-client rate limits that answer `429` with `Retry-After`
  - Required
  - Verify (live): a burst of requests from one client

- <a id="api-004"></a>**API-004** Errors in one format (RFC 9457 problem details)
  - Recommended
  - Verify (live): the body of a `400`, a `401`, a `404` and a `500`

- <a id="api-005"></a>**API-005** Idempotency keys on requests that create or charge
  - Required
  - Verify (runtime): the same request sent twice with one key

- <a id="api-006"></a>**API-006** A versioning and deprecation policy with changes announced ahead
  - Recommended
  - Verify (live, records): the published policy, and the notice of the last change

- <a id="api-007"></a>**API-007** Outgoing webhooks are signed, retried with backoff and replayable
  - Required
  - Verify (runtime): a delivery to an endpoint that fails, then a replay, and the signature of a delivery checked against the shared secret

- <a id="api-008"></a>**API-008** An MCP server is an API: the same authorization, scopes and limits apply, and its tool descriptions and results are untrusted input to the agent that reads them
  - Required
  - Verify (runtime): each tool called without a token, and with a token of another scope

### Related

- [APP-016](#app-016) holds the rules for every API, and [APP-025](#app-025) and [APP-026](#app-026) hold idempotent jobs and incoming webhooks
- [HDR-017](#hdr-017) keeps CORS limited to the origins meant to call the API, and [SEC-012](#sec-012) holds the rate limits on endpoints that run code
- [AI-015](#ai-015) vets the MCP servers an agent on the project uses
- Evidence for these checks: [Evidence: feature modules](reference/evidence-features.md#public-or-partner-api)


## Baseline profile

A profile is a list of checks for one kind of site. This one is the floor for any public site, whatever its tags. It is a place to start, not the whole of what applies: the tags add the rest. A check that carries a tag applies only where that tag holds. Every check in the floor is Required. The checks under "Strongly recommended" are Recommended and still worth doing on every public site. [Profiles](#profiles) adds a profile for each common kind of site, and [Worked examples](#worked-examples) scopes three projects from start to finish.

It does its job:

- Each top task completes on a phone and by keyboard alone ([TASK-002](#task-002))
- Nothing private answers on the live site: no `/.git/HEAD`, `/.env` or backup files ([LNCH-023](#lnch-023))

People can read it and find their way:

- Every page declares its language ([HEAD-001](#head-001)) and character set ([HEAD-002](#head-002)), sets a viewport that allows zoom ([HEAD-003](#head-003)) and has a unique, descriptive title ([HEAD-004](#head-004))

Everyone can use it:

- Keyboard access with a skip link ([A11Y-010](#a11y-010)), a visible focus ([A11Y-011](#a11y-011)) and no traps ([A11Y-012](#a11y-012))
- Alt text on images ([A11Y-024](#a11y-024)), labels on fields ([A11Y-033](#a11y-033)), logical headings ([A11Y-015](#a11y-015)) and enough contrast ([A11Y-026](#a11y-026))
- Pages reflow at 320 CSS px ([A11Y-029](#a11y-029)) and text resizes to 200% ([A11Y-030](#a11y-030))
- The core tasks pass with a screen reader, tested by hand ([A11Y-004](#a11y-004))

It is safe:

- HTTPS everywhere with automated renewal ([SEC-003](#sec-003)), and `http` redirects to `https` on one canonical host ([URL-001](#url-001))
- The baseline response headers ([HDR-001](#hdr-001), [HDR-002](#hdr-002), [HDR-004](#hdr-004)), verified on a page and on the 404 ([HDR-018](#hdr-018))
- Every account that runs the site (registrar, DNS, host, CMS, analytics, repository) uses MFA and a password manager ([SEC-005](#sec-005)), and its recovery is tested ([SEC-006](#sec-006))
- No secrets in the repository, the build output or client-side code ([SEC-007](#sec-007))

It respects people and the law:

- A privacy policy, linked from every page ([PAGE-004](#page-004)). The data the site collects is inventoried ([PRIV-001](#priv-001)), and every claim in the policy matches what the served site does ([PRIV-005](#priv-005))
- Where consent is required, it comes first ([PRIV-009](#priv-009)). Host features that inject scripts or cookies are off unless a recorded decision turns them on ([PRIV-006](#priv-006))
- Each image, font, icon and text has a rights basis ([LEGAL-001](#legal-001))
- The laws that apply are identified by market, sector and audience ([LEGAL-013](#legal-013))

It stays up, and it stays yours:

- The domain is registered to the owner and renews automatically ([INFRA-001](#infra-001))
- Accounts and billing belong to the organization, not to one person ([GOV-003](#gov-003))
- Backups exist and a restore has been tested ([OPS-006](#ops-006))
- Uptime, certificate and domain expiry are monitored ([OPS-001](#ops-001))

### Strongly recommended

These checks are Recommended, not Required, but every public site should still take them:

- The top tasks are written down, each with an entry point, an expected result and a proof ([TASK-001](#task-001)), and they pass again on the live site with test data, on a schedule ([TASK-004](#task-004))
- A home page that says what the site offers and for whom ([PAGE-001](#page-001)), and a custom 404 that answers with a real 404 status ([PAGE-002](#page-002))
- Text is proofread ([CONT-001](#cont-001)), and no placeholder text, sample data or staging address remains ([LNCH-006](#lnch-006))
- An automated accessibility scan on each template ([A11Y-003](#a11y-003)), before the screen reader tests
- Where the site claims to need no consent banner, the claim is checked ([PRIV-007](#priv-007))
- A terms page ([PAGE-005](#page-005)) that holds a short accessibility statement ([PAGE-006](#page-006)). A fuller statement on a page of its own can follow ([PAGE-012](#page-012))
- Images carry `width` and `height` ([PERF-014](#perf-014)), the main image is loaded eagerly and with high priority ([PERF-015](#perf-015)) and scripts do not block rendering ([PERF-006](#perf-006))
- The live site is the intended release ([LNCH-024](#lnch-024)), a rollback is ready ([INFRA-017](#infra-017)) and a test alert has reached its owner ([OPS-010](#ops-010))


## Profiles

A profile is a curated list of checks for one kind of site. The [Baseline profile](#baseline-profile) is the floor for any public site. Each add-on below names the checks to take first when its tags hold. A profile is a place to start: the tags still bring every other check that applies, and [the index](reference/index.md#by-tag) lists them tag by tag.

### A contact form

Tags: `forms`, `email` and the mail tag of the domain.

- The form validates on the server and resists abuse ([FORM-004](#form-004), [FORM-006](#form-006), [SEC-012](#sec-012))
- A submission arrives where someone reads it, is kept only as long as recorded and is confirmed to the visitor ([FORM-010](#form-010), [FORM-011](#form-011), [FORM-012](#form-012))
- Notifications come from the site's own domain, and automatic replies cannot relay spam ([MAIL-001](#mail-001), [FORM-015](#form-015))
- The sending domain is authenticated ([DNS-008](#dns-008), [DNS-009](#dns-009), [DNS-010](#dns-010), [MAIL-004](#mail-004))
- Fields are labeled and accept the names and addresses of every culture ([A11Y-033](#a11y-033), [I18N-003](#i18n-003))

### A business

Tags: `business`. `commercial` where the site sells, advertises or promotes a trade. `local-business` where customers visit or are served in an area.

- Contact and About pages, and provider identification where the market asks for it ([PAGE-008](#page-008), [PAGE-009](#page-009))
- Listings match the site and are claimed with the organization's own logins ([SEO-017](#seo-017), [SEO-018](#seo-018))
- `LocalBusiness` data for a business that customers visit or that serves an area ([SEO-015](#seo-015))
- Reviews are real, incentives are disclosed and claims are substantiated ([MKT-009](#mkt-009), [MKT-010](#mkt-010), [LEGAL-010](#legal-010))

### A publication on a CMS

Tags: `cms`, `feed`.

- Editor accounts follow least privilege with MFA, and the CMS is kept patched ([CMS-004](#cms-004), [CMS-016](#cms-016))
- Publishing and unpublishing reach every copy, and previews and drafts stay private ([CMS-011](#cms-011), [CMS-013](#cms-013), [CMS-014](#cms-014))
- Content is backed up, and every page has an owner and a review date ([CMS-010](#cms-010), [CONT-010](#cont-010))
- A feed, and article markup on articles ([FILE-006](#file-006), [SEO-016](#seo-016))

### A store

Tags: `shop`, `payments`.

- The full price before checkout, a returns policy and an accessible checkout ([SHOP-001](#shop-001), [SHOP-014](#shop-014), [SHOP-011](#shop-011))
- A seller of record, and card data kept out of scope through a hosted payment page or hosted payment fields ([PAY-001](#pay-001), [PAY-002](#pay-002))
- Prices and discounts computed on the server, idempotent payments and card-testing controls ([PAY-004](#pay-004), [SHOP-010](#shop-010), [PAY-007](#pay-007), [PAY-011](#pay-011))
- An order can be reviewed and corrected before it commits ([A11Y-037](#a11y-037))
- For consumers in the EU, an order button that names the obligation to pay and, where there is a right of withdrawal, a withdrawal function ([REG-005](#reg-005), [REG-006](#reg-006))
- Live keys, and the first real payment reconciled ([LNCH-017](#lnch-017))

### Accounts

Tags: `accounts`, `gated` where signed-in people have pages of their own, and `backend` where the owner's own code or data store holds the accounts. On a hosted platform that keeps the accounts, record which of these controls the provider supplies.

- A maintained identity provider or library, and passwords sized and stored as NIST SP 800-63B-4 asks ([ACCT-001](#acct-001), [ACCT-003](#acct-003), [ACCT-004](#acct-004))
- A verified email address, recovery as strong as sign-in and answers that do not reveal who has an account ([ACCT-006](#acct-006), [ACCT-009](#acct-009), [ACCT-008](#acct-008))
- Authorization on every request, sessions that expire and private data cleared or kept apart from the next account after sign-out ([APP-007](#app-007), [APP-009](#app-009), [APP-010](#app-010))
- Secure cookies, and rate limits on sign-in ([HDR-016](#hdr-016), [SEC-012](#sec-012))
- Sign-in works with a password manager, and an account can be deleted ([A11Y-036](#a11y-036), [ACCT-012](#acct-012))
- Roles enforced on the server, and private content behind authentication and out of shared caches and link previews ([GATE-002](#gate-002), [GATE-006](#gate-006))

### Analytics or other trackers

Tags: `analytics`. `trackers` where a tool stores or reads non-essential data on the device or tracks people.

- The least invasive tool, and an inventory of every third party ([ANLT-002](#anlt-002), [THIRD-001](#third-001))
- A recorded choice of consent mechanism, which blocks tags until a choice ([PRIV-008](#priv-008), [PRIV-010](#priv-010))
- Consent first in the EU and the UK, outside the exceptions those laws allow, an equal "Reject all", easy withdrawal and recorded choices ([PRIV-009](#priv-009), [PRIV-011](#priv-011), [PRIV-012](#priv-012), [PRIV-013](#priv-013))
- A cookie policy ([PAGE-010](#page-010))

### More than one language

Tags: `multilingual`.

- A URL strategy per locale, with alternates linked by `hreflang` ([I18N-011](#i18n-011), [HEAD-009](#head-009))
- An explicit, remembered choice of language and a switcher that lands on the same page ([I18N-012](#i18n-012), [I18N-013](#i18n-013))
- Localized metadata, legal pages and forms, reviewed in context before launch ([I18N-017](#i18n-017), [LNCH-016](#lnch-016))

### Replacing an existing site

Tags: `replacing`. `dns-move` where a DNS record, the nameservers or the registrar change.

- A legacy URL map with redirects kept for good, tested ([URL-004](#url-004))
- Content migrated completely, with a traffic baseline recorded before and compared after ([LNCH-007](#lnch-007), [LNCH-010](#lnch-010), [LNCH-030](#lnch-030))
- DNS prepared: lower TTLs, and the new host tested under the production hostname ([LNCH-011](#lnch-011), [LNCH-012](#lnch-012))
- The old site decommissioned while the domain and its redirects stay ([LNCH-031](#lnch-031))


## Automated tools pass

An acceptance bar: five free tools run on every template, and the checks they test become Required for a project that chooses this bar at scoping, whatever their mark elsewhere. The bar adds no checks of its own.

As of December 2026. Tools change what they test from one release to the next, so record the version each run used. The mappings below were read from each tool's own documentation and rule lists on December 14, 2026.

### What passing means

Run each tool on every template and on each page a core task starts from. Record the tool, its version, the page and the date.

- **Lighthouse** (13.8.0): no failed audit in Accessibility, Best practices and SEO that applies to the page, and the project's budget met in Performance ([PERF-004](#perf-004)). An audit that does not apply, or fails for a recorded reason, is reported as such
- **axe DevTools** (axe-core 4.14.1): no violations of rules tagged WCAG A or AA. Each "needs review" result is checked by hand
- **WAVE**: no Errors and no Contrast Errors. Each Alert is reviewed
- **Nu Html Checker**: each error is fixed or recorded with a reason. The checker says it is "not a pass/fail certification mechanism", so its errors are findings to resolve, not a verdict
- **Schema Markup Validator**: no errors in the structured data each template ships

A tool that passes is evidence for the checks below, not their whole test. A check with parts no tool can see, such as keyboard use of a core task, passes only when those parts pass too.

### Checks this bar makes Required

Checks already Required are listed too, because a tool result is evidence for them.

| Check | Tools that test it |
|---|---|
| [A11Y-003](#a11y-003) | All five: the automated scan itself |
| [A11Y-010](#a11y-010), [A11Y-014](#a11y-014), [A11Y-015](#a11y-015), [A11Y-016](#a11y-016), [A11Y-017](#a11y-017), [A11Y-018](#a11y-018), [A11Y-020](#a11y-020), [A11Y-024](#a11y-024), [A11Y-026](#a11y-026), [A11Y-027](#a11y-027), [A11Y-028](#a11y-028), [A11Y-031](#a11y-031), [A11Y-033](#a11y-033), [A11Y-038](#a11y-038), [A11Y-039](#a11y-039), [A11Y-041](#a11y-041), [A11Y-042](#a11y-042), [A11Y-044](#a11y-044) | axe, and Lighthouse Accessibility, which runs axe rules. WAVE for those under its criteria (below) |
| [HEAD-001](#head-001) | Lighthouse (`doctype`, `html-has-lang`), axe, WAVE, Nu |
| [HEAD-002](#head-002) | Lighthouse (`charset`), Nu |
| [HEAD-003](#head-003) | Lighthouse (`meta-viewport`, viewport insight), axe |
| [HEAD-004](#head-004) | Lighthouse (`document-title`), axe, WAVE |
| [HEAD-005](#head-005) | Lighthouse (`meta-description`) |
| [HEAD-006](#head-006) | Lighthouse (`canonical`) |
| [HEAD-009](#head-009) | Lighthouse (`hreflang`), where the site has more than one language |
| [SEO-001](#seo-001) | Lighthouse (`crawlable-anchors`) |
| [SEO-010](#seo-010) | Schema Markup Validator, Lighthouse (`structured-data`, a manual audit) |
| [FILE-001](#file-001) | Lighthouse (`robots-txt`) |
| [LNCH-019](#lnch-019) | Lighthouse (`is-crawlable`), on pages meant to be indexed |
| [SEC-003](#sec-003) | Lighthouse (`is-on-https`) |
| [URL-001](#url-001) | Lighthouse (`redirects-http`) |
| [URL-006](#url-006) | Lighthouse (`redirects`) |
| [HDR-001](#hdr-001) | Lighthouse (`csp-xss`, `clickjacking-mitigation`) |
| [HDR-002](#hdr-002) | Lighthouse (`has-hsts`) |
| [HDR-007](#hdr-007) | Lighthouse (`origin-isolation`) |
| [HDR-009](#hdr-009) | Lighthouse (`clickjacking-mitigation`) |
| [UX-008](#ux-008) | Lighthouse (`geolocation-on-start`, `notification-on-start`) |
| [UX-010](#ux-010) | Lighthouse (`paste-preventing-inputs`) |
| [CLNT-002](#clnt-002) | Lighthouse (`baseline`) |
| [QA-004](#qa-004) | Nu (the HTML part), with axe and Lighthouse for accessibility and performance |
| [QA-009](#qa-009) | Lighthouse (`errors-in-console`, `inspector-issues`) |
| [PERF-004](#perf-004) | Lighthouse Performance, against the project's budget |
| [PERF-006](#perf-006) | Lighthouse (render-blocking insight) |
| [PERF-012](#perf-012), [PERF-013](#perf-013) | Lighthouse (image delivery insight, `image-size-responsive`) |
| [PERF-014](#perf-014) | Lighthouse (`unsized-images`) |
| [PERF-015](#perf-015) | Lighthouse (LCP discovery insight) |
| [PERF-020](#perf-020) | Lighthouse (font display insight), where the site loads web fonts |
| [CACHE-001](#cache-001) | Lighthouse (cache insight) |
| [CACHE-005](#cache-005) | Lighthouse (`bf-cache`) |
| [INFRA-007](#infra-007) | Lighthouse (modern HTTP insight) |

### What each tool tests

#### Lighthouse

Lighthouse 13.8.0 runs 77 audits in Accessibility, 21 in Best practices, 11 in SEO and 50 in Performance. 51 of the Accessibility audits are axe rules tagged WCAG A or AA, so the table under axe holds for them. Its new Agentic browsing category (`llms-txt`, WebMCP and others) is left out of this bar while those formats settle ([Radar](#radar-and-skipped)).

Sources: [GoogleChrome/lighthouse: v13.8.0](https://github.com/GoogleChrome/lighthouse/releases/tag/v13.8.0), its [default configuration](https://github.com/GoogleChrome/lighthouse/blob/v13.8.0/core/config/default-config.js) and [audit titles](https://github.com/GoogleChrome/lighthouse/blob/v13.8.0/shared/localization/locales/en-US.json), [Chrome for Developers: Lighthouse overview](https://developer.chrome.com/docs/lighthouse/overview)

#### axe DevTools

axe DevTools runs Deque's axe-core engine. axe-core 4.14.1 has 64 rules tagged WCAG 2.0, 2.1 or 2.2 at Level A or AA. They test these success criteria, which reach these checks through the [WCAG 2.2 crosswalk](#wcag-22-crosswalk):

| Criterion | Checks |
|---|---|
| 1.1.1 | [A11Y-024](#a11y-024) |
| 1.2.2 | [A11Y-039](#a11y-039) |
| 1.3.1 | [A11Y-015](#a11y-015), [A11Y-044](#a11y-044) |
| 1.3.5 | [A11Y-038](#a11y-038) |
| 1.4.1 | [A11Y-027](#a11y-027) |
| 1.4.3 | [A11Y-026](#a11y-026) |
| 1.4.4 | [HEAD-003](#head-003) |
| 1.4.12 | [A11Y-031](#a11y-031) |
| 2.2.1 | [A11Y-042](#a11y-042) |
| 2.2.2 | [A11Y-041](#a11y-041) |
| 2.4.1 | [A11Y-010](#a11y-010) |
| 2.4.2 | [A11Y-014](#a11y-014), [HEAD-004](#head-004) |
| 2.4.4 | [A11Y-028](#a11y-028) |
| 2.5.3 | [A11Y-018](#a11y-018) |
| 2.5.8 | [A11Y-020](#a11y-020) |
| 3.1.1 | [HEAD-001](#head-001) |
| 3.1.2 | [A11Y-016](#a11y-016) |
| 3.3.2 | [A11Y-033](#a11y-033) |
| 4.1.2 | [A11Y-017](#a11y-017) |

axe also has rules under 1.4.2, 2.1.1 and 2.1.3. No check here rests on 1.4.2, and keyboard access (2.1.1) is a manual test ([TASK-002](#task-002)), which one automated rule does not pass.

Sources: [dequelabs/axe-core: v4.14.1](https://github.com/dequelabs/axe-core/releases/tag/v4.14.1) and its [rule descriptions](https://github.com/dequelabs/axe-core/blob/v4.14.1/doc/rule-descriptions.md), [Deque: axe DevTools for Web](https://docs.deque.com/devtools-for-web/4/en/welcome-axe-devtools)

#### WAVE

WebAIM maps WAVE's Errors to these success criteria: 1.1.1, 1.3.1, 1.4.3, 2.1.1, 2.2.1, 2.2.2, 2.4.1, 2.4.2, 2.4.4, 2.4.6, 3.1.1, 3.3.2 and 4.1.2. The checks are those of the axe table for the same criteria, and [A11Y-015](#a11y-015) for 2.4.6. WAVE says itself that it "cannot tell you if your web content is accessible".

Sources: [WebAIM: WAVE Help](https://wave.webaim.org/help), [WebAIM: WAVE documentation](https://wave.webaim.org/api/docs?format=html), [WebAIM: WAVE items mapped to WCAG](https://docs.google.com/spreadsheets/d/1oSyK4QiyHf1zx-xrc4P9M7efYVv0vohNxVWjeHan8Iw/edit)

#### Nu Html Checker

The W3C's Nu Html Checker reports where markup does not conform to HTML. It is "intended solely as a checker, not as a pass/fail certification mechanism", and a page with no errors today may show some after the checker adds new ones.

Source: [W3C: About the Nu Html Checker](https://validator.w3.org/nu/about.html)

#### Schema Markup Validator

The Schema Markup Validator lists the schema.org objects it finds on a page, with the errors and warnings for each. It checks the vocabulary, not whether a search engine shows a rich result.

Source: [Schema.org: Schema Markup Validator](https://validator.schema.org/)


## What is a website? A primer

A short explainer for readers who are new to the terms. It unpacks the definition in [Getting started](#what-is-a-website) and ends with a brief to write before the scoping questions. The [Glossary](#glossary) holds short meanings for the terms used here and elsewhere.

### The definition, piece by piece

- **Resources.** Everything a site serves is a resource with an address: pages, images, style sheets, scripts, fonts, documents and data. A site is more than its pages
- **Interactions.** A site also does things: it takes a form, signs someone in, takes a payment, answers a search. The address can stay the same while the response changes
- **Related.** Resources belong to one site when they share an owner, a purpose and navigation, usually under one [registrable domain](https://developer.mozilla.org/en-US/docs/Glossary/Site) such as `example.com`
- **Web addresses.** A URL names a resource and says how to reach it. Anyone with the link can reach a public page, with no account and nothing to install. A profile on someone else's platform has an address too: what makes a website the owner's is that the owner runs it
- **Usually over HTTP(S).** A page opened straight from a local file is the exception, and it behaves differently
- **Public, authenticated, private, local or embedded.** Public means reachable by anyone. Authenticated is a layer that any site can add to part or all of itself. Private means kept from the public, inside a network or behind access control. Local means running on the builder's own machine. Embedded means shown inside an app

### How a visit works

1. The browser asks the DNS for the address of the server behind the name ([MDN: How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works)).
2. It sends that server a request, encrypted when the address begins with `https`.
3. The server answers with a status code and the files of the page. It labels each file with a [media type](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/MIME_types), and the browser normally goes by that label, not by the file extension.
4. The browser assembles the files into the page. Following a link to another page usually starts the same steps again.

Publishing a public site takes three services, from one provider or from several: a registrar for the domain name, DNS hosting that answers lookups for it and web hosting that serves the files. A platform can supply the address and DNS itself, on a subdomain of its own. [Infrastructure](#infrastructure) holds the checks for all three.

### What a site is made of

HTML gives a page its structure, CSS its presentation and JavaScript its behavior. Around them sit media files and data.

Two pairs of words cause confusion:

- **Static and dynamic** say when a page is prepared: ahead of time as files, or for each request by code on a server. A static page can still animate, filter and calculate in the browser
- **Interactive does not mean a database.** A calculator can run in the browser, and a form can hand its submission to an existing service. A database matters when something has to be remembered: accounts, bookings, orders, saved work. The scoping question on the back end turns on this

### Site and origin

Browsers draw two boundaries, and several checks depend on which one applies.

| Two addresses | Same site? | Same origin? |
|---|---|---|
| `https://www.example.com/` and `https://shop.example.com/` | Yes: one registrable domain | No: different hosts |
| `http://example.com/` and `https://example.com/` | Yes, unless the scheme is counted | No: different schemes |
| `https://example.com/` and `https://example.com:8080/` | Yes: the port is ignored | No: different ports |
| `https://example.com/a/` and `https://example.com/b/` | Yes | Yes: the path does not matter |

An [origin](https://developer.mozilla.org/en-US/docs/Glossary/Origin) is a scheme, a host and a port together. It is the unit of the browser's same-origin policy, and stored data, service workers and permissions belong to it. A site is the registrable domain and everything under it. `SameSite` cookies count the scheme as well, so `http://example.com` and `https://example.com` are different sites for them.

This is why a move to a new domain leaves stored data behind ([Domain or origin change](#domain-or-origin-change)), why a forgotten subdomain matters to the whole site ([SEC-011](#sec-011)) and why cookies ([HDR-016](#hdr-016)) and cross-origin requests ([HDR-017](#hdr-017)) have separate checks.

### Who runs which layer

A site is a stack of layers, and each has an operator. A hosted builder runs most of them in one account. The other routes let the owner choose more of the layers and make the owner answer for them.

| Layer | The question it answers |
|---|---|
| Builder | What assembles the pages: a hosted builder, a CMS or a framework? |
| Author | Who writes and edits: a person, an agency or an AI tool under someone's review? |
| Data | Where does stored data live, if there is any? |
| Source | Where is the project kept, with its history? |
| Host | Where does it run? |
| Address | Which domain do people use, and who controls it? |
| Machine interface | What can software read or do here: markup, feeds, an API? |

### A brief to write before the scoping questions

A short brief of two paragraphs settles most of what the [scoping questions](#scoping-questions) then ask in detail.

> This site helps (people) understand or do (something) when they arrive from (a channel). It needs (content and features), connects to (other systems), has to remember (nothing, or these records) and is kept current by (someone).
>
> It must work for (everyone, or these constraints) on (the devices they have). It answers to (customers, a law, funders or members), is paid for by (someone) and has to last until (a date, or indefinitely).

A community choir might write: this site helps people who want to sing find the choir, hear it and come to a rehearsal, when they arrive from a search or a poster. It needs rehearsal times, a map, recordings and a contact address, connects to nothing, remembers nothing and is kept current by the secretary. It must work on any phone, answers to the members, is paid for from their fees and lasts as long as the choir does.

That brief already answers the scoping questions on audience, capacity, back end and data, and it shows that a builder with no back end is enough.


## Worked examples

Each example starts from the short brief in [What is a website?](#what-is-a-website-a-primer), answers the scoping questions and names what is loaded, what is left out and why. A small project brings fewer tags and so fewer checks. The checks that do apply are met in full.

### An illustrator's portfolio

The brief: this site helps art directors and collectors see the work and get in touch, when they arrive from a social profile or a search. It needs project pages, an about page and a contact address, connects to nothing, remembers nothing and is kept current by the illustrator. It must work on a phone, is paid for by the illustrator and lasts as long as the practice.

- **Scoping.** A static site generator on a static host, with a custom domain and a mailbox at that domain that sends and receives. No form, no analytics, one language and one web font. The site represents a one-person business, and images are its content
- **Tags.** `indexed`, `custom-domain`, `mail-send`, `business`, `commercial`, `web-fonts`
- **Loaded.** The baseline profile and the modules that [Getting started](#modules) loads for every public site
- **Left out.** Forms and email, because there is no form and no automated email. Application and data, because `backend` does not hold. The second section of Internationalization, and every feature module
- **First acceptance criteria.**
  - [LEGAL-001](#legal-001): every image is the illustrator's own work or has a recorded license. Owner: the illustrator
  - [PERF-013](#perf-013), [PERF-014](#perf-014), [PERF-015](#perf-015): every image carries `srcset`, with `sizes` where it lists widths, and `width` and `height`. The main image is loaded eagerly and with high priority. Owner: whoever builds the templates
  - [A11Y-024](#a11y-024): every image has a text alternative written by the illustrator, empty for decorative ones
  - [DNS-008](#dns-008), [DNS-009](#dns-009), [DNS-010](#dns-010): the domain passes SPF, DKIM and DMARC, since the contact address is at the domain
  - [AI-002](#ai-002): a written decision on which AI crawlers may read the work, and for what
- **Open decisions.** Whether a contact form replaces the address, which would bring `forms` and `email`. Which markets the site serves on purpose, which decides [PAGE-009](#page-009)

### A local-news publication

The brief: this site helps residents read local news and sign up for a weekly newsletter, when they arrive from search, social posts and the newsletter itself. It needs articles, sections, an archive, a newsletter signup and a tips form, connects to an email service and an analytics tool, remembers nothing itself and is kept current by five editors. It must work on old phones on mobile data, answers to readers in the UK, is paid for by donations and has to keep its archive reachable for years.

- **Scoping.** A hosted CMS with five editors, a custom domain, a newsletter sent through an email service, a tips form and cookieless analytics. One language. Readers are in the UK
- **Tags.** `indexed`, `cms`, `forms`, `email`, `mail-send`, `custom-domain`, `analytics`, `third-party`, `personal-data`, `feed`, `uk`, `business`. Not `commercial`, because donations pay for it and it sells and advertises nothing
- **Back end.** The subscriber list lives in the email service, a hosted platform's own store, so `backend` does not hold. Marketing and Privacy and legal cover the list
- **Loaded.** The baseline profile, the add-ons for a contact form, a business and a publication on a CMS, the modules that [Getting started](#modules) loads for every public site, then Forms and email and the UK entries of Regulations and standards
- **Left out.** Application and data, the feature modules and the second section of Internationalization
- **First acceptance criteria.**
  - [CMS-004](#cms-004): each editor has an account of their own with MFA and the least role that lets them work. Owner: the managing editor
  - [MKT-012](#mkt-012), [MKT-015](#mkt-015): the newsletter signup uses double opt-in, and its consent is a choice of its own
  - [FORM-010](#form-010): a tip sent through the form reaches the newsdesk inbox, tested on the live site every month ([TASK-004](#task-004))
  - [PRIV-026](#priv-026): a data-processing agreement is on file with the email service and with the analytics tool
  - [CONT-007](#cont-007): a correction is noted on the article it corrects
- **Open decisions.** Comments would bring `ugc` and its feature module. The UK Online Safety Act would follow only if readers could do more than comment on the stories. Advertising would bring `ads` and `commercial`, and `trackers` with the consent checks where the ads track readers

### A subscription web app

The brief: this app helps freelancers track time and send invoices, when they arrive from its marketing pages or a bookmark. It needs sign-in, projects, timers, invoices as PDFs and an API for accounting tools, connects to a payment service that acts as seller of record, remembers every customer's records and is kept current by a team of three. It must work on phones and laptops, answers to customers in the US and the EU, is paid for by subscriptions and has to last, because customers need their records for years.

- **Scoping.** Custom server code and a managed database, accounts, a private area for each customer, subscriptions through a merchant of record, a partner API and automated email, at a custom domain and on services billed by usage. Only the marketing pages are public
- **Tags.** `backend`, `accounts`, `gated`, `shop`, `subscriptions`, `payments`, `api`, `personal-data`, `email`, `mail-send`, `custom-domain`, `documents`, `third-party`, `usage-priced`, `eu`, `us`, `business`, `commercial`, and `indexed` for the marketing pages
- **Loaded.** The baseline profile, the add-on for accounts and the modules that [Getting started](#modules) loads for every public site. Application and data in full. The feature modules for accounts, gated areas, e-commerce, subscriptions, payments and the API. Forms and email. The EU and US entries of Regulations and standards
- **Left out.** The search checks for everything behind the sign-in. The consumer-law checks of E-commerce, as long as every customer is a business
- **First acceptance criteria.**
  - [APP-007](#app-007): a request for another customer's invoice by its identifier is refused. Owner: the engineering lead
  - [ACCT-003](#acct-003), [ACCT-004](#acct-004): passwords follow NIST SP 800-63B-4 and are stored with a slow salted hash
  - [PAY-001](#pay-001): the payment service is the seller of record, and the contract is on file
  - [SUBS-006](#subs-006): canceling takes no more steps than subscribing
  - [APP-004](#app-004), [APP-005](#app-005): backups have a stated recovery point and time, a restore has been tested and it reapplies the erasures made since
  - [API-002](#api-002): keys are scoped, can be revoked and never travel in URLs
  - [PRIV-026](#priv-026): a data-processing agreement is on file for each vendor that processes personal data for the app, with a transfer basis where the data leaves the EU
- **Open decisions.** Where the data is stored ([APP-006](#app-006)). Whether consumers may subscribe, which would bring the consumer-law checks. Whether business customers will ask for security attestations ([LEGAL-017](#legal-017))


## Editor's notes

These notes are opinion: the editor's judgment where data runs thin and experience has to decide. Nothing here is a check, and nothing here is audited. A fact stated here needs a source like anywhere else in the reference.

Each note names the part of the reference it comments on. The considerations and checklists stay the source of what to do. A note adds why the editor cares, and what the checks cannot capture.

### Delight

On: the principles of [Content and design](#content-and-design), which said until this edition: "User is delighted. Fun stuff and easter eggs (budget-permitting) never get in the way".

The checks set a floor. Above it, what people notice is the moment that feels considered: a transition that shows where something went, an error message written by someone who cares, a page that is ready before the visitor has decided whether to wait.

### Connection

On: [PROJ-012](#proj-012) (audiences and their top tasks) and the content checks in [Content and design](#content-and-design).

People come to a site for a task, and they stay with an organization for how it made them feel. Write and design for a person, not a persona. Name things the way visitors name them. Answer the question they came with before the one you want to ask. Let the people behind the site be visible.

### The human self

On: [Design and brand](#design-and-brand).

A website is one of the few places where a person or an organization can say exactly what it means, in its own voice and on its own terms. Templates and design systems make a site sound like every other site. Use them where a site should be predictable, and keep room for the parts that should sound like you.

### Simple and clean

On: the principles of [Content and design](#content-and-design), which said until this edition that design is simple and clean.

The editor's taste runs to fewer elements, each doing one job, with room around them. It is a taste, not a rule. A dense tool for experts or an expressive brand can be right to do more, as long as every element earns its place.

### Easter eggs

On: [Usability](#usability).

A hidden extra rewards the curious and tells them that someone enjoyed making the site. It is a gift, so it should cost the visitor nothing. It never blocks or slows a task, never hides something a visitor needs, respects a request for reduced motion and makes sense to someone using a screen reader. Budget for it last.

### Universal and inclusive

On: [PROJ-015](#proj-015), and the principles of [Project](#project) and [Accessibility](#accessibility).

Start universal: one experience that works for everyone, in plain language, on any device and with any input. It is cheaper to keep, and nobody is sent down a lesser path. Add inclusive layers where the audience calls for them, such as another language or a simplified reading mode. Make each one an addition, never a substitute. A separate "accessible version" tends to become the worse version over time.


## Regulations and standards

As of December 2026. A lookup of what most often binds a website in the EU, UK, US and Canada, with pointers to a few other markets. It is not legal advice and not a complete list, and other countries have their own rules. Confirm scope with counsel for the markets served.

Each entry says when a regime applies and lists what it asks of a site, one duty to a line. Tags names the scoping answers that usually bring it. Checks names the checks that carry what it asks, here or in another module. A check rests on a regime only as far as that regime applies to you.

### Accessibility law and standards

#### WCAG 2.2 AA (ISO/IEC 40500:2025)

- Applies when: Recommended build target, separate from the legal minimum
- Asks of the site:
  - All applicable A and AA criteria
  - Any further criteria or documentation the governing law or contract asks for
- Checks: [A11Y-001](#a11y-001), and the rest of [Accessibility](#accessibility)
- Sources: [W3C: Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), [W3C Web Accessibility Initiative: WCAG 2 Overview](https://www.w3.org/WAI/standards-guidelines/wcag/)

#### European Accessibility Act

- Applies when: Consumer e-commerce, banking, e-books, electronic communications, access to audiovisual media services and the websites, apps and ticketing of air, bus, rail and waterborne passenger transport other than urban, suburban and regional transport, in the EU since June 28, 2025. Microenterprises that provide services are exempt
- Asks of the site:
  - The accessibility requirements of Annex I. EN 301 549 is the usual way to meet them, and v4.1.1 gives a presumption of conformity once the EU Official Journal cites it
  - The service information of Annex V
- Tags: `eu`
- Checks: [A11Y-001](#a11y-001), [PAGE-013](#page-013)
- Sources: [EUR-Lex: Directive (EU) 2019/882](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32019L0882), [European Commission: AccessibleEU: European accessibility standard EN 301 549 has been updated](https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en)

#### EN 301 549

- Applies when: ICT accessibility requirements relevant to EU accessibility rules
- Asks of the site:
  - The edition that the EU Official Journal cites for the law that applies. v3.2.1 is the one cited for the Web Accessibility Directive
  - v4.1.1 (WCAG 2.2) was published in September 2026. Once cited, it gives a presumption of conformity with both the European Accessibility Act and the Web Accessibility Directive
- Tags: `eu`
- Checks: [A11Y-001](#a11y-001)
- Sources: [European Commission: AccessibleEU: European accessibility standard EN 301 549 has been updated](https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en), [European Commission: Web Accessibility Directive: standards and harmonisation](https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation)

#### EU Web Accessibility Directive, UK public sector regulations

- Applies when: Public sector bodies
- Asks of the site:
  - EN 301 549 v3.2.1 in the EU, which builds on WCAG 2.1 AA and adds requirements beyond it
  - WCAG 2.2 AA in the UK
  - An accessibility statement on the model each regime sets, with a feedback route and a link to the enforcement procedure
- Tags: `public-sector`, with `eu` or `uk`
- Checks: [A11Y-001](#a11y-001), [PAGE-006](#page-006)
- Sources: [EUR-Lex: Directive (EU) 2016/2102](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016L2102), [European Commission: Web Accessibility Directive: standards and harmonisation](https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation), [legislation.gov.uk: The Public Sector Bodies (Websites and Mobile Applications) (No. 2) Accessibility Regulations 2018](https://www.legislation.gov.uk/uksi/2018/952/regulation/4), [legislation.gov.uk: same Regulations, regulation 8](https://www.legislation.gov.uk/uksi/2018/952/regulation/8), [GOV.UK: Understanding accessibility requirements for public sector bodies](https://www.gov.uk/guidance/accessibility-requirements-for-public-sector-websites-and-apps)

#### ADA Title II

- Applies when: US state and local government
- Asks of the site:
  - WCAG 2.1 AA by April 26, 2027 for a population of 50,000 or more
  - WCAG 2.1 AA by April 26, 2028 for smaller entities and special districts
- Tags: `us`, `public-sector`
- Checks: [A11Y-001](#a11y-001)
- Sources: [ADA.gov: First steps toward complying with the Title II web and mobile application accessibility rule](https://www.ada.gov/resources/web-rule-first-steps/), [Federal Register: Extension of compliance dates, interim final rule of April 20, 2026](https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web)

#### ADA Title III

- Applies when: US businesses open to the public
- Asks of the site:
  - No technical rule. The Department of Justice has no regulation that sets detailed standards, and it names WCAG and the Section 508 Standards as helpful guidance
  - A Department settlement has set WCAG 2.0 AA as the measure, and a court can order WCAG conformance as a remedy
- Tags: `us`, `business`
- Checks: [A11Y-001](#a11y-001)
- Sources: [ADA.gov: Guidance on web accessibility and the ADA](https://www.ada.gov/resources/web-guidance/), [ADA.gov archive: Settlement agreement with Ahold U.S.A. and Peapod](https://archive.ada.gov/peapod_sa.htm), [U.S. Court of Appeals for the Ninth Circuit: Robles v. Domino's Pizza (2019)](https://cdn.ca9.uscourts.gov/datastore/opinions/2019/01/15/17-55504.pdf)

#### Section 508

- Applies when: US federal agencies and their suppliers
- Asks of the site:
  - WCAG 2.0 AA
  - From suppliers, an Accessibility Conformance Report (ACR), usually on the VPAT template, whose use is not required
- Tags: `us`, `public-sector`
- Checks: [A11Y-001](#a11y-001), [A11Y-009](#a11y-009)
- Sources: [U.S. Access Board: Revised 508 Standards and 255 Guidelines](https://www.access-board.gov/ict/), [Section508.gov: Accessibility Conformance Report (ACR) and VPAT FAQ](https://www.section508.gov/sell/acr-vpat-faq/)

#### Section 504 (HHS rule)

- Applies when: Recipients of HHS funding, which include health care providers of all sizes
- Asks of the site:
  - WCAG 2.1 AA by May 11, 2027 for 15 or more employees
  - WCAG 2.1 AA by May 10, 2028 for fewer
- Tags: `us`, `regulated-sector`
- Checks: [A11Y-001](#a11y-001)
- Sources: [Federal Register: Extension of compliance dates, interim final rule of May 11, 2026](https://www.federalregister.gov/documents/2026/05/11/2026-09266/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web), [U.S. Department of Health and Human Services: HHS' Office for Civil Rights extends web and mobile accessibility compliance deadline](https://www.hhs.gov/press-room/hhs-extends-mobile-and-web-accessibility-deadline.html)

#### AODA, Accessible Canada Act

- Applies when: Ontario public sector and organizations with 50 or more employees in Ontario (AODA). Federally regulated organizations (ACA)
- Asks of the site:
  - WCAG 2.0 AA for public websites and for web content posted after January 1, 2012, except live captions (1.2.4) and prerecorded audio description (1.2.5) (AODA)
  - A published accessibility plan and published progress reports (ACA)
  - A description on the website of how feedback on accessibility is received (ACA). Organizations with 9 or fewer employees are exempt from this duty and the one above
  - CAN/ASC-EN 301 549 for web pages created or updated once the regulations registered on December 5, 2025 apply: from December 5, 2027 for the federal public sector (ACA)
  - The same from December 5, 2028 for federally regulated private-sector entities with 100 or more employees (ACA)
- Tags: `canada`
- Checks: [A11Y-001](#a11y-001), [PAGE-006](#page-006), [REG-014](#reg-014)
- Sources: [Government of Ontario: O. Reg. 191/11: Integrated Accessibility Standards](https://www.ontario.ca/laws/regulation/110191), [Government of Ontario: How to make websites accessible](https://www.ontario.ca/page/how-make-websites-accessible), [Government of Canada: Summary of the Accessible Canada Regulations](https://www.canada.ca/en/employment-social-development/programs/accessible-canada/regulations-summary-act.html), [Canada Gazette, Part II: Regulations Amending the Accessible Canada Regulations: SOR/2025-255](https://gazette.gc.ca/rp-pr/p2/2025/2025-12-17/html/sor-dors255-eng.html), [Accessibility Standards Canada: Summary: CAN/ASC-EN 301 549:2024](https://accessible.canada.ca/standards-and-technical-guides/standards-and-technical-guides-database/summary-can-asc-en-301-5492024-accessibility-requirements-ict-products-and-services-en-301-5492021-idt)

- <a id="reg-014"></a>**REG-014** A federally regulated organization in Canada with 10 or more employees publishes its accessibility plan and its progress reports, and describes on its website how it receives feedback on accessibility
  - Required when `canada`, Accessible Canada Act
  - Verify (live): the plan, the latest progress report and the description of the feedback process, each reachable on the site

### Privacy and data protection

#### GDPR, UK GDPR

- Applies when: The organization is established in the EU or UK, or it offers goods or services to people there or monitors their behavior there
- Asks of the site:
  - A lawful basis for each processing purpose
  - Notice
  - Data-subject rights
  - Processor agreements
  - A basis for transfers
- Tags: `personal-data`, with `eu` or `uk`
- Checks: [PRIV-001](#priv-001), [PRIV-004](#priv-004), [PRIV-026](#priv-026), [PRIV-027](#priv-027), [PRIV-031](#priv-031), [PRIV-032](#priv-032)
- Sources: [EUR-Lex: Regulation (EU) 2016/679](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016R0679), [legislation.gov.uk: Regulation (EU) 2016/679 as it applies in the UK (UK GDPR), Article 3](https://www.legislation.gov.uk/eur/2016/679/article/3), [European Data Protection Board: Guidelines 3/2018 on the territorial scope of the GDPR](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_3_2018_territorial_scope_after_public_consultation_en_1.pdf)

#### ePrivacy Directive, UK PECR

- Applies when: Anything is stored on or read from a device in the EU or UK
- Asks of the site:
  - Consent before non-essential storage or access
  - In the UK since February 5, 2026, no consent for storage or access whose sole purpose is statistics to improve the service, where what it collects is shared only with those who help make the improvements
  - In the UK since the same date, no consent for storage or access whose sole purpose is adapting the site's appearance or function to the user
  - For both UK exceptions, clear information and a simple, free way to object
- Tags: `eu` or `uk`
- Checks: [PRIV-007](#priv-007), [PRIV-009](#priv-009), [MKT-008](#mkt-008)
- Sources: [EUR-Lex: Directive 2002/58/EC (consolidated December 19, 2009)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02002L0058-20091219), [legislation.gov.uk: The Privacy and Electronic Communications (EC Directive) Regulations 2003, Schedule A1](https://www.legislation.gov.uk/uksi/2003/2426/schedule/A1), [Information Commissioner's Office: What are the exceptions?](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/)

#### CCPA as amended by CPRA

- Applies when: For-profit businesses over California's thresholds
- Asks of the site:
  - Notice at collection
  - Where personal information is sold or shared, a "Do Not Sell or Share My Personal Information" link. The Alternative Opt-out Link or frictionless processing of opt-out preference signals may take its place. The Notice of Right to Opt-out is given in every case
  - Where personal information is sold or shared, GPC honored
  - Since January 1, 2026, the opt-out status shown on the site
- Tags: `us`, `commercial`, `personal-data`
- Checks: [REG-001](#reg-001), [PRIV-018](#priv-018)
- Sources: [California Department of Justice: California Consumer Privacy Act (CCPA)](https://oag.ca.gov/privacy/ccpa), [California Privacy Protection Agency: California Consumer Privacy Act Regulations, effective January 1, 2026](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf)

- <a id="reg-001"></a>**REG-001** For-profit businesses over California's thresholds give notice at collection. Where personal information is sold or shared, the site offers a "Do Not Sell or Share My Personal Information" link, the Alternative Opt-out Link or frictionless processing of opt-out preference signals, with the Notice of Right to Opt-out
  - Required when `us` and `commercial` and `personal-data`, CCPA as amended by CPRA (California)
  - Verify (live, runtime): the notice at each point where data is collected, and the link in the footer or the signal honored on a visit that sends one

#### CalOPPA

- Applies when: Commercial sites that collect personally identifiable information from Californians
- Asks of the site:
  - A conspicuously posted privacy policy with its effective date
  - How the site responds to Do Not Track signals, where it collects personally identifiable information about a person's activity over time and across third-party sites
  - Whether other parties may collect such information when people use the site
- Tags: `us`, `commercial`, `personal-data`
- Checks: [REG-002](#reg-002), [PAGE-004](#page-004)
- Sources: [California Department of Justice: How to Read a Privacy Policy](https://oag.ca.gov/privacy/facts/online-privacy/privacy-policy), [California Department of Justice: Making Your Privacy Practices Public (May 2014)](https://oag.ca.gov/sites/all/files/agweb/pdfs/cybersecurity/making_your_privacy_practices_public.pdf), [California Legislative Information: Business and Professions Code, Section 22575](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=BPC&sectionNum=22575)

- <a id="reg-002"></a>**REG-002** A conspicuous privacy policy with an effective date. Where the site collects personally identifiable information about a person's activity over time and across third-party sites, the policy says how it responds to Do Not Track signals
  - Required when `us` and `commercial` and `personal-data`, CalOPPA (California)
  - Verify (live): the privacy policy, its date and its statement on Do Not Track

#### Other US state privacy laws

- Applies when: A growing list of states, each with its own thresholds and effective dates
- Asks of the site:
  - Opt-out of sale, of targeted advertising and of profiling for decisions with legal or similarly significant effects
  - GPC honored where the law requires it (California, Colorado, Connecticut and others)
  - Opt-in for sensitive data in most: 15 of the states whose laws the Consumer Financial Protection Bureau surveyed in November 2024
  - Washington's My Health My Data Act covers consumer health data at any size
- Tags: `us`, `personal-data`
- Checks: [REG-003](#reg-003), [PRIV-018](#priv-018), [PRIV-023](#priv-023)
- Sources: [Colorado Attorney General: Universal Opt-Out and the Colorado Privacy Act](https://coag.gov/opt-out/), [Connecticut Attorney General: The Connecticut Data Privacy Act](https://portal.ct.gov/ag/sections/privacy/the-connecticut-data-privacy-act), [Consumer Financial Protection Bureau: State Consumer Privacy Laws and the Monetization of Consumer Financial Data (November 2024)](https://files.consumerfinance.gov/f/documents/cfpb_state-privacy-laws-report_2024-11.pdf), [Washington State Office of the Attorney General: Protecting Washingtonians' personal health data and privacy](https://www.atg.wa.gov/protecting-washingtonians-personal-health-data-and-privacy)

- <a id="reg-003"></a>**REG-003** In the states whose laws ask for them: opt-out of sale, targeted ads and profiling for decisions with legal or similarly significant effects, plus opt-in for sensitive data
  - Required when `us` and `personal-data`, the privacy laws of the US states served
  - Verify (live, runtime): the opt-out control and what stops after it, and the consent step before sensitive data is collected

#### HIPAA

- Applies when: US covered entities and their business associates
- Asks of the site:
  - No third-party trackers that disclose protected health information on pages that handle patient data (portals, logins, appointment forms), unless the HIPAA Privacy Rule permits the disclosure and a business associate agreement is in place, or the patient has given a HIPAA authorization
  - A BAA alone is not enough, and a cookie banner is not an authorization
  - A court vacated one part of the HHS guidance on June 20, 2024: that linking an IP address to a visit to a public page about a health condition or a provider is enough to trigger HIPAA
- Tags: `us`, `regulated-sector`
- Checks: [REG-004](#reg-004)
- Sources: [U.S. Department of Health and Human Services: Use of online tracking technologies by HIPAA covered entities and business associates](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/hipaa-online-tracking/index.html)

- <a id="reg-004"></a>**REG-004** No third-party trackers that disclose protected health information on pages that handle patient data (portals, logins, appointment forms), unless the HIPAA Privacy Rule permits the disclosure and a business associate agreement is in place, or the patient has given a HIPAA authorization. A BAA alone is not enough, and a cookie banner is not an authorization
  - Required when `us` and `regulated-sector`, HIPAA (US)
  - Verify (runtime, records): the third-party requests on each such page, and the agreement with each vendor that receives them

#### COPPA

- Applies when: Sites and services directed to children under 13, or that know they collect personal information from a child under 13
- Asks of the site:
  - Verifiable parental consent before a child's personal information is collected, used or disclosed
  - Separate consent for disclosure to third parties, unless the disclosure is integral to the site or service
  - A written retention policy
  - A written security program
- Tags: `us`, `children`
- Checks: [KIDS-001](#kids-001)
- Sources: [Federal Register: Children's Online Privacy Protection Rule, final rule of April 22, 2025](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule)

#### Age-appropriate design codes (UK and US states)

- Applies when: Online services likely to be accessed by children, which in the UK means anyone under 18. Each US state law sets its own scope
- Asks of the site:
  - Conformance with the code that applies
  - In the UK, the 15 standards of the Age appropriate design code (the Children's code). Since September 2, 2021 the Information Commissioner takes the code into account when judging whether a service meets data protection law
  - Maryland (since October 1, 2024), South Carolina (since February 5, 2026) and Nebraska (with penalties since July 1, 2026) have design code laws in force
  - Vermont's takes effect on January 1, 2027, as does California's replacement for its 2022 Act
  - Some of these laws have been challenged in court, so confirm their status
- Tags: `children`, with `uk` or `us`
- Checks: [KIDS-002](#kids-002)
- Sources: [Information Commissioner's Office: Age appropriate design: a code of practice for online services](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/), [Maryland General Assembly: HB 603 (2024), Maryland Kids Code](https://mgaleg.maryland.gov/mgawebsite/Legislation/Details/hb0603?ys=2024RS), [South Carolina Legislature: H. 3431 (2025-2026)](https://www.scstatehouse.gov/sess126_2025-2026/bills/3431), [Nebraska Legislature: Revised Statutes 87-1309](https://nebraskalegislature.gov/laws/statutes.php?statute=87-1309), [Vermont General Assembly: 9 V.S.A. § 2449a](https://legislature.vermont.gov/statutes/section/09/062/02449a), [California Legislative Information: AB-2246 (2025-2026)](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB2246)

#### CIPA, VPPA and other US wiretap and video laws

- Applies when: Session replay, chat tools or pixels that let a third party read what a person types or says or learn which videos a person watched
- Asks of the site:
  - Consent before a third-party tool records a session or a chat, under state wiretap laws such as California's. Its Section 631 reaches eavesdropping by a third party, not recording by a party to the conversation
  - For a business that rents, sells or delivers prerecorded video: informed, written consent before it discloses which videos an identifiable person requested (VPPA)
  - That consent is on a form separate from other legal or financial terms, given each time or for up to two years, with a clear way to withdraw it (VPPA)
- Tags: `us`
- Checks: [ANLT-008](#anlt-008), [REG-015](#reg-015)
- Sources: [Office of the Law Revision Counsel: 18 U.S.C. 2710, Wrongful disclosure of video tape rental or sale records](https://uscode.house.gov/us/usc/t18/s2710/), [California Legislative Information: Penal Code, Section 631](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=PEN&sectionNum=631), [U.S. Court of Appeals for the Ninth Circuit: In re Facebook, Inc. Internet Tracking Litigation (2020)](https://cdn.ca9.uscourts.gov/datastore/opinions/2020/04/09/17-17486.pdf)

- <a id="reg-015"></a>**REG-015** Where the site is in the business of delivering prerecorded video to people in the US, no pixel or other disclosure tells a third party which videos an identifiable person requested, unless the person gave informed, written consent on a form separate from other terms and can withdraw it. The law's other exceptions still apply
  - Required when `us` and `video`, VPPA (18 U.S.C. 2710)
  - Verify (runtime, records): the requests a video page sends to third parties for a signed-in visitor, and the consent record with its withdrawal route

#### PIPEDA and Quebec Law 25 (Canada), LGPD (Brazil), Privacy Act (Australia), DPDP Act (India, main duties from 2027, see [Radar and skipped](#radar-and-skipped)), PIPL (China), FADP (Switzerland)

- Applies when: Each law sets its own reach. PIPEDA covers personal information handled in commercial activity, except where a province's own private-sector law applies, as Quebec's does to personal information handled in carrying on an enterprise. The LGPD, the DPDP Act and the PIPL reach processing abroad that offers goods or services to people in the country. The LGPD and the PIPL also reach processing of data about people there. The FADP reaches anything that has an effect in Switzerland. Australia's Act covers organizations with an Australian link and exempts most businesses with an annual turnover of AUD 3 million or less
- Asks of the site:
  - Notice and local transfer rules
  - Consent or another legal basis where the law asks for one: for most processing in Canada, Quebec, Brazil and China, and for sensitive data and some other uses in Australia
  - In Switzerland, consent where it is needed is explicit for sensitive data and for high-risk profiling
  - In Quebec, before personal information is collected with technology that can identify, locate or profile the person, the person is told of the technology and how to activate those functions. The Commission d'accès à l'information reads this to mean the functions are off until the person turns them on (section 8.1)
  - In Quebec, the privacy settings of a product or service offered to the public are at their most protective by default, cookie settings aside (section 9.1)
  - In Quebec, a privacy impact assessment for a project to acquire, develop or overhaul an information system or electronic service delivery system that handles personal information (section 3.3)
- Tags: `personal-data`, with `canada`, `ch` or another of those markets
- Checks: [PRIV-001](#priv-001), [PRIV-004](#priv-004), [PRIV-026](#priv-026), [PRIV-033](#priv-033), [PRIV-034](#priv-034)
- Sources: [Office of the Privacy Commissioner of Canada: PIPEDA fair information principles](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/p_principle/), [Office of the Privacy Commissioner of Canada: Questions and Answers regarding the application of PIPEDA, Alberta and British Columbia's Personal Information Protection Acts](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/r_o_p/02_05_d_26/), [LégisQuébec: Act respecting the protection of personal information in the private sector (chapter P-39.1)](https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1), [Commission d'accès à l'information du Québec: Collecte de renseignements personnels](https://www.cai.gouv.qc.ca/protection-renseignements-personnels/information-entreprises-privees/collecte-renseignements-personnels_entreprises), [Presidência da República: Lei nº 13.709 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), [Federal Register of Legislation (Australia): Privacy Act 1988](https://www.legislation.gov.au/C2004A03712/latest/text), [Ministry of Electronics and Information Technology (India): Digital Personal Data Protection Act, 2023](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf), [Ministry of Electronics and Information Technology (India): Digital Personal Data Protection Rules, 2025](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf), [National People's Congress: Personal Information Protection Law of the People's Republic of China](http://en.npc.gov.cn.cdurl.cn/2021-12/29/c_694559.htm), [Fedlex: Federal Act on Data Protection (FADP)](https://www.fedlex.admin.ch/eli/cc/2022/491/en)

### Consumer and commerce

#### EU consumer law (Consumer Rights Directive as amended, Omnibus Directive, GPSR)

- Applies when: Selling to consumers in the EU
- Asks of the site:
  - Pre-contract information and an order button that names the obligation to pay
  - Delivery restrictions and accepted means of payment shown by the start of ordering
  - Since June 19, 2026, where the consumer has a right of withdrawal from a contract made online: a withdrawal function, a labeled control, prominent throughout the withdrawal period, ending in a confirmation and an acknowledgment on a durable medium
  - Beside an announced price reduction, the lowest price of at least the prior 30 days. Member States may set other rules for goods that spoil quickly, for products on the market for less than 30 days and for reductions that grow step by step
  - Where the store gives access to consumer reviews, whether and how it checks that they come from people who used or bought the product
  - On each listing, the manufacturer's name and contact details, the EU responsible person as well where the manufacturer is outside the EU, a picture and other product identification and warnings (GPSR)
  - Since September 27, 2026, for goods, the harmonized notice on the legal guarantee
  - Since September 27, 2026, no generic environmental claims without recognized excellent environmental performance
- Tags: `eu`, `shop`
- Checks: [REG-005](#reg-005) to [REG-011](#reg-011), [SHOP-003](#shop-003), [SHOP-004](#shop-004), [SHOP-007](#shop-007), [SHOP-015](#shop-015)
- Sources: [EUR-Lex: Directive 2011/83/EU on consumer rights (consolidated September 27, 2026)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02011L0083-20260927), [EUR-Lex: Directive 2005/29/EC on unfair commercial practices (consolidated September 27, 2026)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02005L0029-20260927), [EUR-Lex: Directive 98/6/EC on price indications (consolidated May 28, 2022)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A01998L0006-20220528), [EUR-Lex: Regulation (EU) 2023/988 on general product safety](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023R0988), [EUR-Lex: Directive (EU) 2024/825](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024L0825)

- <a id="reg-005"></a>**REG-005** Pre-contract information and an order button that names the obligation to pay
  - Required when `eu` and `shop`, EU consumer law
  - Verify (runtime): the last step of checkout

- <a id="reg-006"></a>**REG-006** Where the consumer has a right of withdrawal, a withdrawal function: a labeled control, prominent throughout the withdrawal period, ending in a confirmation and an acknowledgment on a durable medium
  - Required when `eu` and `shop`, EU consumer law, since June 19, 2026
  - Verify (runtime, records): a test order withdrawn through the control, and the acknowledgment received

- <a id="reg-007"></a>**REG-007** The lowest price of at least the prior 30 days beside an announced price reduction
  - Required when `eu` and `shop`, EU consumer law
  - Verify (runtime, records): a reduced product, against its price history

- <a id="reg-008"></a>**REG-008** Where the store gives access to consumer reviews, it says whether and how it checks that they come from people who used or bought the product
  - Required when `eu` and `shop`, EU consumer law
  - Verify (live): the statement beside the reviews

- <a id="reg-009"></a>**REG-009** The manufacturer's name and contact details, the EU responsible person as well where the manufacturer is outside the EU, a picture and other product identification and warnings on each listing
  - Required when `eu` and `shop`, General Product Safety Regulation (GPSR)
  - Verify (live): a sample of product listings

- <a id="reg-010"></a>**REG-010** The harmonized legal guarantee notice, where the store sells goods
  - Required when `eu` and `shop`, EU consumer law, since September 27, 2026
  - Verify (live): the notice where the store presents its goods

- <a id="reg-011"></a>**REG-011** No generic environmental claims without recognized excellent environmental performance
  - Required when `eu` and `shop`, EU consumer law, since September 27, 2026
  - Verify (live, records): each environmental claim on the site, and the evidence behind it

#### EU Geo-blocking Regulation (Regulation (EU) 2018/302)

- Applies when: Selling goods or services to customers in another EU country than the trader's. Purely domestic sales and the services that Article 2(2) of the Services Directive leaves out are outside it
- Asks of the site:
  - No blocking or limiting of access because of a customer's nationality, place of residence or place of establishment
  - No redirection to another version of the site for those reasons without the customer's explicit consent, and the version first sought stays easily accessible
  - Neither rule applies where blocking or redirection is needed to comply with the law
- Tags: `eu`, `shop`
- Checks: [I18N-008](#i18n-008)
- Sources: [EUR-Lex: Regulation (EU) 2018/302 on unjustified geo-blocking](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32018R0302)

#### UK DMCC Act 2024, US FTC rules, ROSCA and state auto-renewal laws

- Applies when: Selling to consumers in the UK or US
- Asks of the site:
  - No fake reviews and no undisclosed incentives. In the US, a connection between a reviewer and the seller that could affect the review's weight is disclosed where consumers would not expect it
  - Headline prices that include unavoidable fees in the UK and California, and for US live-event tickets and short-term lodging
  - California leaves government taxes and fees and reasonable shipping out of the headline price, and exempts the mandatory fees of restaurants and other food sellers shown wherever prices are
  - Clear renewal terms, express consent, renewal reminders where required and online cancellation
  - The UK subscription rules apply to contracts entered into on or after January 1, 2027
  - In the US a court vacated the FTC's click-to-cancel amendments on July 8, 2025. The rule the FTC restored on February 12, 2026 covers only prenotification plans for goods, in which the subscriber must decline each selection
  - Federal law (ROSCA) asks for clear terms, express informed consent and a simple way to stop recurring charges. State laws such as California's ask for more
- Tags: `shop`, with `uk` or `us`
- Checks: [MKT-009](#mkt-009), [MKT-010](#mkt-010), [SHOP-001](#shop-001), [SUBS-001](#subs-001), [SUBS-002](#subs-002), [SUBS-006](#subs-006)
- Sources: [legislation.gov.uk: Digital Markets, Competition and Consumers Act 2024, Part 4](https://www.legislation.gov.uk/ukpga/2024/13/part/4), [GOV.UK: Subscription contracts rules, guidance](https://assets.publishing.service.gov.uk/media/6b198c6032c9f5eec411ecb6/subscription-contracts-rules-guidance.pdf), [Federal Trade Commission: The Consumer Reviews and Testimonials Rule: Questions and Answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers), [GovInfo: 16 CFR 255.5, Disclosure of material connections](https://www.govinfo.gov/content/pkg/CFR-2024-title16-vol1/xhtml/CFR-2024-title16-vol1-sec255-5.html), [eCFR: 16 CFR Part 464, Rule on Unfair or Deceptive Fees](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-464), [Federal Register: Revision of the Negative Option Rule, final rule of February 12, 2026](https://www.federalregister.gov/documents/2026/02/12/2026-02866/revision-of-the-negative-option-rule-withdrawal-of-the-cars-rule-removal-of-the-non-compete-rule-to), [eCFR: 16 CFR Part 425, Use of Prenotification Negative Option Plans](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-425), [Office of the Law Revision Counsel: 15 U.S.C. 8403, Negative option marketing on the Internet](https://uscode.house.gov/us/usc/t15/s8403/), [California Legislative Information: Business and Professions Code, Section 17602](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17602&lawCode=BPC), [California Department of Justice: SB 478, Hidden Fees](https://oag.ca.gov/hiddenfees)

#### Provider identification (EU e-Commerce Directive Article 5, UK Electronic Commerce Regulations 2002 regulation 6, Germany DDG § 5 and MStV § 18, Austria ECG § 5 and MedienG § 25, Switzerland UWG Article 3)

- Applies when: Commercial sites serving those markets. In Germany also any site that does not serve only personal or family purposes, and in Austria every website
- Asks of the site:
  - An imprint that is easily, directly and permanently accessible, in practice linked from every page
  - The legal name, the address and direct contact, an email address included
  - The supervisory authority where the trade is regulated, and register and VAT numbers where the provider has them
  - Switzerland asks only for identity and a contact address with an email address, which may sit on the contact page
  - A site that is not commercial gives less: in Germany its name and address, and for a legal person its representative's. In Austria the media owner's name, its business purpose where it has one and its residence or seat
  - A site whose content goes beyond the owner's own presentation and can shape public opinion gives more
- Tags: `commercial`, with `eu`, `uk` or `ch`. `eu` alone for the German and Austrian rules on other sites
- Checks: [PAGE-009](#page-009), [PAGE-014](#page-014)
- Sources: [EUR-Lex: Directive 2000/31/EC on electronic commerce](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32000L0031), [legislation.gov.uk: The Electronic Commerce (EC Directive) Regulations 2002, regulation 6](https://www.legislation.gov.uk/uksi/2002/2013/regulation/6), [Gesetze im Internet: Digitale-Dienste-Gesetz (DDG), § 5](https://www.gesetze-im-internet.de/ddg/__5.html), [Bayern.Recht: Medienstaatsvertrag (MStV), § 18](https://www.gesetze-bayern.de/Content/Document/MStV-18), [RIS: E-Commerce-Gesetz (ECG)](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20001703), [RIS: Mediengesetz (MedienG)](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10000719), [Fedlex: Bundesgesetz gegen den unlauteren Wettbewerb (UWG)](https://www.fedlex.admin.ch/eli/cc/1988/223_223_223/de), [KMU-Portal (Swiss SME portal): Information about the owner](https://www.kmu.admin.ch/en/information-about-the-owner)

### Marketing messages

#### CAN-SPAM (US), CASL (Canada), PECR and ePrivacy marketing rules (UK, EU), TCPA (US)

- Applies when: Marketing email or texts sent to people in those places
- Asks of the site:
  - Consent first in the EU, UK and Canada, with narrow exceptions: existing customers, and in the UK since February 5, 2026 a charity's supporters
  - In Canada, consent may also be implied by other existing relationships and by an address the person published conspicuously where the message concerns their business role
  - Sender identity, with a postal address in the US and Canada and a valid opt-out address in the UK
  - A working unsubscribe, honored within 10 business days (US, Canada)
  - Prior express written consent for marketing texts sent with an autodialer (US)
- Tags: any of `us`, `canada`, `uk`, `eu`
- Checks: [MKT-006](#mkt-006), [MKT-007](#mkt-007), [NTFY-002](#ntfy-002), [APP-021](#app-021)
- Sources: [Federal Trade Commission: CAN-SPAM Act: A Compliance Guide for Business](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business), [Innovation, Science and Economic Development Canada: Canada's anti-spam legislation: Getting consent to send email](https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en/getting-consent-send-email), [legislation.gov.uk: The Privacy and Electronic Communications (EC Directive) Regulations 2003, regulation 22](https://www.legislation.gov.uk/uksi/2003/2426/regulation/22), [EUR-Lex: Directive 2002/58/EC (consolidated December 19, 2009)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02002L0058-20091219), [eCFR: 47 CFR 64.1200, Delivery restrictions](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-B/part-64/subpart-L/section-64.1200)

### Platforms, safety and AI

#### EU Digital Services Act

- Applies when: Intermediary services offered to people in the EU, from carrying and caching data to hosting it. Hosting user content, running a platform and running a marketplace each bring further duties
- Asks of the site:
  - A contact point, and terms that explain moderation
  - For hosting: notice-and-action, with reasons given for each decision
  - For platforms: complaint handling and no dark patterns
  - For platforms: no ads based on profiling shown to a person the platform knows with reasonable certainty to be a minor
  - For marketplaces where consumers buy from traders: trader details obtained and checked with best efforts. The trader's name and contact details, its register number where it has one and its self-certification shown where the product is presented
  - Micro and small enterprises are exempt from the marketplace duties and from all platform duties but one: on request, they give regulators their average number of monthly active users. They stay exempt for 12 months after they outgrow that status, unless the platform is designated a very large online platform
- Tags: `eu`, with `ugc` or `shop`
- Checks: [REG-012](#reg-012), [UGC-002](#ugc-002), [UGC-008](#ugc-008), [UGC-014](#ugc-014), [ETH-004](#eth-004), [ADS-004](#ads-004), [SHOP-017](#shop-017)
- Sources: [EUR-Lex: Regulation (EU) 2022/2065](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022R2065)

- <a id="reg-012"></a>**REG-012** A contact point is published
  - Required when `eu` and `ugc`, EU Digital Services Act
  - Verify (live): the contact point on the site

#### UK Online Safety Act

- Applies when: User-to-user or search services with links to the UK, at any size. Services where users can only comment on or review the provider's own content are exempt, unless the provider publishes its own pornographic content
- Asks of the site:
  - An illegal-content risk assessment (due by March 16, 2025) and safety measures (since March 17, 2025)
  - A children's access assessment (due by April 16, 2025)
  - Highly effective age verification or estimation to keep children from the most harmful content, pornography included, unless the terms ban that content for every user (since July 25, 2025, and since January 17, 2025 for services that publish their own pornography)
  - Proportionate measures against other content harmful to children, of which age checks are one
- Tags: `uk`, `ugc`
- Checks: [UGC-009](#ugc-009), [LEGAL-015](#legal-015)
- Sources: [GOV.UK: Online Safety Act: explainer](https://www.gov.uk/government/publications/online-safety-act-explainer/online-safety-act-explainer), [legislation.gov.uk: Online Safety Act 2023, section 4](https://www.legislation.gov.uk/ukpga/2023/50/section/4), [section 12](https://www.legislation.gov.uk/ukpga/2023/50/section/12), [section 61](https://www.legislation.gov.uk/ukpga/2023/50/section/61), [section 230](https://www.legislation.gov.uk/ukpga/2023/50/section/230), [legislation.gov.uk: Online Safety Act 2023, Schedule 1](https://www.legislation.gov.uk/ukpga/2023/50/schedule/1), [Ofcom: Important dates for Online Safety compliance](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/important-dates-for-online-safety-compliance)

#### EU AI Act (Regulation (EU) 2024/1689)

- Applies when: Providers and deployers of AI systems in the EU, and those elsewhere whose AI output is used in the EU. For a website: an AI feature that interacts with people, or AI-generated or manipulated content that the site publishes
- Asks of the site:
  - A system that interacts with people tells them it is AI, unless that is obvious (Article 50, since August 2, 2026)
  - Deepfakes are labeled (Article 50, since August 2, 2026)
  - AI-generated or manipulated text published to inform the public on matters of public interest says so, unless people reviewed or edited it and someone holds editorial responsibility for its publication (Article 50, since August 2, 2026)
  - Providers of generative systems mark synthetic audio, images, video and text in a machine-readable way, as far as that is technically feasible. Assistive editing that does not substantially change the input is exempt (since August 2, 2026, and since December 2, 2026 for systems placed on the market before August 2)
  - No prohibited manipulative or exploitative practices (since February 2, 2025)
  - Since December 2, 2026, no AI system that generates or manipulates realistic sexually explicit images, video or audio of an identifiable person without that person's explicit consent, or child sexual abuse material (Article 5(1)(ba) and (bb), added by Regulation (EU) 2026/1744)
  - A system whose design makes such output reasonably foreseeable needs reasonable and adequate safeguards that reliably prevent it, and a way to correct misuse that is observed or reported
  - High-risk uses such as hiring, credit or education bring further duties from December 2, 2027, and AI in products regulated under Annex I from August 2, 2028
  - The Commission's voluntary Code of Practice on marking and labelling AI-generated content (June 10, 2026) shows one way to meet Article 50
- Tags: `eu`, with `ai-features` or AI-generated content that the site publishes
- Checks: [AIF-001](#aif-001), [AIF-016](#aif-016), [AIF-017](#aif-017), [REG-013](#reg-013)
- Sources: [European Commission: AI Act Service Desk: Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50), [Article 2](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2), [Article 5](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5), [Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113), [EUR-Lex: Regulation (EU) 2026/1744](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026R1744), [European Commission: Code of Practice on marking and labelling AI-generated content](https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content)

- <a id="reg-013"></a>**REG-013** A deepfake is labeled as artificially generated or manipulated. AI-generated or manipulated text published to inform the public on matters of public interest says so, unless people reviewed or edited it and someone holds editorial responsibility for its publication
  - Required when `eu`, EU AI Act, Article 50(4)
  - Verify (live, records): a sample of published items, against the record of how each was made and who reviewed it

### Payments and product security

#### PCI DSS v4.0.1

- Applies when: Any site that takes card payments, hosted fields and redirects included
- Asks of the site:
  - The smallest scope the integration allows
  - SAQ A where every element of the payment page comes from a PCI DSS validated provider, by redirect or embedded frame, and its other eligibility criteria are met
  - Payment-page scripts authorized, integrity-checked and monitored for change (requirements 6.4.3 and 11.6.1, mandatory since March 31, 2025)
  - SAQ A merchants are not assessed on those two. One whose page embeds the provider's payment page or form confirms instead that the site is not susceptible to script attacks
- Tags: `payments`
- Checks: [PAY-002](#pay-002), [PAY-003](#pay-003)
- Sources: [PCI Security Standards Council: FAQ 1588](https://www.pcisecuritystandards.org/faqs/1588/), [FAQ 1291](https://www.pcisecuritystandards.org/faqs/1291/), [Important Updates Announced for Merchants Validating to Self-Assessment Questionnaire A](https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a)

#### EU Cyber Resilience Act, NIS2

- Applies when: Products with digital elements made available on the EU market in a commercial activity, paid or free (CRA). A website is not such a product in itself and falls in scope only as remote data processing that a product needs to work. Essential or important entities (NIS2)
- Asks of the site:
  - Vulnerability handling and security updates
  - Incident reporting
  - Under the CRA, reporting of actively exploited vulnerabilities and severe incidents since September 11, 2026
  - The CRA's main duties from December 11, 2027
- Tags: `eu`
- Checks: [SEC-022](#sec-022), [OPS-007](#ops-007)
- Sources: [EUR-Lex: Regulation (EU) 2024/2847 (Cyber Resilience Act)](https://eur-lex.europa.eu/eli/reg/2024/2847/oj), [Publications Office of the EU: Commission guidance on the application of Regulation (EU) 2024/2847 (Cyber Resilience Act), C/2026/6013](https://publications.europa.eu/resource/cellar/dcbc848b-e227-11f1-aefc-01aa75ed71a1.0006.01/DOC_1), [EUR-Lex: Directive (EU) 2022/2555 (NIS2)](https://eur-lex.europa.eu/eli/dir/2022/2555/oj), [European Commission: Safer and more secure digital products](https://commission.europa.eu/news-and-media/news/safer-and-more-secure-digital-products-2026-09-11_en)


## Radar and skipped

### Future / on the radar

As of December 2026.

- [`Content-Signal`](https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/) and the [IETF aipref](https://datatracker.ietf.org/wg/aipref/documents/) `Content-Usage` drafts ([draft-ietf-aipref-attach](https://datatracker.ietf.org/doc/draft-ietf-aipref-attach/)): wait for an RFC and crawler commitments.
- Shared AI-training opt-out: [OpenAI](https://openai.com/index/helping-websites-express-ai-training-preferences/), [Google](https://developers.google.com/search/blog/2026/10/ai-training-control), [Microsoft](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) said on October 30, 2026 that they will honor one `robots.txt` token, `__usage_ai-training`. [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) began recognizing it that day and is still rolling it out. It is a draft that states a usage preference and does not stop crawling. Bing honors it from February 1, 2027. Google plans to support it in early 2027, and OpenAI in "the coming months" with no date. Keep the per-crawler rules until each vendor confirms. Where `robots.txt` has no `Google-Extended` rule, Google plans to read the token as a `Google-Extended` disallow, which also ends grounding in the Gemini app. A site that wants to stay there adds an explicit `Google-Extended` allow.
- [RSL](https://rslstandard.org/), [TDMRep](https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240510/), [pay-per-crawl](https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/), [Web Bot Auth](https://datatracker.ietf.org/wg/webbotauth/about/): watch if licensing content to AI is a goal.
- [WCAG 3.0](https://www.w3.org/WAI/standards-guidelines/wcag/wcag3-intro/): Working Draft (September 2026). Its conformance model is still changing and has no A, AA or AAA levels, so there is no "WCAG 3 AA" to target. Review yearly.
- [EN 301 549 v4.1.1](https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en) (WCAG 2.2): published September 2026. v3.2.1 stays the harmonized standard for the Web Accessibility Directive until the EU Official Journal cites v4.1.1.
- EU Digital Omnibus: the AI part is law ([Regulation (EU) 2026/1744](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026R1744)). The data and cookie part is still before the European Parliament ([procedure 2025/0360(COD)](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0360%28COD%29)), so do not change consent practice yet.
- EU-US Data Privacy Framework: an appeal ([C-703/25 P](https://eur-lex.europa.eu/eli/C/2025/6610/oj)) against the General Court's judgment of September 3, 2025 was brought on October 31, 2025. Check its outcome where US vendors rely on the framework, and keep standard contractual clauses ready.
- [JPEG XL](https://web-platform-dx.github.io/web-features-explorer/features/jpegxl/): decodes in Chrome 155, Firefox 158 and Safari 17 but not yet Edge, so it is not Baseline. Use it as an optional first `<picture>` source ahead of AVIF until then.
- [Compression dictionaries](https://web-platform-dx.github.io/web-features-explorer/features/compression-dictionary-transport/): in Chromium and Firefox but not Safari, revisit when Baseline.
- [`No-Vary-Search`](https://datatracker.ietf.org/doc/draft-ietf-httpbis-no-vary-search/): an Internet-Draft in the RFC Editor queue. It lets caches ignore query parameters that do not change the response, such as tracking parameters. Revisit when Baseline.
- Agent discovery and commerce ([MCP `/.well-known/`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/seps/2127-mcp-server-cards.md), [NLWeb](https://github.com/nlweb-ai/NLWeb), WebMCP, [A2A agent cards](https://a2a-protocol.org/latest/specification/), [`agents.json`](https://github.com/wild-card-ai/agents-json), the checkout protocols [UCP](https://ucp.dev/) and [ACP](https://www.agenticcommerce.dev/) and the payment protocol [AP2](https://ap2-protocol.org/)): several specifications at different stages, none settled. Watch if agents acting or buying on the site is a goal. [WebMCP](https://developer.chrome.com/docs/ai/webmcp) is in a Chrome origin trial from Chrome 149. Cloudflare can serve [Markdown renditions](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/) by content negotiation (`Accept: text/markdown`).
- [Certificate lifetimes](https://cabforum.org/working-groups/server/baseline-requirements/requirements/): 200 days since March 15, 2026, 100 days from March 15, 2027 and 47 days from March 15, 2029. Domain validation reuse falls to 10 days in 2029, so renewal must be automated.
- ICANN Transfer Policy: the ICANN Board adopted the Transfer Policy Review recommendations on June 7, 2026 ([resolution 2026.06.07.04](https://www.icann.org/en/board-activities-and-meetings/materials/approved-resolutions-regular-meeting-of-the-icann-board-07-06-2026-en)). They remove the 60-day lock after a change of registrant ([GNSO final report](https://gnso.icann.org/sites/default/files/policy/2025/correspondence/tpr-team-to-gnso-council-04feb25-en.pdf)) and set a 30-day lock after a registration and after a transfer between registrars. No date is set. Until the new policy takes effect, [LNCH-015](#lnch-015) stands.
- [C2PA Content Credentials](https://c2pa.org/): watch if image provenance matters, and check that the image pipeline does not strip them.
- [California AB 566](https://cppa.ca.gov/announcements/2025/20251008_2.html): browsers must offer an opt-out preference signal from January 1, 2027. Expect more `Sec-GPC` requests.
- UK subscription contracts regime (DMCC Act 2024): the rules apply to subscription contracts entered into on or after January 1, 2027, and not to earlier ones ([government guidance](https://assets.publishing.service.gov.uk/media/6b198c6032c9f5eec411ecb6/subscription-contracts-rules-guidance.pdf), [S.I. 2026/1275](https://www.legislation.gov.uk/uksi/2026/1275/regulation/1/made)). The regime adds pre-contract information, renewal reminders, cooling-off rights and easy exit.
- US state privacy laws: [Louisiana](https://www.legis.la.gov/legis/Law.aspx?d=1487742) and [Oklahoma](https://oklegislature.gov/cf_pdf/2025-26%20ENR/SB/SB546%20ENR.PDF) (January 1, 2027), [Alabama](https://alaleg.gov/files/pdf/SearchableInstruments/2026RS/HB351-enr.pdf) (May 1, 2027) and [Vermont](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf) (January 1, 2028) join the list. [Delaware](https://news.delaware.gov/2026/09/02/governor-meyer-signed-historic-data-privacy-legislation-protecting-delaware-residents-and-businesses/)'s amendments apply from January 1, 2027.
- Children's online safety: California's [AB 2246](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB2246), [signed on September 10, 2026](https://www.gov.ca.gov/2026/09/10/governor-newsom-signs-the-strongest-child-safety-chatbot-and-social-media-laws-in-the-nation/), repeals its Age-Appropriate Design Code Act and enacts a replacement from January 1, 2027. [AB 1709](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB1709) on addictive features takes effect the same day, and the main duties of [SB 1119](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260SB1119) on companion chatbots become operative on July 1, 2027. New York's SAFE for Kids Act and its [rules](https://ag.ny.gov/press-release/2026/attorney-general-james-and-governor-hochul-release-final-safe-kids-act-rules) apply from January 25, 2027. The [EU KIDS Act](https://digital-strategy.ec.europa.eu/en/library/proposal-eu-kids-act-eu-keeping-internet-digital-spaces-accountable-and-trustworthy) was proposed on September 17, 2026. Confirm operative dates, and any court order that suspends them, if minors are an audience.
- California Digital Age Assurance Act ([AB 1043](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB1043), amended by [AB 1856](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB1856)): from January 1, 2027, operating systems and app stores give app developers an age-bracket signal on request. A developer requests one when its app is downloaded and launched. For devices set up before that date, the operating system offers the age interface before July 1, 2027. An app updated since January 1, 2026 and downloaded earlier requests the signal by the same date. It reaches app shells published in an app store. A developer that receives a signal is also deemed to know the user's age range on its websites where the user can create an account or signs in from that device.
- [EU Digital Fairness Act](https://commission.europa.eu/law/law-topic/consumer-protection-law/digital-fairness-act_en): proposed November 11, 2026, covering dark patterns, addictive design and unfair personalization. Watch if selling to EU consumers.
- [India DPDP Act](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf): notice, consent and security duties apply from May 13, 2027.

### Deliberately skipped

As of December 2026.

- `humans.txt`: optional credits for people to read. Nothing in this reference depends on it.
- `browserconfig.xml` / `msapplication-*`: [Windows tiles obsolete](https://www.microsoft.com/en-us/windows/windows-11-specifications).
- Safari `mask-icon`: Safari has shown regular favicons in tabs since [Safari 12](https://developer.apple.com/documentation/safari-release-notes/safari-12-release-notes).
- `meta keywords` ([ignored by Google Search](https://developers.google.com/search/docs/crawling-indexing/special-tags)), `X-UA-Compatible` ([Internet Explorer only](https://html.spec.whatwg.org/multipage/semantics.html#attr-meta-http-equiv-x-ua-compatible)), `crossdomain.xml` (Flash-era).
- `X-XSS-Protection: 1`: it [can open holes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-XSS-Protection) in browsers that still run the old filter.
- Sitemap ping endpoints: [deprecated by Google in 2023](https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping).
- Accessibility overlays: do not by themselves make a site conform ([European Commission: Web accessibility](https://digital-strategy.ec.europa.eu/en/policies/web-accessibility)).
- FAQ/HowTo markup for rich results: retired ([HowTo in 2023](https://developers.google.com/search/blog/2023/08/howto-faq-changes), [FAQ on May 7, 2026](https://developers.google.com/search/updates)).
- Markup or files made only for AI answers (GEO, AEO): [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) says none is needed for Google Search, its AI features included, and that this is the same work as search. [Microsoft](https://about.ads.microsoft.com/en/blog/post/december-2026/geo-in-2026-whats-changed-what-still-works) names search fundamentals as the foundation for Bing and Copilot and asks for no file made only for AI.
- W3C CSS Validator: it rejects some current CSS (`@starting-style`, for one), so its errors are hints. Stylelint in CI is the check.
- Privacy Sandbox ad APIs (Topics, Protected Audience, Attribution Reporting): [Google announced their retirement in October 2025](https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies).
- EU ODR platform link: the platform [closed on July 20, 2025](https://consumer-redress.ec.europa.eu/site-relocation_en). Remove the link from old templates.
- `SearchAction` markup for a sitelinks search box: Google [removed the feature from November 21, 2024](https://developers.google.com/search/blog/2024/10/sitelinks-search-box).
- `maximum-scale=1` or `user-scalable=no` to stop the zoom on focus: where the browser honors it, it blocks zoom for everyone ([WCAG 2.2, 1.4.4 Resize Text](https://www.w3.org/TR/WCAG22/#resize-text)). On iPhone, field text of 16 CSS px stops the zoom without that cost ([FORM-003](#form-003)).
- APCA in place of the WCAG 2 contrast ratios: every version of WCAG 2 that the laws in [Regulations and standards](#regulations-and-standards) refer to measures contrast as a ratio ([1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG22/#contrast-minimum)). APCA is at most an extra design aid.
- Proxying a tag manager or analytics script through the site's own domain to get past content blockers: it overrides a choice the visitor made ([ETH-004](#eth-004)). [CLNT-006](#clnt-006) tests that the core tasks work with a blocker on.


## Glossary

Short meanings for the terms and short names this reference uses without explaining them. A meaning here is a reminder, not a definition to rely on in a dispute: follow the standard or the law itself for that.

### Terms of this reference

| Term | Meaning |
|---|---|
| Basis | What a Required mark rests on: a named law or standard, or a house convention. A Required mark with no basis is a protective default |
| Check | One auditable statement with an identifier, a mark and a verify line |
| Family | The prefix of an identifier, such as `SEC`. It names a topic and never changes |
| Inclusive layer | An addition that adapts the universal experience to a particular need, such as another language or a simplified reading mode |
| Mark | Required, Recommended or Omit |
| Module | One file of checks on a subject, often with principles first |
| Principle | A statement of intent with no pass or fail test. It is context, not something to audit |
| Profile | A curated list of checks for one kind of site |
| Surface | Where evidence comes from: source, live, runtime or records |
| Tag | A fact about the project that a scoping answer settles, such as `eu` or `forms`. Marks and modules name tags after `when` |
| Universal experience | What every visitor gets, whatever their language, ability, device or connection |

### Web and operations

| Term | Meaning |
|---|---|
| ACME | The protocol by which a certificate authority issues and renews certificates automatically |
| ACR | Accessibility Conformance Report. A vendor's statement of how a product meets an accessibility standard, usually written on the VPAT template |
| AI crawler | A program that fetches pages for an AI company: to train models, to build a search index or to answer one person's request |
| API | Application programming interface. A way for one program to ask another for data or actions, on the web usually over HTTP |
| ARIA | Accessible Rich Internet Applications. Attributes that tell assistive technology the name, role and state of a custom control |
| Assistive technology | Software or hardware that people with disabilities use to operate a device, such as a screen reader, a switch or voice control |
| ASVS | The OWASP Application Security Verification Standard, a catalog of security requirements for applications |
| ATAG | Authoring Tool Accessibility Guidelines. The W3C guidelines for editors and other tools that produce web content |
| Baseline | A label for web features that work across a core set of browsers: Chrome, Edge, Firefox and Safari, on desktop and mobile. Newly available means in their current versions. Widely available means for 30 months ([web.dev](https://web.dev/baseline)) |
| bfcache | Back/forward cache. The browser keeps a page in memory so that Back and Forward show it at once |
| BIMI | A DNS record that lets a mail client show the sender's logo beside authenticated mail ([BIMI Group](https://bimigroup.org/implementation-guide/)) |
| CAA | Certification Authority Authorization. A DNS record that names the certificate authorities allowed to issue for a domain |
| Cache poisoning | Tricking a shared cache into storing a harmful response that it then serves to other visitors |
| Canonical | The address a page names as its preferred version, with `rel="canonical"` |
| CAPTCHA | A challenge meant to tell people from programs |
| CDN | Content delivery network. Servers in many places that keep copies of a site's files and answer each visitor from one nearby |
| CI | Continuous integration. The practice of building and checking every change, usually by a service that runs on each push or pull request |
| CLS | Cumulative Layout Shift. The Core Web Vital that measures how much visible content moves unexpectedly |
| CMS | Content management system. Software for writing, organizing and publishing content without editing code |
| CNAME | A DNS record that makes one name an alias of another |
| Core Web Vitals | Three field measures of loading, responsiveness and visual stability: LCP, INP and CLS |
| CORS | Cross-Origin Resource Sharing. Response headers by which a server lets pages from other origins read its responses |
| CRM | Customer relationship management system. Where an organization keeps its contacts and its dealings with them |
| CSP | Content Security Policy. A response header that lists where a page may load scripts, styles and other resources from |
| CSRF | Cross-site request forgery. Another site makes a signed-in visitor's browser send a request the visitor did not intend |
| DDoS | Distributed denial of service. A flood of requests from many sources meant to make a site unreachable |
| DKIM | DomainKeys Identified Mail. A signature on outgoing mail that a receiver checks against a key in the sender's DNS |
| DMARC | A DNS record that tells receivers what to do with mail that fails SPF and DKIM for a domain, and where to send reports |
| DNS | Domain Name System. The service that turns a domain name into the addresses and other records behind it |
| DNSSEC | Signatures on DNS records that let a resolver check that an answer was not altered |
| DPA | Data processing agreement. The contract between an organization and a vendor that handles personal data for it |
| DPO | Data protection officer |
| DSAR | Data subject access request. A person's request for a copy of the data an organization holds about them. Correction and deletion are separate rights, often asked for at the same time |
| Edge | The servers of a CDN closest to the visitor, where caching and rules run before a request reaches the origin server |
| ETag | A response header that identifies one version of a file, so that a browser can ask whether its copy is still current |
| Facade | A light placeholder shown in place of a third-party embed until the visitor asks for the real thing |
| GPC | Global Privacy Control. A browser signal (`Sec-GPC: 1`) that tells a site the visitor opts out of the sale or sharing of their data |
| GPP | Global Privacy Protocol. A format from the [IAB Tech Lab](https://iabtechlab.com/gpp/) for passing privacy choices, US state opt-outs included, to ad vendors |
| Hosted builder | A service that provides the editor, the hosting and usually the domain in one account |
| hreflang | An attribute that names the language, and optionally the region, of each alternate of a page, so that a search engine can show the right one |
| HSTS | HTTP Strict Transport Security. A response header that tells browsers to use only HTTPS for a domain, for a stated time |
| HTTP and HTTPS | The protocol by which browsers and servers exchange requests and responses. HTTPS is HTTP inside an encrypted TLS connection |
| Hydration | The step in which a JavaScript framework attaches behavior to HTML that the server already rendered |
| ICANN | Internet Corporation for Assigned Names and Numbers. It coordinates domain names and sets the policies registrars follow |
| Identity provider | A service that signs people in on behalf of a site |
| INP | Interaction to Next Paint. The Core Web Vital that measures how long a page takes to respond visibly to input |
| IPFS | InterPlanetary File System. A network that finds a file by its content, not by a location |
| JSON-LD | A way to write structured data as JSON inside a `<script>` element |
| KPI | Key performance indicator. A number chosen to show whether a goal is being met |
| LCP | Largest Contentful Paint. The Core Web Vital that measures when the largest image, video or text block in the viewport is rendered |
| LLM | Large language model |
| MCP | Model Context Protocol. A protocol through which an AI assistant calls tools and reads data that a server offers |
| Media type | The label, such as `text/html`, that a server gives a response in `Content-Type` so that the browser knows how to handle it. A browser may sniff the content where the label is missing |
| MFA | Multi-factor authentication. Signing in with two or more proofs, such as a password and a code |
| MTA-STS | A policy, published over HTTPS, that tells sending mail servers to require TLS when they deliver to a domain |
| MX | The DNS record that names the mail servers of a domain |
| NIST | The US National Institute of Standards and Technology, which publishes the SP 800-63 guidelines on digital identity |
| `noindex` | A robots value, in a meta tag or the `X-Robots-Tag` header, that asks search engines to leave a page out of their results |
| OAuth | A standard by which a person lets one service act on their account at another without sharing a password |
| OIDC | OpenID Connect. A sign-in layer on top of OAuth, used for single sign-on |
| Origin | The scheme, host and port of a URL together. Browsers use it as their main security boundary |
| OWASP | Open Worldwide Application Security Project. The nonprofit behind the ASVS, the Top 10 lists and the cheat sheets |
| Passkey | A sign-in credential kept by the device or a password manager that replaces a password. It is built on WebAuthn |
| Progressive enhancement | Building so that core content works in any browser and richer behavior is added where the browser supports it |
| PWA | Progressive web app. A site that can be installed with its own icon and window, through a web app manifest and often a service worker |
| RACI | A table that says who is responsible, accountable, consulted and informed for each task |
| Registrar | The company through which a domain name is registered and renewed |
| Registry lock | A lock held by the registry of a top-level domain, which changes a domain only after an out-of-band check, such as a phone call from the registry to the registrar |
| `robots.txt` | A file at the root of a site that asks crawlers which paths to fetch. It is a request, not access control |
| RPO and RTO | Recovery point objective and recovery time objective. How much recent data a restore may lose, and how long a restore may take |
| RTL | Right to left, as Arabic and Hebrew are written |
| SAML | An older standard for single sign-on, common in large organizations |
| SAQ | Self-Assessment Questionnaire. The form on which an eligible merchant reports how it meets PCI DSS, chosen by how it takes payments. SAQ A is the one for merchants that hand all card handling to a provider |
| SCIM | A standard for creating and removing user accounts automatically from an identity provider |
| Screen reader | Software that reads the screen aloud or sends it to a braille display |
| Service worker | A script the browser runs in the background for a site. It can answer requests from a cache, which lets a site work offline |
| Site | In browser terms, a registrable domain such as `example.com` and everything under it, with the scheme counted for `SameSite` cookies. It is wider than an origin |
| SPF | Sender Policy Framework. A DNS record that lists the servers allowed to send mail for a domain |
| SSG | Static site generator. A tool that builds every page ahead of time as files |
| SSO | Single sign-on. One sign-in that works across several services |
| Structured data | Machine-readable statements about a page's content, usually in the Schema.org vocabulary |
| Subresource Integrity | An `integrity` attribute that makes the browser refuse a file whose hash does not match |
| TCF | Transparency and Consent Framework. A format from [IAB Europe](https://iabeurope.eu/transparency-consent-framework/) for passing consent choices to ad vendors |
| TLD | Top-level domain, such as `.com` or `.org` |
| TLS | Transport Layer Security. The encryption underneath HTTPS |
| TLS-RPT | A DNS record that asks mail servers to report failures to deliver over TLS |
| TTL | Time to live. How long a DNS answer or a cached response may be reused |
| UGC | User-generated content |
| URL | The address of a resource on the web |
| UTM | Parameters such as `utm_source` that are added to a link to tell an analytics tool which campaign a visit came from |
| VPAT | Voluntary Product Accessibility Template. The usual form for an ACR ([Section508.gov](https://www.section508.gov/sell/how-to-create-acr-with-vpat/)) |
| WAF | Web application firewall. A filter in front of a site that blocks requests matching known attack patterns |
| WAVE | WebAIM's suite of tools for evaluating the accessibility of web content ([WebAIM](https://wave.webaim.org/help)) |
| WCAG | Web Content Accessibility Guidelines. The W3C standard for accessible web content, with success criteria at levels A, AA and AAA |
| Web cache deception | Tricking a shared cache into storing a signed-in visitor's private page, which an attacker then fetches |
| WebAuthn | The browser API behind passkeys and security keys |
| Webhook | An HTTP request that one service sends to another when something happens |

### Laws and standards by short name

[Regulations and standards](#regulations-and-standards) says when each applies and what it asks.

| Short name | Full name | Where |
|---|---|---|
| ACA | Accessible Canada Act | Canada |
| ADA | Americans with Disabilities Act | United States |
| AODA | Accessibility for Ontarians with Disabilities Act | Ontario |
| CalOPPA | California Online Privacy Protection Act | California |
| CAN-SPAM | Controlling the Assault of Non-Solicited Pornography and Marketing Act | United States |
| CASL | Canada's anti-spam legislation | Canada |
| CCPA and CPRA | California Consumer Privacy Act, as amended by the California Privacy Rights Act | California |
| CFR | Code of Federal Regulations, the rules of US federal agencies by title and section | United States |
| CIPA | California Invasion of Privacy Act | California |
| COPPA | Children's Online Privacy Protection Act | United States |
| CRA | Cyber Resilience Act | European Union |
| DMCA | Digital Millennium Copyright Act | United States |
| DMCC Act | Digital Markets, Competition and Consumers Act 2024 | United Kingdom |
| DPDP Act | Digital Personal Data Protection Act | India |
| DSA | Digital Services Act | European Union |
| EAA | European Accessibility Act | European Union |
| EEA | European Economic Area | The EU member states with Iceland, Liechtenstein and Norway |
| FADP | Federal Act on Data Protection | Switzerland |
| FTC | Federal Trade Commission | United States |
| GDPR | General Data Protection Regulation | European Union, with a UK version |
| GPSR | General Product Safety Regulation | European Union |
| HIPAA | Health Insurance Portability and Accountability Act | United States |
| LGPD | Lei Geral de Proteção de Dados Pessoais | Brazil |
| NIS2 | Directive on measures for a high common level of cybersecurity | European Union |
| PCI DSS | Payment Card Industry Data Security Standard | Card networks, worldwide |
| PECR | Privacy and Electronic Communications (EC Directive) Regulations 2003 | United Kingdom |
| PIPEDA | Personal Information Protection and Electronic Documents Act | Canada |
| PIPL | Personal Information Protection Law | China |
| TCPA | Telephone Consumer Protection Act | United States |
| VPPA | Video Privacy Protection Act | United States |


## Sources

Sources were checked in December 2026.

**Ethics**

- [W3C: Ethical Web Principles](https://www.w3.org/TR/ethical-web-principles/)

**Accessibility**

- [Accessibility Standards Canada: Summary: CAN/ASC-EN 301 549:2024](https://accessible.canada.ca/standards-and-technical-guides/standards-and-technical-guides-database/summary-can-asc-en-301-5492024-accessibility-requirements-ict-products-and-services-en-301-5492021-idt)
- [Canada Gazette, Part II: Regulations Amending the Accessible Canada Regulations: SOR/2025-255](https://gazette.gc.ca/rp-pr/p2/2025/2025-12-17/html/sor-dors255-eng.html)
- [EUR-Lex: Directive (EU) 2016/2102 (Web Accessibility Directive)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016L2102)
- [EUR-Lex: Directive (EU) 2019/882 (European Accessibility Act)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32019L0882)
- [European Commission: AccessibleEU: European accessibility standard EN 301 549 has been updated](https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en)
- [European Commission: Web accessibility](https://digital-strategy.ec.europa.eu/en/policies/web-accessibility)
- [European Commission: Web Accessibility Directive: standards and harmonisation](https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation)
- [Federal Register: Extension of Compliance Dates for Nondiscrimination on the Basis of Disability: Accessibility of Web Content and Mobile Applications of Recipients of Departmental Financial Assistance (interim final rule, May 11, 2026)](https://www.federalregister.gov/documents/2026/05/11/2026-09266/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web)
- [Federal Register: Extension of Compliance Dates for Nondiscrimination on the Basis of Disability: Accessibility of Web Information and Services of State and Local Government Entities (interim final rule, April 20, 2026)](https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web)
- [GOV.UK: Understanding accessibility requirements for public sector bodies](https://www.gov.uk/guidance/accessibility-requirements-for-public-sector-websites-and-apps)
- [Government of Canada: Summary of the Accessible Canada Regulations](https://www.canada.ca/en/employment-social-development/programs/accessible-canada/regulations-summary-act.html)
- [Government of Ontario: O. Reg. 191/11: Integrated Accessibility Standards](https://www.ontario.ca/laws/regulation/110191)
- [legislation.gov.uk: The Public Sector Bodies (Websites and Mobile Applications) (No. 2) Accessibility Regulations 2018, regulation 4](https://www.legislation.gov.uk/uksi/2018/952/regulation/4)
- [Section508.gov: How to Create an Accessibility Conformance Report Using a Voluntary Product Accessibility Template (VPAT)](https://www.section508.gov/sell/how-to-create-acr-with-vpat/)
- [U.S. Access Board: Revised 508 Standards and 255 Guidelines](https://www.access-board.gov/ict/)
- [U.S. Court of Appeals for the Ninth Circuit: Robles v. Domino's Pizza, LLC (January 15, 2019)](https://cdn.ca9.uscourts.gov/datastore/opinions/2019/01/15/17-55504.pdf)
- [U.S. Department of Health and Human Services: HHS' Office for Civil Rights Extends Web and Mobile Accessibility Compliance Deadline](https://www.hhs.gov/press-room/hhs-extends-mobile-and-web-accessibility-deadline.html)
- [U.S. Department of Justice: ADA.gov archive: Settlement Agreement between the United States of America and Ahold U.S.A., Inc. and Peapod, LLC](https://archive.ada.gov/peapod_sa.htm)
- [U.S. Department of Justice: ADA.gov: Guidance on web accessibility and the ADA](https://www.ada.gov/resources/web-guidance/)
- [U.S. Department of Justice: ADA.gov: State and local governments, first steps toward complying with the ADA Title II web and mobile application accessibility rule](https://www.ada.gov/resources/web-rule-first-steps/)
- [U.S. General Services Administration: Section508.gov: Accessibility Conformance Report (ACR) and VPAT FAQ](https://www.section508.gov/sell/acr-vpat-faq/)
- [W3C: Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/)
- [W3C Web Accessibility Initiative: ARIA Authoring Practices Guide: Patterns](https://www.w3.org/WAI/ARIA/apg/patterns/)
- [W3C Web Accessibility Initiative: ATAG at a Glance](https://www.w3.org/WAI/standards-guidelines/atag/glance/)
- [W3C Web Accessibility Initiative: Evaluating web accessibility overview](https://www.w3.org/WAI/test-evaluate/)
- [W3C Web Accessibility Initiative: WCAG 2 Overview](https://www.w3.org/WAI/standards-guidelines/wcag/)
- [W3C Web Accessibility Initiative: WCAG 2.2 success criteria (JSON)](https://www.w3.org/WAI/WCAG22/wcag.json)
- [W3C Web Accessibility Initiative: WCAG 3 Introduction](https://www.w3.org/WAI/standards-guidelines/wcag/wcag3-intro/)
- [web.dev: Learn Accessibility: Content structure](https://web.dev/learn/accessibility/structure)

**Client agnosticism & resilience**

- [Apple: Safari 12 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-12-release-notes)
- [Apple: Safari Web Content Guide: Configuring Web Applications](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html)
- [MDN: Experimental features in Firefox](https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Experimental_features)
- [MDN: Making PWAs installable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable)
- [MDN: prefers-reduced-data](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-data)
- [MDN: prefers-reduced-transparency](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-transparency)
- [MDN: Progressive enhancement](https://developer.mozilla.org/en-US/docs/Glossary/Progressive_Enhancement)
- [MDN: Save-Data header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data)
- [MDN: The meta element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta)
- [W3C: Web Application Manifest](https://www.w3.org/TR/appmanifest/)
- [web.dev: Adaptive icon support in PWAs with maskable icons](https://web.dev/articles/maskable-icon)
- [web.dev: Baseline](https://web.dev/baseline)
- [web.dev: Learn PWA: Web app manifest](https://web.dev/learn/pwa/web-app-manifest)

**Internationalization & localization**

- [EUR-Lex: Regulation (EU) 2018/302 on unjustified geo-blocking](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32018R0302)
- [Google Search Central: Localized versions of your pages](https://developers.google.com/search/docs/specialty/international/localized-versions)
- [Google Search Central: Managing multi-regional and multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
- [IETF: RFC 5321: Simple Mail Transfer Protocol](https://www.rfc-editor.org/rfc/rfc5321.html)
- [OWASP: Email Validation and Verification in Identity Systems Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.html)

**Security**

- [CA/Browser Forum: Latest Baseline Requirements (TLS server certificates)](https://cabforum.org/working-groups/server/baseline-requirements/requirements/)
- [hstspreload.org: HSTS Preload List Removal](https://hstspreload.org/removal/)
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
- [OWASP: Application Security Verification Standard 5.0.0: V1 Encoding and Sanitization](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md)
- [OWASP: Application Security Verification Standard 5.0.0: V7 Session Management](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x16-V7-Session-Management.md)
- [OWASP: ASVS 5.0.0: What is the ASVS?](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x03-What-is-the-ASVS.md)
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

- [Alabama Legislature: HB 351 (2026), enrolled](https://alaleg.gov/files/pdf/SearchableInstruments/2026RS/HB351-enr.pdf)
- [California Department of Justice: California Consumer Privacy Act (CCPA)](https://oag.ca.gov/privacy/ccpa)
- [California Department of Justice: How to Read a Privacy Policy](https://oag.ca.gov/privacy/facts/online-privacy/privacy-policy)
- [California Legislative Information: AB-1043 Age verification signals: software applications and online services (2025-2026)](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB1043)
- [California Legislative Information: AB-1709 Covered platforms: age restriction: e-Safety Advisory Commission (2025-2026)](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB1709)
- [California Legislative Information: AB-1856 Age verification signals: software applications (2025-2026)](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB1856)
- [California Legislative Information: AB-2246 Online service, product, or feature: access by children (2025-2026)](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB2246)
- [California Legislative Information: Business and Professions Code, Section 22575](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=BPC&sectionNum=22575)
- [California Legislative Information: California Constitution, Article IV, Section 8](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CONS&sectionNum=SEC.%208.&article=IV)
- [California Legislative Information: Penal Code, Section 631](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=PEN&sectionNum=631)
- [California Legislative Information: SB-1119 Companion chatbots: children's safety (2025-2026)](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260SB1119)
- [California Privacy Protection Agency: California Consumer Privacy Act Regulations (effective January 1, 2026)](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf)
- [California Privacy Protection Agency: Governor Signs Groundbreaking Privacy Bill Making It Easier for Californians to Protect Their Personal Data (AB 566, opt-out preference signals in browsers)](https://cppa.ca.gov/announcements/2025/20251008_2.html)
- [Cloudflare: Cloudflare Cookies](https://developers.cloudflare.com/fundamentals/reference/policies-compliances/cloudflare-cookies/)
- [Cloudflare: Rules: Response body inspection](https://developers.cloudflare.com/rules/configuration-rules/response-body-inspection/)
- [Cloudflare: WAF: Email Address Obfuscation](https://developers.cloudflare.com/waf/tools/scrape-shield/email-address-obfuscation/)
- [Cloudflare: Zaraz: Load Zaraz manually](https://developers.cloudflare.com/zaraz/advanced/load-zaraz-manually/)
- [Colorado Attorney General: Universal Opt-Out and the Colorado Privacy Act](https://coag.gov/opt-out/)
- [Connecticut Attorney General: The Connecticut Data Privacy Act](https://portal.ct.gov/ag/sections/privacy/the-connecticut-data-privacy-act)
- [EUR-Lex: Case C-703/25 P, Latombe v Commission (notice of appeal, OJ C, 2025/6610)](https://eur-lex.europa.eu/eli/C/2025/6610/oj)
- [EUR-Lex: Directive 2002/58/EC on privacy and electronic communications (consolidated December 19, 2009)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02002L0058-20091219)
- [EUR-Lex: Regulation (EU) 2016/679 (GDPR)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016R0679)
- [European Commission: Proposal for an EU KIDS Act](https://digital-strategy.ec.europa.eu/en/library/proposal-eu-kids-act-eu-keeping-internet-digital-spaces-accountable-and-trustworthy)
- [European Data Protection Board: Guidelines 2/2023 on the technical scope of Art. 5(3) of the ePrivacy Directive (version 2.0, adopted October 7, 2024)](https://www.edpb.europa.eu/system/files/documents/2024-10/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_en_0.pdf)
- [European Data Protection Board: Guidelines 3/2018 on the territorial scope of the GDPR (Article 3)](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_3_2018_territorial_scope_after_public_consultation_en_1.pdf)
- [European Parliament: Legislative Observatory: Procedure File 2025/0360(COD)](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0360%28COD%29)
- [Federal Register: Children's Online Privacy Protection Rule (final rule, April 22, 2025)](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule)
- [Federal Register of Legislation (Australia): Privacy Act 1988](https://www.legislation.gov.au/C2004A03712/latest/text)
- [Fedlex: Federal Act on Data Protection (FADP)](https://www.fedlex.admin.ch/eli/cc/2022/491/en)
- [Global Privacy Control: How to Implement Global Privacy Control (GPC) for Publishers](https://globalprivacycontrol.org/implementation)
- [Google: Google Ads Help: Updates to consent mode for traffic in European Economic Area (EEA)](https://support.google.com/google-ads/answer/13695607)
- [Google: Tag Platform: Set up consent mode on websites](https://developers.google.com/tag-platform/security/guides/consent)
- [Governor of California: Governor Newsom signs the strongest child safety chatbot and social media laws in the nation](https://www.gov.ca.gov/2026/09/10/governor-newsom-signs-the-strongest-child-safety-chatbot-and-social-media-laws-in-the-nation/)
- [IAB Europe: TCF: Transparency & Consent Framework](https://iabeurope.eu/transparency-consent-framework/)
- [IAB Tech Lab: Global Privacy Protocol](https://iabtechlab.com/gpp/)
- [Information Commissioner's Office: Age appropriate design: a code of practice for online services](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/)
- [Information Commissioner's Office: Guidance on the use of storage and access technologies: What are the exceptions?](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/)
- [Information Commissioner's Office: Guide to accountability and governance: Documentation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/documentation/)
- [Information Commissioner's Office: Right to erasure](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure/)
- [legislation.gov.uk: Regulation (EU) 2016/679 (UK GDPR), Article 3](https://www.legislation.gov.uk/eur/2016/679/article/3)
- [legislation.gov.uk: The Privacy and Electronic Communications (EC Directive) Regulations 2003, Schedule A1](https://www.legislation.gov.uk/uksi/2003/2426/schedule/A1)
- [Louisiana State Legislature: RS 51:1780.13](https://www.legis.la.gov/legis/Law.aspx?d=1487742)
- [LégisQuébec: Act respecting the protection of personal information in the private sector (chapter P-39.1)](https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1)
- [Maryland General Assembly: HB 603 (2024): Consumer Protection - Online Products and Services - Data of Children (Maryland Kids Code)](https://mgaleg.maryland.gov/mgawebsite/Legislation/Details/hb0603?ys=2024RS)
- [Ministry of Electronics and Information Technology (India): Digital Personal Data Protection Rules, 2025](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf)
- [National People's Congress: Personal Information Protection Law of the People's Republic of China](http://en.npc.gov.cn.cdurl.cn/2021-12/29/c_694559.htm)
- [Nebraska Legislature: Revised Statutes 87-1309](https://nebraskalegislature.gov/laws/statutes.php?statute=87-1309)
- [Netlify: Snippet injection](https://docs.netlify.com/build/post-processing/snippet-injection/)
- [New York State Attorney General: Attorney General James and Governor Hochul release final SAFE for Kids Act rules](https://ag.ny.gov/press-release/2026/attorney-general-james-and-governor-hochul-release-final-safe-kids-act-rules)
- [Office of the Law Revision Counsel: 18 U.S.C. 2710: Wrongful disclosure of video tape rental or sale records](https://uscode.house.gov/us/usc/t18/s2710/)
- [Office of the Privacy Commissioner of Canada: PIPEDA fair information principles](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/p_principle/)
- [Oklahoma Legislature: SB 546 (2025-2026), enrolled](https://oklegislature.gov/cf_pdf/2025-26%20ENR/SB/SB546%20ENR.PDF)
- [Presidência da República: Lei nº 13.709 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)
- [South Carolina Legislature: H. 3431 (2025-2026)](https://www.scstatehouse.gov/sess126_2025-2026/bills/3431)
- [State of Delaware: Governor Meyer Signed Historic Data Privacy Legislation, Protecting Delaware Residents and Businesses](https://news.delaware.gov/2026/09/02/governor-meyer-signed-historic-data-privacy-legislation-protecting-delaware-residents-and-businesses/)
- [U.S. Department of Health and Human Services: Use of online tracking technologies by HIPAA covered entities and business associates](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/hipaa-online-tracking/index.html)
- [Vermont General Assembly: 9 V.S.A. § 2449a](https://legislature.vermont.gov/statutes/section/09/062/02449a)
- [Vermont General Assembly: Act 145 (2026), as enacted](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf)
- [W3C: Global Privacy Control (GPC)](https://www.w3.org/TR/gpc/)
- [Washington State Office of the Attorney General: Protecting Washingtonians' personal health data and privacy](https://www.atg.wa.gov/protecting-washingtonians-personal-health-data-and-privacy)
- [WebKit: Tracking Prevention in WebKit](https://webkit.org/tracking-prevention/)

**Legal & compliance**

- [Bayern.Recht: Medienstaatsvertrag (MStV), § 18 Informationspflichten und Auskunftsrechte](https://www.gesetze-bayern.de/Content/Document/MStV-18)
- [California Department of Justice: SB 478: Hidden Fees](https://oag.ca.gov/hiddenfees)
- [California Legislative Information: Business and Professions Code, Section 17602](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17602&lawCode=BPC)
- [Creative Commons: Frequently Asked Questions](https://creativecommons.org/faq/)
- [Creative Commons: Recommended practices for attribution](https://wiki.creativecommons.org/Recommended_practices_for_attribution)
- [eCFR: 15 CFR 734.17, Export of encryption source code and object code software](https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-734/section-734.17)
- [eCFR: 16 CFR Part 425, Use of Prenotification Negative Option Plans](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-425)
- [eCFR: 16 CFR Part 464: Rule on Unfair or Deceptive Fees](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-464)
- [EUR-Lex: Directive (EU) 2022/2555 (NIS2)](https://eur-lex.europa.eu/eli/dir/2022/2555/oj)
- [EUR-Lex: Directive (EU) 2024/825 (empowering consumers for the green transition)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024L0825)
- [EUR-Lex: Directive 2000/31/EC on electronic commerce](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32000L0031)
- [EUR-Lex: Directive 2005/29/EC on unfair commercial practices (consolidated September 27, 2026)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02005L0029-20260927)
- [EUR-Lex: Directive 2011/83/EU on consumer rights (consolidated September 27, 2026)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02011L0083-20260927)
- [EUR-Lex: Directive 98/6/EC on price indications (consolidated May 28, 2022)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A01998L0006-20220528)
- [EUR-Lex: Regulation (EU) 2022/2065 (Digital Services Act)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022R2065)
- [EUR-Lex: Regulation (EU) 2023/988 on general product safety](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023R0988)
- [EUR-Lex: Regulation (EU) 2024/2847 (Cyber Resilience Act)](https://eur-lex.europa.eu/eli/reg/2024/2847/oj)
- [European Commission: Consumer Redress in the EU: Site relocation](https://consumer-redress.ec.europa.eu/site-relocation_en)
- [European Commission: Digital Fairness Act](https://commission.europa.eu/law/law-topic/consumer-protection-law/digital-fairness-act_en)
- [European Commission: Safer and more secure digital products](https://commission.europa.eu/news-and-media/news/safer-and-more-secure-digital-products-2026-09-11_en)
- [Federal Register: Revision of the Negative Option Rule, Withdrawal of the CARS Rule, Removal of the Non-Compete Rule To Conform These Rules to Federal Court Decisions (final rule, February 12, 2026)](https://www.federalregister.gov/documents/2026/02/12/2026-02866/revision-of-the-negative-option-rule-withdrawal-of-the-cars-rule-removal-of-the-non-compete-rule-to)
- [Fedlex: Bundesgesetz gegen den unlauteren Wettbewerb (UWG)](https://www.fedlex.admin.ch/eli/cc/1988/223_223_223/de)
- [Financial Conduct Authority: FCA Handbook, Funeral Plan: Conduct of Business sourcebook, FPCOB 4.2 Communications and financial promotions: the obligations](https://handbook.fca.org.uk/handbook/fpcob4/fpcob4s2)
- [Gesetze im Internet: Digitale-Dienste-Gesetz (DDG), § 5 Allgemeine Informationspflichten](https://www.gesetze-im-internet.de/ddg/__5.html)
- [GOV.UK: Online Safety Act: explainer](https://www.gov.uk/government/publications/online-safety-act-explainer/online-safety-act-explainer)
- [GOV.UK: Subscription rules guidance: Part 4, Chapter 2 of the Digital Markets, Competition and Consumers Act 2024 and the Consumer Subscription Contracts (Cancellation and Information) Regulations 2026](https://assets.publishing.service.gov.uk/media/6b198c6032c9f5eec411ecb6/subscription-contracts-rules-guidance.pdf)
- [ISO: ISO 24495-2:2025 Plain language, Part 2: Legal communication](https://www.iso.org/standard/85774.html)
- [legislation.gov.uk: Digital Markets, Competition and Consumers Act 2024, Part 4](https://www.legislation.gov.uk/ukpga/2024/13/part/4)
- [legislation.gov.uk: Online Safety Act 2023, Schedule 1](https://www.legislation.gov.uk/ukpga/2023/50/schedule/1)
- [legislation.gov.uk: Online Safety Act 2023, section 12](https://www.legislation.gov.uk/ukpga/2023/50/section/12)
- [legislation.gov.uk: Online Safety Act 2023, section 230](https://www.legislation.gov.uk/ukpga/2023/50/section/230)
- [legislation.gov.uk: Online Safety Act 2023, section 4](https://www.legislation.gov.uk/ukpga/2023/50/section/4)
- [legislation.gov.uk: Online Safety Act 2023, section 61](https://www.legislation.gov.uk/ukpga/2023/50/section/61)
- [legislation.gov.uk: The Consumer Subscription Contracts (Cancellation and Information) Regulations 2026, regulation 1](https://www.legislation.gov.uk/uksi/2026/1275/regulation/1/made)
- [legislation.gov.uk: The Electronic Commerce (EC Directive) Regulations 2002, regulation 6](https://www.legislation.gov.uk/uksi/2002/2013/regulation/6)
- [Ofcom: Important dates for Online Safety compliance](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/important-dates-for-online-safety-compliance)
- [Office of the Law Revision Counsel: 15 U.S.C. 8403: Negative option marketing on the Internet](https://uscode.house.gov/us/usc/t15/s8403/)
- [RIS: E-Commerce-Gesetz (ECG)](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20001703)
- [RIS: Mediengesetz (MedienG)](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10000719)
- [U.S. Copyright Office: Section 512 of Title 17](https://copyright.gov/512/)

**Infrastructure & services**

- [BIMI Group: Implementation Guide](https://bimigroup.org/implementation-guide/)
- [Cloudflare: Pages: Headers](https://developers.cloudflare.com/pages/configuration/headers/)
- [Cloudflare: Workers: Headers](https://developers.cloudflare.com/workers/static-assets/headers/)
- [ICANN: Approved Resolutions, Regular Meeting of the ICANN Board, June 7, 2026](https://www.icann.org/en/board-activities-and-meetings/materials/approved-resolutions-regular-meeting-of-the-icann-board-07-06-2026-en)
- [ICANN: Enforcement of registration data accuracy obligations before and after GDPR](https://www.icann.org/resources/pages/registration-data-accuracy-obligations-gdpr-2021-06-14-en)
- [ICANN: Transfer Policy](https://www.icann.org/en/contracted-parties/accredited-registrars/resources/domain-name-transfers/policy)
- [ICANN GNSO: Final Report on the Transfer Policy Review Policy Development Process (February 4, 2025)](https://gnso.icann.org/sites/default/files/policy/2025/correspondence/tpr-team-to-gnso-council-04feb25-en.pdf)
- [IETF: RFC 8657: Certification Authority Authorization (CAA) Record Extensions for Account URI and ACME Method Binding](https://www.rfc-editor.org/rfc/rfc8657.html)
- [IETF: RFC 8659: DNS Certification Authority Authorization (CAA) Resource Record](https://www.rfc-editor.org/rfc/rfc8659.html)
- [Let's Encrypt: Certification Authority Authorization (CAA)](https://letsencrypt.org/docs/caa/)
- [Netlify: Custom headers](https://docs.netlify.com/manage/routing/headers/)
- [RFC Editor: RFC 1034 (P. Mockapetris, Legacy stream): Domain Names - Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034.html)

**Performance & optimization**

- [Chrome for Developers: Enabling bfcache for Cache-Control: no-store](https://developer.chrome.com/docs/web-platform/bfcache-ccns)
- [IETF: draft-ietf-httpbis-no-vary-search: The No-Vary-Search HTTP Caching Extension](https://datatracker.ietf.org/doc/draft-ietf-httpbis-no-vary-search/)
- [IETF: RFC 9111: HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)
- [IETF: RFC 9213: Targeted HTTP Cache Control](https://www.rfc-editor.org/rfc/rfc9213.html)
- [MDN: HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching)
- [MDN: Redirections in HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections)
- [MDN: Speculation Rules API](https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API)
- [RFC Editor: RFC 5861 (M. Nottingham, Independent Submission): HTTP Cache-Control Extensions for Stale Content](https://www.rfc-editor.org/rfc/rfc5861.html)
- [Web Platform Status: AVIF](https://webstatus.dev/features/avif)
- [web-features explorer: AVIF](https://web-platform-dx.github.io/web-features-explorer/features/avif/)
- [web-features explorer: Compression Dictionary Transport](https://web-platform-dx.github.io/web-features-explorer/features/compression-dictionary-transport/)
- [web-features explorer: JPEG XL](https://web-platform-dx.github.io/web-features-explorer/features/jpegxl/)
- [web.dev: Back/forward cache](https://web.dev/articles/bfcache)
- [web.dev: Best practices for fonts](https://web.dev/articles/font-best-practices)
- [web.dev: Preload critical assets to improve loading speed](https://web.dev/articles/preload-critical-assets)
- [web.dev: The most effective ways to improve Core Web Vitals](https://web.dev/articles/top-cwv)
- [web.dev: Time to First Byte (TTFB)](https://web.dev/articles/ttfb)
- [web.dev: Web Vitals](https://web.dev/articles/vitals)

**Sustainability**

- [W3C: Web Sustainability Guidelines (WSG)](https://www.w3.org/TR/web-sustainability-guidelines/)

**Search & discoverability**

- [DuckDuckGo: Where do DuckDuckGo search results come from?](https://duckduckgo.com/duckduckgo-help-pages/results/sources)
- [Google: Search Console Help: Change of Address tool](https://support.google.com/webmasters/answer/9370220)
- [Google Search Central: Block Search indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- [Google Search Central: How to specify a canonical URL with rel="canonical" and other methods](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Google Search Central: Latest documentation updates](https://developers.google.com/search/updates)
- [Google Search Central: Meta Tags and Attributes that Google Supports](https://developers.google.com/search/docs/crawling-indexing/special-tags)
- [Google Search Central: Provide a site name to Google Search](https://developers.google.com/search/docs/appearance/site-names)
- [Google Search Central: Qualify your outbound links to Google](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)
- [Google Search Central: Robots Meta Tags Specifications](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
- [Google Search Central Blog: Changes to HowTo and FAQ rich results](https://developers.google.com/search/blog/2023/08/howto-faq-changes)
- [Google Search Central Blog: Farewell, Sitelinks Search Box](https://developers.google.com/search/blog/2024/10/sitelinks-search-box)
- [Google Search Central Blog: Sitemaps ping endpoint is going away](https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping)
- [IETF: RFC 9309: Robots Exclusion Protocol](https://datatracker.ietf.org/doc/html/rfc9309)
- [Microsoft: Windows 11 Specs and System Requirements](https://www.microsoft.com/en-us/windows/windows-11-specifications)
- [Microsoft Advertising: GEO in 2026](https://about.ads.microsoft.com/en/blog/post/december-2026/geo-in-2026-whats-changed-what-still-works)
- [sitemaps.org: Sitemaps XML format](https://www.sitemaps.org/protocol.html)
- [WHATWG: HTML Standard: The X-UA-Compatible pragma](https://html.spec.whatwg.org/multipage/semantics.html#attr-meta-http-equiv-x-ua-compatible)
- [Yahoo Help: How your content is ranked](https://uk.help.yahoo.com/kb/SLN35619.html)

**AI & agents**

- [A2A Protocol: Specification](https://a2a-protocol.org/latest/specification/)
- [Agentic Commerce Protocol](https://www.agenticcommerce.dev/)
- [Amazon: Amazon Web Search crawlers](https://developer.amazon.com/docs/amazonbot/amazonbot)
- [Anthropic: Does Anthropic crawl data from the web, and how can site owners block the crawler?](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)
- [Anthropic: How do Anthropic-hosted browsers identify themselves when they browse the web on a user's behalf?](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf)
- [AP2: Agent Payments Protocol Documentation](https://ap2-protocol.org/)
- [Apple: About Applebot](https://support.apple.com/en-us/119829)
- [C2PA: Verifying Media Content Sources](https://c2pa.org/)
- [Chrome for Developers: WebMCP](https://developer.chrome.com/docs/ai/webmcp)
- [Cloudflare: AI Crawl Control: What is Pay Per Crawl?](https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/)
- [Cloudflare: Bots: robots.txt setting](https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/)
- [Cloudflare: Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/)
- [Common Crawl: CCBot](https://commoncrawl.org/ccbot)
- [EUR-Lex: Regulation (EU) 2026/1744 (Digital Omnibus on AI)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026R1744)
- [European Commission: AI Act Service Desk: Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113)
- [European Commission: AI Act Service Desk: Article 5](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5)
- [European Commission: AI Act Service Desk: Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50)
- [European Commission: Commission publishes Code of Practice on marking and labelling AI-generated content](https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content)
- [Google: Crawling infrastructure: Overview of the Google-Extended token](https://developers.google.com/crawling/docs/google-extended)
- [Google: Search Console Help: Search generative AI control](https://support.google.com/webmasters/answer/16908024)
- [Google Search Central: Control how your content is used for generative AI at Google](https://developers.google.com/search/docs/fundamentals/gen-ai-controls)
- [Google Search Central: Google's guide to optimizing for generative AI features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Google Search Central: Google's Guide to Optimizing for Generative AI Features on Google Search](https://developers.google.com/search/docs/appearance/ai-features)
- [Google Search Central Blog: Supporting a shared AI training control for websites](https://developers.google.com/search/blog/2026/10/ai-training-control)
- [IETF: AI Preferences (aipref) working group documents](https://datatracker.ietf.org/wg/aipref/documents/)
- [IETF: draft-ietf-aipref-attach: Associating AI Usage Preferences with Content in HTTP](https://datatracker.ietf.org/doc/draft-ietf-aipref-attach/)
- [IETF: Web Bot Auth (webbotauth)](https://datatracker.ietf.org/wg/webbotauth/about/)
- [Kevin Kelley, individual Internet-Draft on the IETF Datatracker: draft-kelley-aipref-training-preference-signal-00: Machine-Readable Training Preference Signal](https://datatracker.ietf.org/doc/html/draft-kelley-aipref-training-preference-signal-00)
- [llms-txt: The /llms.txt file](https://llmstxt.org/)
- [Meta: Meta Web Crawlers](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers)
- [Microsoft Bing: Your content, your choice: clearer preferences for training and grounding](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/)
- [Model Context Protocol: SEP-2127: MCP Server Cards](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/seps/2127-mcp-server-cards.md)
- [NLWeb: Reference implementation](https://github.com/nlweb-ai/NLWeb)
- [OpenAI: Making it easier for websites to express AI training preferences](https://openai.com/index/helping-websites-express-ai-training-preferences/)
- [OpenAI: Overview of OpenAI crawlers](https://developers.openai.com/api/docs/bots)
- [OWASP: Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- [Perplexity: Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers)
- [RSL Collective: RSL: Really Simple Licensing](https://rslstandard.org/)
- [Universal Commerce Protocol (UCP)](https://ucp.dev/)
- [W3C TDM Reservation Protocol Community Group: TDM Reservation Protocol (TDMRep)](https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240510/)
- [Wildcard: agents.json](https://github.com/wild-card-ai/agents-json)

**Marketing & distribution**

- [eCFR: 47 CFR 64.1200: Delivery restrictions](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-B/part-64/subpart-L/section-64.1200)
- [Federal Trade Commission: CAN-SPAM Act: A Compliance Guide for Business](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
- [Federal Trade Commission: The Consumer Reviews and Testimonials Rule: Questions and Answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers)
- [Information Commissioner's Office: Guidance on direct marketing using electronic mail: What else do we need to consider?](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-direct-marketing-using-electronic-mail/what-else-do-we-need-to-consider)
- [Innovation, Science and Economic Development Canada: Canada's anti-spam legislation: Getting consent to send email](https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en/getting-consent-send-email)
- [legislation.gov.uk: The Privacy and Electronic Communications (EC Directive) Regulations 2003, regulation 22](https://www.legislation.gov.uk/uksi/2003/2426/regulation/22)
- [Mastodon: Highlighting journalism on Mastodon](https://blog.joinmastodon.org/2024/07/highlighting-journalism-on-mastodon/)
- [Mastodon: Setting up your profile](https://docs.joinmastodon.org/user/profile/)
- [Meta for Developers: Images in Link Shares](https://developers.facebook.com/documentation/sharing/webmasters/images/)
- [Office of the Law Revision Counsel: 15 U.S.C. 7704, Other protections for users of commercial electronic mail](https://uscode.house.gov/us/usc/119-136/t15/s7704/)
- [Open Graph protocol: The Open Graph protocol](https://ogp.me/)
- [X Developer Platform: Cards markup (archived January 5, 2024)](https://web.archive.org/web/20240105082236/https://developer.twitter.com/en/docs/twitter-for-websites/cards/overview/markup)
- [X Developer Platform: Summary card with large image (archived December 17, 2023)](https://web.archive.org/web/20231217021401/https://developer.twitter.com/en/docs/twitter-for-websites/cards/overview/summary-card-with-large-image)

**Forms & transactional email**

- [Google: Gmail Help: Email sender guidelines](https://support.google.com/mail/answer/81126)
- [IETF: RFC 7505: A "Null MX" No Service Resource Record for Domains That Accept No Mail](https://www.rfc-editor.org/rfc/rfc7505.html)
- [IETF: RFC 8461: SMTP MTA Strict Transport Security (MTA-STS)](https://www.rfc-editor.org/rfc/rfc8461.html)
- [IETF: RFC 9989: Domain-Based Message Authentication, Reporting, and Conformance (DMARC)](https://www.rfc-editor.org/rfc/rfc9989.html)
- [Microsoft: Strengthening Email Ecosystem: Outlook's New Requirements for High-Volume Senders](https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730)
- [web.dev: Learn Forms: Styling form controls](https://web.dev/learn/forms/styling-form-controls)
- [WebKit: WKWebViewIOS.mm (source)](https://github.com/WebKit/WebKit/blob/main/Source/WebKit/UIProcess/API/ios/WKWebViewIOS.mm)
- [Yahoo: Sender Hub: Sender Best Practices](https://senders.yahooinc.com/best-practices/)

**Analytics & measurement**

- [Cloudflare: Web Analytics](https://www.cloudflare.com/web-analytics/)
- [Fathom Analytics: Our data journey](https://usefathom.com/data)
- [GoatCounter: Open source web analytics](https://www.goatcounter.com/)
- [Google: Privacy Sandbox: Update on plans for Privacy Sandbox technologies](https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies)
- [Plausible Analytics: Plausible: GDPR, CCPA and cookie law compliant web analytics (the vendor's own description)](https://plausible.io/data-policy)
- [Umami: FAQ](https://umami.is/docs/faq)

**Quality assurance & testing**

- [Chrome for Developers: Issues: Find and fix problems](https://developer.chrome.com/docs/devtools/issues)
- [Chrome for Developers: Lighthouse overview](https://developer.chrome.com/docs/lighthouse/overview)
- [Chrome for Developers: Performance panel: Analyze your website's performance](https://developer.chrome.com/docs/devtools/performance/overview)
- [Deque: axe DevTools for Web](https://docs.deque.com/devtools-for-web/4/en/welcome-axe-devtools)
- [Deque: axe-core Release 4.14.1](https://github.com/dequelabs/axe-core/releases/tag/v4.14.1)
- [Deque: axe-core Rule Descriptions at v4.14.1](https://github.com/dequelabs/axe-core/blob/v4.14.1/doc/rule-descriptions.md)
- [Lighthouse: Audit titles, en-US.json at v13.8.0 (source)](https://github.com/GoogleChrome/lighthouse/blob/v13.8.0/shared/localization/locales/en-US.json)
- [Lighthouse: default-config.js at v13.8.0 (source)](https://github.com/GoogleChrome/lighthouse/blob/v13.8.0/core/config/default-config.js)
- [Lighthouse: Release v13.8.0](https://github.com/GoogleChrome/lighthouse/releases/tag/v13.8.0)
- [Schema.org: Schema Markup Validator](https://validator.schema.org/)
- [W3C: About the Nu Html Checker](https://validator.w3.org/nu/about.html)
- [WebAIM: WAVE API documentation](https://wave.webaim.org/api/docs?format=html)
- [WebAIM: WAVE Help](https://wave.webaim.org/help)
- [WebAIM: WAVE items mapped to WCAG](https://docs.google.com/spreadsheets/d/1oSyK4QiyHf1zx-xrc4P9M7efYVv0vohNxVWjeHan8Iw/edit)

**Conditional features**

- [Android Developers: Configure website associations (Digital Asset Links)](https://developer.android.com/training/app-links/configure-assetlinks)
- [Apple: App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Apple: Offering account deletion in your app](https://developer.apple.com/support/offering-account-deletion-in-your-app/)
- [Apple: Preparing merchant domains for verification](https://developer.apple.com/documentation/applepaywebmerchantregistrationapi/preparing-merchant-domains-for-verification)
- [Apple: Supporting associated domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains)
- [Apple: TN3103: Apple Pay on the Web troubleshooting guide](https://developer.apple.com/documentation/technotes/tn3103-apple-pay-on-the-web-troubleshooting-guide)
- [Civil Resolution Tribunal (British Columbia): Moffatt v. Air Canada, 2024 BCCRT 149](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do)
- [Coalition for Better Ads: The Initial Better Ads Standards](https://www.betterads.org/standards/)
- [CTIA: Messaging Principles and Best Practices (May 2023)](https://api.ctia.org/wp-content/uploads/2023/05/230523-CTIA-Messaging-Principles-and-Best-Practices-FINAL.pdf)
- [CTIA: Short Code Monitoring Program Handbook, version 1.9](https://api.ctia.org/wp-content/uploads/2024/01/CTIA-Short-Code-Monitoring-Handbook-v1.9-FINAL.pdf)
- [Electron: Security](https://www.electronjs.org/docs/latest/tutorial/security)
- [Federal Trade Commission: Complying With the Take It Down Act](https://www.ftc.gov/business-guidance/resources/complying-take-it-down-act)
- [Federal Trade Commission: Informing Businesses about the INFORM Consumers Act](https://www.ftc.gov/business-guidance/resources/informing-businesses-about-inform-consumers-act)
- [Google: AdMob Help: Google consent management requirements for serving ads in the EEA, the UK and Switzerland (for CMPs)](https://support.google.com/admob/answer/13554020)
- [Google: Verify Requests from Google Crawlers and Fetchers](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests)
- [Google Play Console Help: Provide information for Google Play's Data safety section](https://support.google.com/googleplay/android-developer/answer/10787469)
- [Google Play Console Help: Understanding Google Play's app account deletion requirements](https://support.google.com/googleplay/android-developer/answer/13327111)
- [Google Search Central: Subscription and Paywalled Content Markup](https://developers.google.com/search/docs/appearance/structured-data/paywalled-content)
- [IAB Tech Lab: ads.txt and app-ads.txt](https://iabtechlab.com/ads-txt/)
- [IETF: RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html)
- [Information Commissioner's Office: Age appropriate design code: services covered by this code](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/services-covered-by-this-code/)
- [IPFS Docs: IPFS Gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/)
- [OWASP Gen AI Security Project: Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [PCI Security Standards Council: FAQ 1291](https://www.pcisecuritystandards.org/faqs/1291/)
- [PCI Security Standards Council: FAQ 1588: SAQ A eligibility criteria for script attacks](https://www.pcisecuritystandards.org/faqs/1588/)
- [PCI Security Standards Council: Important Updates Announced for Merchants Validating to Self-Assessment Questionnaire A](https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a)
- [Stripe: How do I prevent card testing attacks?](https://support.stripe.com/questions/how-do-i-prevent-card-testing-attacks)
- [Tor Project: Onion-Location](https://community.torproject.org/onion-services/advanced/onion-location/)
- [W3C: Content Security Policy Level 3](https://www.w3.org/TR/CSP3/)
- [WebKit: Web Push for Web Apps on iOS and iPadOS](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)
- [WebKit: WebKit Features in Safari 26.0](https://webkit.org/blog/17333/)

**Primer**

- [MDN: Glossary: Origin](https://developer.mozilla.org/en-US/docs/Glossary/Origin)
- [MDN: Glossary: Site](https://developer.mozilla.org/en-US/docs/Glossary/Site)
- [MDN: How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works)
- [MDN: Media types (MIME types)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/MIME_types)
