# Advertising and sponsorship

Applies when: `ads`

Ads the site carries, sponsored or affiliate content and paid links.

## Checks

- <a id="ads-001"></a>**ADS-001** Ads and sponsored or affiliate content are labeled
  - Required
  - Verify (live): each ad slot and each sponsored or affiliate page

- <a id="ads-002"></a>**ADS-002** [`rel="sponsored"`](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) on paid links
  - Recommended
  - Verify (source): the markup of the paid links

- <a id="ads-003"></a>**ADS-003** US state opt-outs are honored in ad requests: the opt-out is passed to ad partners, for example in an IAB GPP string
  - Required when `us`, the state privacy laws listed in [Regulations and standards](../../reference/regulations.md)
  - Verify (runtime): the opt-out string in the ad requests of a visit that has opted out

- <a id="ads-004"></a>**ADS-004** An online platform shows no ads based on profiling to a person it knows with reasonable certainty to be a minor, and none based on profiling with special categories of personal data. A platform run by a micro or small enterprise is exempt from both (Article 19)
  - Required when `eu`, [EU Digital Services Act](../../reference/regulations.md#eu-digital-services-act)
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

## Related

- [FILE-013](../site-basics.md#file-013) holds `ads.txt` for programmatic ads
- [PRIV-015](../privacy-legal.md#priv-015) holds the Google-certified consent platform (IAB TCF) where AdSense, Ad Manager or AdMob serves personalized ads in the EEA, UK and Switzerland
- [PRIV-018](../privacy-legal.md#priv-018) honors the GPC signal itself, and [KIDS-003](children.md#kids-003) keeps profiling and targeted ads away from children
- [PERF-004](../client-performance.md#perf-004) and [SUST-001](../client-performance.md#sust-001) hold the budgets
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#advertising-and-sponsorship)
