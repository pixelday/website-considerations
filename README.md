# Website considerations

This is a general reference for planning, building and auditing websites on any tech stack. The [scoping questions](getting-started.md#scoping-questions) determine what applies. Add project-specific considerations and turn applicable items into acceptance criteria. No finite checklist covers every project. Laws, standards, browser support and service policies change. Verify applicable versions and deadlines against authoritative sources at project start and before release, recording the source and review date.

**Notice**: This reference is general information, published free and as is under the [MIT License](LICENSE). It is not legal, security, accessibility or compliance advice, and it does not replace a qualified professional where you operate.

This reference is drafted and maintained with AI assistance. Its maintainer approves every change before it is published. Its dated and legal claims were checked against primary sources when this edition was made, and they cite those sources.

Edition `2026-12`. [website-considerations.md](website-considerations.md) holds everything but the evidence pages in one file.

**[Getting started](getting-started.md)** explains how the reference works, asks the scoping questions and defines the tags their answers set. Read it first.

## Considerations

Each module lists checks, each with an identifier, a mark and a way to verify it. Many open with principles.

- [Project](considerations/project.md): development process, function, ethics
- [Content and design](considerations/content-design.md): content, content management, usability, aesthetics, brand
- [Accessibility](considerations/accessibility.md): accessibility and its checks
- [Internationalization and localization](considerations/i18n.md): languages, regions, formats
- [Client and performance](considerations/client-performance.md): client agnosticism and resilience, Core Web Vitals targets, build optimizations, images and fonts, sustainability
- [Security](considerations/security.md): site, accounts, endpoints, build pipeline, response headers
- [Privacy and legal](considerations/privacy-legal.md): privacy and data protection, consent, legal and compliance
- [Infrastructure](considerations/infrastructure.md): domain, hosting, deploys, caching, redirects and URL policy, DNS and email authentication
- [Application and data](considerations/application-data.md): custom server code and stored data
- [Site basics](considerations/site-basics.md): pages, root files, icons and manifest, the page head
- [Search and marketing](considerations/search-marketing.md): search, structured data, share tags, marketing and distribution
- [AI and agents](considerations/ai-agents.md): AI as reader, visitor, content producer, feature and builder
- [Forms and email](considerations/forms-email.md): forms, form notifications, transactional and automated email
- [Third parties and analytics](considerations/third-parties-analytics.md): third-party services, embeds, analytics
- [Testing](considerations/testing.md): core tasks, quality assurance, maintainability
- [Launch and operations](considerations/launch-operate.md): pre-launch, launch day and post-launch checks, monitoring, recurring maintenance, governance, handover

### Feature modules

Load a feature module when the site has that feature.

- [User accounts](considerations/features/accounts.md): sign-in, passwords, passkeys, recovery
- [Gated areas and portals](considerations/features/gated-areas.md): member, customer, partner or staff areas
- [E-commerce](considerations/features/ecommerce.md): prices, checkout, orders, consumer law
- [Payments](considerations/features/payments.md): card data, money, processors
- [Subscriptions, memberships and paywalls](considerations/features/subscriptions.md): renewal, entitlement, metering
- [Bookings and events](considerations/features/bookings.md): availability, time zones, confirmations
- [Notifications](considerations/features/notifications.md): web push, SMS, in-app
- [User-generated content](considerations/features/user-content.md): terms, moderation, removal duties
- [Site search](considerations/features/site-search.md): engines, indexes, queries
- [AI features](considerations/features/ai-features.md): disclosure, defenses, evaluation
- [Children as audience](considerations/features/children.md): consent, design codes
- [Advertising and sponsorship](considerations/features/advertising.md): labels, consent, ad quality
- [Native apps or sibling properties](considerations/features/native-apps.md): deep links, shared accounts and tokens
- [Web views and app shells](considerations/features/web-views.md): bundled engines, bridges, stores
- [Real-time graphics, 3D and XR](considerations/features/graphics-xr.md): fallbacks, accessibility, device limits
- [Large models or on-device AI](considerations/features/on-device-models.md): loading, licenses, workers
- [Decentralized or onion publishing](considerations/features/decentralized.md): gateways, pinning, onion services
- [Domain or origin change](considerations/features/domain-change.md): what does not follow a move
- [Public or partner API](considerations/features/public-api.md): descriptions, keys, limits, versions

## Checklists

- [Baseline profile](checklists/baseline.md): the floor for any public site, and what is strongly recommended beyond it
- [Profiles](checklists/profiles.md): the checks to take first for common kinds of site
- [Automated tools pass](checklists/automated-tools.md): an acceptance bar that makes the checks five free tools test Required for a project that chooses it

## Guides

- [What is a website?](guides/what-is-a-website.md): the definition unpacked, and a brief to write before scoping
- [Worked examples](guides/worked-examples.md): three projects scoped from start to finish
- [Editor's notes](guides/editors-notes.md): opinion, marked as such, on delight, connection, Easter eggs and universal design

## Reference

- [Regulations and standards](reference/regulations.md): what each regime asks of a site, dated, with the checks that carry it
- [Radar and skipped](reference/radar.md): standards still forming, and advice this reference leaves out on purpose
- [Glossary](reference/glossary.md): short meanings for the terms and short names used here
- [Sources](reference/sources.md): the bibliography
- Evidence: the sources that back each check, beyond the links in the checks themselves, for the [topic modules, part 1](reference/evidence-topics-1.md), [part 2](reference/evidence-topics-2.md) and the [feature modules](reference/evidence-features.md)
- [Index of checks](reference/index.md): every identifier, by family, by tag and by module
- [Contributing](CONTRIBUTING.md): house style and how to propose a change
- [Changelog](CHANGELOG.md): what changed in each edition
