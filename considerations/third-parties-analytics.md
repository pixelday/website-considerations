# Third parties and analytics

Scripts, fonts, embeds and services that come from someone else. How the site measures itself.

## Third-party services and embeds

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

## Analytics and measurement

- <a id="anlt-001"></a>**ANLT-001** KPIs and a measurement plan are tied to the goals in [Project](project.md)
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

## Related

- [PRIV-006](privacy-legal.md#priv-006) keeps host and CDN features that inject scripts or cookies off unless a recorded decision enables them
- [PRIV-019](privacy-legal.md#priv-019) assesses third-party fonts and embeds for storage, tracking and transfers, and [MKT-016](search-marketing.md#mkt-016) keeps trackers out of social embeds and share buttons
- [A11Y-006](accessibility.md#a11y-006) and [A11Y-008](accessibility.md#a11y-008) hold third-party components to the accessibility target
- [CLNT-006](client-performance.md#clnt-006) covers what happens when a third party fails, and [SEC-004](security.md#sec-004) covers third-party code
- [PERF-001](client-performance.md#perf-001) sets the Core Web Vitals targets that [ANLT-007](#anlt-007) measures
- Evidence for these checks: [Evidence: topic modules, part 2](../reference/evidence-topics-2.md#third-parties-and-analytics)
