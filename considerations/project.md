# Project

How the work is set up, what the site is for and whom it could harm. Most of these checks are verified from records: briefs, decisions and plans.

## Principles

- Tools and practices are chosen for a recorded need (users, risk, browser support, maintenance) and follow current standards and official documentation. Novelty alone does not justify a tool
- The work loops: set up architecture (web hosting, build system, frameworks), write text and produce media, design then build page elements, enter data and content, test, deploy, analyze usage data for effectiveness, repeat
- The site achieves its goals ([PROJ-010](#proj-010)), measured against the KPIs in [Third parties and analytics](third-parties-analytics.md)
- Universal first: one experience serves every visitor, and inclusive layers adapt it where the audience calls for them ([PROJ-015](#proj-015))

## Development process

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
| URL structure | Every link, bookmark and search listing points at the old addresses, and each change needs a redirect, kept for good by this reference's rule | [URL-002](infrastructure.md#url-002), [URL-003](infrastructure.md#url-003), [URL-004](infrastructure.md#url-004) |
| Rendering model | It shapes the code, the hosting and the caching of every route | [APP-001](application-data.md#app-001), [INFRA-005](infrastructure.md#infra-005) |
| Content model and CMS | Content may have to be mapped field by field, and editors retrained | [CMS-001](content-design.md#cms-001), [CMS-002](content-design.md#cms-002), [CMS-009](content-design.md#cms-009) |
| Identity provider | Accounts and passwords can be tied to it, and passkeys to the domain it signs people in on | [ACCT-001](features/accounts.md#acct-001), [GATE-001](features/gated-areas.md#gate-001) |
| Hosting region and data residency | Moving personal data across borders can bring transfer or residency rules as well as engineering | [INFRA-005](infrastructure.md#infra-005), [APP-006](application-data.md#app-006), [PRIV-026](privacy-legal.md#priv-026) |
| Locale URL strategy | The addresses of every locale and the links between them depend on it | [I18N-011](i18n.md#i18n-011), [HEAD-009](site-basics.md#head-009) |
| Accessibility target | It sets the acceptance criteria of every component and the terms of every vendor contract | [A11Y-001](accessibility.md#a11y-001), [A11Y-008](accessibility.md#a11y-008) |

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

## Function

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

- <a id="proj-013"></a>**PROJ-013** The revenue model is a decision (none, direct sales, subscriptions, bookings, lead generation, ads, affiliate links, sponsorship, membership, donations, paywall). Each brings obligations (see the [Conditional features](../getting-started.md#conditional-features) table)
  - Recommended
  - Verify (records): the decision, and the feature modules it brings

- <a id="proj-014"></a>**PROJ-014** The site's role among the organization's other properties (apps, other sites, marketplaces, social profiles) is named, with one source of truth for shared content, accounts, legal documents and design tokens
  - Recommended
  - Verify (records): the list of properties, and the source of truth named for each shared thing

## Ethics

- <a id="eth-001"></a>**ETH-001** **Social responsibility**: People this work could affect negatively are identified, along with how that impact is assessed ([W3C Ethical Web Principles](https://www.w3.org/TR/ethical-web-principles/))
  - Recommended
  - Verify (records): the people identified and the assessment

- <a id="eth-002"></a>**ETH-002** **Diversity and inclusion**: The needs of a diverse range of people are considered, and anyone who might be excluded from the benefits of this work is identified (see [Accessibility](accessibility.md))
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

- <a id="eth-007"></a>**ETH-007** **AI and provenance**: AI-generated content and model assistance are disclosed where a visitor would otherwise assume a person made it, or where the law asks ([REG-013](../reference/regulations.md#reg-013)). An AI feature always says it is one ([AIF-001](features/ai-features.md#aif-001))
  - Recommended
  - Verify (live, records): the disclosure beside AI-generated content and beside each AI feature, and the note of where model assistance was used

## Related

- [Privacy and legal](privacy-legal.md) and the sustainability checks in [Client and performance](client-performance.md)
- [CLNT-002](client-performance.md#clnt-002) holds the browser support policy
- [TASK-001](testing.md#task-001) gives each top task an entry point, an expected result and a proof
- [ANLT-001](third-parties-analytics.md#anlt-001) ties the KPIs and the measurement plan to these goals
- [REG-013](../reference/regulations.md#reg-013) holds the EU duty to label deepfakes and AI-generated text on matters of public interest, beside [ETH-007](#eth-007)
- Editor's notes (opinion): [Connection](../guides/editors-notes.md#connection) and [Universal and inclusive](../guides/editors-notes.md#universal-and-inclusive)
- Evidence for these checks: [Evidence: topic modules, part 1](../reference/evidence-topics-1.md#project)
