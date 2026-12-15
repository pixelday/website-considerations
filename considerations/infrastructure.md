# Infrastructure

The domain, the hosting, deploys, caching, redirects and DNS. The values are baselines for a static site: test them on your own systems first.

## Principles

- A CDN serves the site where visitors are spread across regions or traffic can spike

## Domain and hosting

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

## Environments and deploys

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

## Caching and cache busting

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

## Redirects and URL policy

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

## DNS and email authentication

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

- <a id="dns-012"></a>**DNS-012** A domain that receives mail publishes MTA-STS (its record and the policy file of [FILE-011](site-basics.md#file-011)) and TLS-RPT. A domain that sends branded mail may publish BIMI
  - Recommended when `custom-domain` and (`mail-receive` or `mail-send`)
  - Verify (live): `dig TXT` on `_mta-sts` and `_smtp._tls`, the policy file, and `default._bimi`

- <a id="dns-013"></a>**DNS-013** Verification records and files (search consoles, mail, payment, apps, social) are inventoried, kept through redesigns and removed when stale
  - Recommended
  - Verify (records, live): the inventory against the zone and the root files

## Related

- Custom back-end services meet [Application and data](application-data.md)
- [SEC-003](security.md#sec-003) for HTTPS and certificate renewal, and [SEC-011](security.md#sec-011) for dangling DNS records
- [FILE-011](site-basics.md#file-011) holds the MTA-STS policy file
- Evidence for these checks: [Evidence: topic modules, part 2](../reference/evidence-topics-2.md#infrastructure)
