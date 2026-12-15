# Subscriptions, memberships and paywalls

Applies when: `subscriptions`

What is sold on a recurring basis, how it renews and who may read what is paid for.

## Checks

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

## Related

- [Payments](payments.md) for the charge itself
- [AI-002](../ai-agents.md#ai-002) holds the AI-crawler policy, and [SEO-016](../search-marketing.md#seo-016) the `isAccessibleForFree` markup
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#subscriptions-memberships-and-paywalls)
