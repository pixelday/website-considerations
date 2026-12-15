# Site search

Applies when: `site-search`

The site's own search: the engine, the index and the queries.

## Checks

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

## Related

- [SEO-003](../search-marketing.md#seo-003) keeps result pages `noindex` and crawlable
- [CMS-011](../content-design.md#cms-011) carries unpublishing through to the site-search index
- [UX-002](../content-design.md#ux-002) holds that a query that is not sensitive and is worth sharing lives in the URL
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#site-search)
