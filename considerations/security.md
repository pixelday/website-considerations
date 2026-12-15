# Security

The security of the site, its accounts and its build pipeline. It also holds the headers every response carries. Checks for custom server code and stored data are in [Application and data](application-data.md).

## Principles

- The architecture minimizes attack surface (e.g. SSG)
- Forms are protected from abuse without punishing humans (see [Forms and email](forms-email.md))

## Site and accounts

- <a id="sec-001"></a>**SEC-001** A brief threat model (assets, likely attackers, abuse cases) sets how deep the controls below go
  - Recommended
  - Verify (records): the written threat model

- <a id="sec-002"></a>**SEC-002** Sensitive data is protected in transit and at rest
  - Required
  - Verify (live, records): TLS on every endpoint that carries it, and the encryption setting of each store that holds it

- <a id="sec-003"></a>**SEC-003** HTTPS everywhere (TLS 1.2 minimum, 1.3 preferred) with automated certificate renewal
  - Required
  - Verify (live, records): a TLS scan of each production hostname (apex and www included where used), and the renewal setting at the host or certificate authority

- <a id="sec-004"></a>**SEC-004** Third-party code is minimized, pinned, audited and integrity-checked: Subresource Integrity (`integrity` + `crossorigin`) on third-party scripts and styles served at a pinned version. A script that its vendor changes in place cannot carry a fixed hash, because the browser refuses a file that does not match it: its origin is allowed in the CSP and the script is inventoried ([PAY-003](features/payments.md#pay-003) on a payment page). The baseline CSP ([HDR-001](#hdr-001)) allows no script or style from another origin. Self-host where possible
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

- <a id="sec-025"></a>**SEC-025** Untrusted data (form input, URL parameters, API responses, content from editors) is encoded for the context it lands in: HTML text, an attribute, a URL, JavaScript or JSON. Automatic escaping in templates and frameworks stays on, and each place that inserts raw HTML takes only sanitized content ([CONT-014](content-design.md#cont-014))
  - Required, [OWASP ASVS 5.0.0 (1.2.1 to 1.2.3, 1.3.1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md)
  - Verify (source, runtime): the code that bypasses escaping (`innerHTML`, `dangerouslySetInnerHTML`, raw template output), and test strings with markup and quotes in each field and parameter that is shown back

## Endpoints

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

## Build pipeline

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

## Vulnerabilities

- <a id="sec-022"></a>**SEC-022** Security advisories have a named owner and fix deadlines set by severity, exposure and known exploitation. Urgent fixes or mitigations skip the update cycle and the dependency cooldown, and the fix is confirmed on the deployed site
  - Required
  - Verify (records): the owner, the written deadlines and the last urgent fix, confirmed on the live site

- <a id="sec-023"></a>**SEC-023** Vulnerabilities can be reported: `/.well-known/security.txt` carries the required `Contact:` and `Expires:` fields, with `Expires:` less than a year ahead recommended, plus `Canonical:` and `Preferred-Languages:`. The file is renewed before it expires
  - Recommended
  - Verify (live): `/.well-known/security.txt` answers, and its `Expires` date is ahead

## Response headers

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

## Related

- [FORM-006](forms-email.md#form-006) and [FORM-007](forms-email.md#form-007) hold spam protection on forms and the other route for a person it wrongly blocks
- [URL-005](infrastructure.md#url-005) holds platform hostnames that duplicate the custom domain
- [OPS-005](launch-operate.md#ops-005) routes security reports to someone who acts on them, and [OPS-007](launch-operate.md#ops-007) holds the incident plan
- [LNCH-023](launch-operate.md#lnch-023) confirms on launch day that `/.git/HEAD`, `/.env` and backup files answer `404`
- [Application and data](application-data.md) holds the checks for custom server code and stored data
- Evidence for these checks: [Evidence: topic modules, part 1](../reference/evidence-topics-1.md#security)
