# Search and marketing

How search engines find and show the site, how it describes itself to them and how it reaches people. A fully private site drops the search, structured data and share tag checks. The marketing and share tag checks apply to any public site that promotes itself, indexed or not.

## Principles

- Pages answer the questions people search for, in original words, by authors who know the subject
- Views use no tricks that search engines penalize

## Indexing and crawling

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

## Structured data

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

## Business listings

- <a id="seo-017"></a>**SEO-017** Where the site represents a business, its off-site listings (map and search profiles, directories, review sites) give the same name, address, phone, hours and URL as the site and its structured data
  - Recommended when `business`
  - Verify (live): each listing beside the site's contact page

- <a id="seo-018"></a>**SEO-018** Listings are claimed with logins the organization owns, kept in the third-party inventory and rechecked when a detail changes. Map and search profiles are claimed, or updated to the live URL (e.g. Google Business Profile, Apple Business, Bing Places)
  - Required when `business`
  - Verify (records, live): the account that owns each listing, the listings in the inventory and the address each profile shows

- <a id="seo-019"></a>**SEO-019** Entries nobody created (map data, data brokers, scraped directories) are checked for accuracy
  - Recommended when `business`
  - Verify (live): a search for the business name and address, and the entries it turns up

## Marketing and distribution

- <a id="mkt-001"></a>**MKT-001** Positioning, audiences and the one action each key page asks for are written down and tied to the goals in [Project](project.md)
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

- <a id="mkt-007"></a>**MKT-007** Marketing messages follow the law where recipients are (CAN-SPAM, CASL, PECR and ePrivacy, TCPA) and the bulk-sender rules of [DNS-011](infrastructure.md#dns-011)
  - Required, the marketing laws listed in [Regulations and standards](../reference/regulations.md)
  - Verify (records, live): the consent basis of each list, and a received message with its sender identity, a working unsubscribe and the address each law asks for: a postal address in the US and Canada, a valid opt-out address in the UK. Under CAN-SPAM, the unsubscribe asks for no fee, nothing beyond the address and opt-out preferences and no step beyond a reply or one page

- <a id="app-021"></a>**APP-021** Unsubscribe links in marketing email keep working for as long as the law requires (at least 30 days after sending under [CAN-SPAM](https://uscode.house.gov/us/usc/119-136/t15/s7704/))
  - Required, [CAN-SPAM](../reference/regulations.md#can-spam-us-casl-canada-pecr-and-eprivacy-marketing-rules-uk-eu-tcpa-us) (US) and the marketing laws listed in [Regulations and standards](../reference/regulations.md)
  - Verify (runtime): the unsubscribe link of a message sent 30 days earlier

- <a id="mkt-008"></a>**MKT-008** In the EU and UK, a tracking pixel in email needs the same consent as web trackers, and so does link tracking that stores or reads information on the device
  - Required when `eu` or `uk`, [ePrivacy Directive and UK PECR](../reference/regulations.md#eprivacy-directive-uk-pecr)
  - Verify (records, live): the tracking settings of the email tool, and the links and pixels of a received message

- <a id="mkt-009"></a>**MKT-009** Reviews and testimonials are real and attributable. None are fake or generated to pass as a customer's. None are suppressed by threats, and the reviews shown are not presented as all of them when some are hidden. None are bought on condition of a favorable verdict
  - Required, [US FTC rule on fake reviews](../reference/regulations.md#uk-dmcc-act-2024-us-ftc-rules-rosca-and-state-auto-renewal-laws) and [EU unfair commercial practices rules](../reference/regulations.md#eu-consumer-law-consumer-rights-directive-as-amended-omnibus-directive-gpsr)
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

## Share tags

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

## Related

- [HEAD-004](site-basics.md#head-004), [HEAD-005](site-basics.md#head-005) and [HEAD-006](site-basics.md#head-006) hold the title, meta description and canonical of every page, and [HEAD-012](site-basics.md#head-012) the single `<h1>`
- [A11Y-015](accessibility.md#a11y-015) holds landmarks and logical headings
- [FILE-001](site-basics.md#file-001) and [FILE-002](site-basics.md#file-002) hold `robots.txt` and `sitemap.xml`, and [FILE-006](site-basics.md#file-006) holds feeds
- [AI and agents](ai-agents.md) holds the AI-crawler policy
- Evidence for these checks: [Evidence: topic modules, part 2](../reference/evidence-topics-2.md#search-and-marketing)
