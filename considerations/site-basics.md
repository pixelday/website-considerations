# Site basics

The pages, root files, icons and `<head>` elements that a site ships. A path given for a page is an example: the check is that the page exists and is linked, whatever its address.

## Pages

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

- <a id="page-005"></a>**PAGE-005** A terms page, such as `/terms`, linked from the footer. A site that signs people up for marketing texts needs one too ([NTFY-006](features/notifications.md#ntfy-006))
  - Required when `shop` or `payments` or `accounts` or `ugc`. Recommended otherwise
  - Verify (live): the footer link

- <a id="page-006"></a>**PAGE-006** A public accessibility statement, linked from the footer of every page: standard + level, known issues, feedback contact, date. At its smallest it is a section headed "Accessibility statement" on the terms page, or on the Privacy Policy where the site has no terms page. A public body follows the model statement its regime sets
  - Required when `public-sector` and (`eu` or `uk`), [EU Web Accessibility Directive, UK public sector regulations](../reference/regulations.md#eu-web-accessibility-directive-uk-public-sector-regulations). Recommended otherwise
  - Verify (live): the footer link, and the statement against the four items or, for a public body, against its regime's model statement

- <a id="page-012"></a>**PAGE-012** The accessibility statement has a page of its own, such as `/accessibility`, with more detail: how and when conformance was assessed, workarounds and planned fixes for known issues, alternative formats and a dated history of changes
  - Recommended
  - Verify (live): the page, the footer link to it and the date of its latest entry

- <a id="page-013"></a>**PAGE-013** Where the European Accessibility Act covers the service, the terms or an equivalent document say how the service meets the accessibility requirements (the Annex V service information): a description of the service and how it operates, and how it meets the requirements of Annex I, in an accessible format
  - Required when `eu`, [European Accessibility Act](../reference/regulations.md#european-accessibility-act)
  - Verify (live): the terms, and their accessibility information against those elements

- <a id="page-007"></a>**PAGE-007** HTML sitemap page linking every indexable page, where the site is small enough for one page to hold them
  - Recommended
  - Verify (live): a link checker run from the sitemap page

- <a id="page-008"></a>**PAGE-008** The site has a contact page and an about page
  - Recommended
  - Verify (live): both pages answer and are linked from the navigation or footer. Phone numbers carry the international prefix and a `tel:` link, and email addresses are text with a `mailto:` link

- <a id="page-009"></a>**PAGE-009** Provider identification, reachable from every page: name, postal address and email, plus the company register and VAT numbers where the provider has them. In Germany and Austria the details usually sit on a page of their own, the imprint (Impressum). Switzerland accepts them on the contact page
  - Required when `commercial` and (`eu` or `uk` or `ch`), the provider identification laws listed in [Regulations and standards](../reference/regulations.md)
  - Verify (live): the link on every page, and the page against the fields the law of each market lists

- <a id="page-014"></a>**PAGE-014** A site that is not `commercial` still names its provider, reachable from every page, where German or Austrian law applies to it. Germany: name and address, and for a legal person its representative's, unless the site serves only personal or family purposes. Austria: the media owner's name, its business purpose where it has one and its residence or seat. A site whose content goes beyond the owner's own presentation and can shape public opinion gives more
  - Required when `eu`, Medienstaatsvertrag § 18 (Germany) and MedienG § 25 (Austria), listed in [Regulations and standards](../reference/regulations.md)
  - Verify (live): the link on every page, and the page against the fields of each law

- <a id="page-010"></a>**PAGE-010** A cookie policy lists the cookies the site sets
  - Required when `trackers`
  - Verify (live): the page, and its list against the cookies the site sets

- <a id="page-011"></a>**PAGE-011** Removed pages answer `410`, server errors `500` and maintenance `503` with `Retry-After`, each with a page of its own
  - Recommended when `dynamic`
  - Verify (live): a removed URL, a forced error and maintenance mode, each with its status and page

## Root and `/.well-known/` files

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

## Icons and manifest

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

## Every page's `<head>`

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

## Related

- [SEC-023](security.md#sec-023) holds `/.well-known/security.txt`
- [PAY-012](features/payments.md#pay-012) holds `/.well-known/apple-developer-merchantid-domain-association`, for Apple Pay on the web
- [Search and marketing](search-marketing.md) for share tags and structured data
- Evidence for these checks: [Evidence: topic modules, part 2](../reference/evidence-topics-2.md#site-basics)
