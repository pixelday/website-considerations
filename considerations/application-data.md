# Application and data

Applies when: `backend`

Custom server code (serverless functions included) and data kept in a store the owner sets up: a database, a storage bucket or a no-code back end, on managed services too. A hosted platform's own built-in store, such as a form service's inbox or a hosted shop platform's order records, does not bring this module. Audit against these checks and [OWASP ASVS 5.0](https://asvs.owasp.org/) (Level 2, which [ASVS says](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x03-What-is-the-ASVS.md) most applications should aim for), with the OWASP Top 10 and API Security Top 10 as awareness lists.

## Data and state

- <a id="app-001"></a>**APP-001** The rendering model (static, server-rendered, client-rendered or hybrid) is chosen per route and recorded
  - Recommended
  - Verify (records): the recorded model for each kind of route

- <a id="app-002"></a>**APP-002** Schema changes are versioned migrations, each reversible or with a tested way forward
  - Recommended
  - Verify (source): the migration files, and the last one run back or forward in a test environment

- <a id="app-003"></a>**APP-003** Business rules and allowed state changes are enforced on the server with database constraints and atomic operations. Concurrent requests cannot oversell stock, double-book a slot or silently overwrite another person's edit. Conflicting updates are tested as well as repeated submissions
  - Required
  - Verify (runtime): two conflicting requests sent at once, and the same request sent twice

- <a id="app-004"></a>**APP-004** Database backups have a stated recovery point and recovery time (RPO, RTO) and are stored apart from production under credentials production cannot use to delete them, and a restore is tested
  - Required
  - Verify (records): the stated RPO and RTO and the place the backups are kept. The delete permissions on the backup store, tried with production credentials. The date and duration of the last restore test

- <a id="app-005"></a>**APP-005** A restore reapplies the erasures, unsubscribes and revocations made since the backup, and the restored records are reconciled with outside systems (payments, entitlements)
  - Required
  - Verify (records): the restore procedure, and its last run with the erasure log reapplied

- <a id="app-006"></a>**APP-006** Data residency follows the jurisdictions in scope
  - Required
  - Verify (records): the region of each data store and backup, against the jurisdictions in scope

## Authorization and sessions

- <a id="app-007"></a>**APP-007** Authorization is checked on the server for every request and object, denying by default and failing closed when a check errors or times out
  - Required
  - Verify (runtime): a request for another account's object by its identifier, signed in as a second account

- <a id="app-008"></a>**APP-008** Authorization is enforced where data is read, not only in routing middleware or the interface, and on every path to the same data (API, export, bulk action, admin). Every server function or RPC handler that a client can call is an endpoint of its own and checks authorization itself, whatever page calls it
  - Required
  - Verify (runtime): the same object requested through each path without the right to it, and each server function called directly, signed out and as a second account

- <a id="app-009"></a>**APP-009** Sessions expire and can be revoked
  - Required
  - Verify (runtime): a session used after its lifetime, and after it is revoked from another device

- <a id="app-010"></a>**APP-010** On logout or account change, private client state and caches are cleared or isolated by account ([`Clear-Site-Data`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data) helps, and its `"cookies"` directive also clears cookies on every subdomain). Back navigation, other open tabs and offline views do not show one account's data to another
  - Required
  - Verify (runtime): sign out, then go back, look at a second tab and open the offline view

- <a id="app-011"></a>**APP-011** A hosted database, storage bucket or back-end service that browsers reach directly denies by default with row-level rules, tested as an anonymous visitor and as a second account
  - Required
  - Verify (runtime): each table and bucket queried with the public key, signed out and as a second account

- <a id="app-012"></a>**APP-012** Private files are served through signed, expiring URLs
  - Required
  - Verify (live): the address of a private file opened signed out, and again after its expiry

- <a id="app-013"></a>**APP-013** Service keys never reach the browser
  - Required
  - Verify (source, runtime): a search of the built files and of the network responses for each service key

- <a id="app-014"></a>**APP-014** Tenant data is isolated
  - Required
  - Verify (runtime): one tenant's records requested while signed in to another

- <a id="app-015"></a>**APP-015** In a multi-tenant application, rate limits and quotas are counted per tenant, tenant subdomains do not share cookies and each tenant can read a log of what its administrators did
  - Recommended
  - Verify (runtime, records): one tenant driven to its limit while a second is measured, the cookies set on one tenant's subdomain, and the audit log as a tenant administrator sees it

## Requests, links and URLs

- <a id="app-016"></a>**APP-016** APIs validate input and are rate limited
  - Required
  - Verify (live): a malformed request and a burst of requests to each endpoint

- <a id="app-043"></a>**APP-043** Database queries are parameterized or built by a library that parameterizes them, and operating system commands take their arguments separately, never as a string built from input
  - Required, [OWASP ASVS 5.0.0 (1.2.4, 1.2.5)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md)
  - Verify (source, runtime): each query and command call in the code, and input with quotes and shell characters sent to each endpoint

- <a id="app-017"></a>**APP-017** APIs are versioned and return consistent errors
  - Recommended
  - Verify (live): the version in each endpoint's address or headers, and the shape of two different errors

- <a id="app-018"></a>**APP-018** GET never triggers an action that changes state, logging aside: crawlers, prefetchers, link-preview bots and mail security scanners follow links
  - Required
  - Verify (live): `curl` on every link that deletes, confirms or signs out, with nothing changed afterward

- <a id="app-019"></a>**APP-019** Links in email that sign in, confirm, reset or unsubscribe open a page that acts on POST, and they are single-purpose. The one-click `List-Unsubscribe-Post` header ([DNS-011](infrastructure.md#dns-011)) is the exception: it receives the POST directly
  - Required
  - Verify (live): `curl` on a link from a test message, with nothing changed until the button on its page is pressed

- <a id="app-020"></a>**APP-020** Sign-in, confirmation and reset links expire, and an expired link or code offers a fresh one in the same flow
  - Required
  - Verify (runtime): each link used after its lifetime

- <a id="app-022"></a>**APP-022** URLs carry no personal data or long-lived tokens, since they reach logs, analytics, referrers and browser history
  - Required
  - Verify (records): the addresses in the access logs and in the analytics tool

- <a id="app-023"></a>**APP-023** Absolute URLs in emails, redirects and metadata are built from configuration, not from the request's `Host` header
  - Required
  - Verify (live): a request with a forged `Host` header, and the links in the response and in the email it triggers

- <a id="app-024"></a>**APP-024** Client address and host are read from forwarding headers only when a trusted proxy set them: a rate limit or allowlist keyed on a header the client can send is no limit
  - Required
  - Verify (live): requests that send their own `X-Forwarded-For`, counted against the rate limit

## Jobs, webhooks and connections

- <a id="app-025"></a>**APP-025** Background jobs and webhooks are idempotent and tolerate duplicate or out-of-order delivery. Retries use backoff and stop at a limit
  - Required
  - Verify (runtime, records): the same job or webhook delivered twice and out of order, and the retry log of a job that keeps failing

- <a id="app-026"></a>**APP-026** Incoming webhooks are verified by signature and timestamp, and event IDs are deduplicated, so a message cannot be replayed
  - Required
  - Verify (runtime): a webhook with a bad signature, a valid one replayed later and one delivered twice

- <a id="app-027"></a>**APP-027** Stalled or exhausted work reaches a named owner with a safe way to replay or reconcile it, and partial success across systems (a payment taken with no order recorded) is detected and repaired
  - Required
  - Verify (records): the alert for a stalled job, its owner and the last reconciliation

- <a id="app-028"></a>**APP-028** Persistent connections (WebSockets, server-sent events) check the session when they open and close when the session is revoked. They check the `Origin` where the browser sends it
  - Required
  - Verify (runtime): a connection opened from another origin, and one left open while its session is revoked

- <a id="app-029"></a>**APP-029** Persistent connections reconnect with jittered backoff and resynchronize missed state
  - Recommended
  - Verify (runtime): the network dropped and restored during a session

## Uploads and outbound requests

- <a id="app-030"></a>**APP-030** File uploads are limited by size and type (checked by content, not extension)
  - Required
  - Verify (runtime): an oversized file, and an executable renamed as an image

- <a id="app-031"></a>**APP-031** File uploads are stripped of location and device metadata, scanned where risky and parsed in a sandbox with resource limits (image, PDF and archive parsers are attack surface)
  - Required
  - Verify (runtime, source): a photo with location data uploaded and downloaded again, and where the parsers run

- <a id="app-032"></a>**APP-032** File uploads are served from a separate origin
  - Required
  - Verify (live): the address an uploaded file is served from

- <a id="app-033"></a>**APP-033** Uploaded SVG and HTML are sanitized, user-supplied SVG included
  - Required
  - Verify (runtime): an SVG with a script uploaded, then opened from the site

- <a id="app-034"></a>**APP-034** Server-side requests to an address a user can influence (webhook targets, link previews, imports by URL, image or PDF fetchers, AI tools that browse) go through an allowlist or an egress filter that refuses loopback, private and link-local ranges, cloud metadata endpoints included. The check runs on the resolved address, and redirects are refused or checked again ([OWASP Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html))
  - Required
  - Verify (runtime): a URL that resolves to a private address, and one that redirects to the metadata endpoint

- <a id="app-035"></a>**APP-035** `postMessage` handlers check the sender's origin, and embedded frames are sandboxed to the permissions they need
  - Required
  - Verify (source, runtime): each handler, a message posted from another origin and the `sandbox` attribute of each embedded frame

## Operations and testing

- <a id="app-036"></a>**APP-036** Logs, metrics and traces feed alerts against service-level objectives
  - Recommended
  - Verify (records): the objectives, and the alert each one has

- <a id="app-037"></a>**APP-037** A request carries one trace identifier across the services it touches, for example in the [W3C Trace Context](https://www.w3.org/TR/trace-context/) `traceparent` header, and each service logs it
  - Recommended
  - Verify (records): one request followed from the edge to the database by its identifier

- <a id="app-038"></a>**APP-038** Logs hold no secrets and no needless personal data
  - Required
  - Verify (records): a sample of each log searched for tokens, passwords and personal data

- <a id="app-039"></a>**APP-039** Expected peak load and the failure of each dependency are tested before launch
  - Recommended
  - Verify (records): the load test, and the result with each dependency switched off

- <a id="app-040"></a>**APP-040** Risky features and outside integrations can be switched off without a redeploy
  - Recommended
  - Verify (runtime): one feature switched off and on in a test environment

- <a id="app-041"></a>**APP-041** Security is tested before launch and on a schedule: dependency and static analysis in CI
  - Required
  - Verify (source, records): the CI steps and their last run

- <a id="app-042"></a>**APP-042** A penetration test where personal or payment data is held
  - Recommended
  - Verify (records): the date and findings of the last test

## Related

- [SEC-024](security.md#sec-024) restricts the keys that must ship to the browser, and [SEC-007](security.md#sec-007) keeps every other secret out of client-side code
- [OPS-006](launch-operate.md#ops-006) holds backups and restore tests for the whole site, [PAY-008](features/payments.md#pay-008) the signature on payment webhooks and [PRIV-024](privacy-legal.md#priv-024) the metadata of published files
- [MAIL-011](forms-email.md#mail-011) tests that an email action link survives an automated fetch
- [SEC-012](security.md#sec-012) to [SEC-015](security.md#sec-015) limit the endpoints that run code or spend money
- [INFRA-008](infrastructure.md#infra-008), [INFRA-017](infrastructure.md#infra-017) and [INFRA-019](infrastructure.md#infra-019) cover persistent storage, rollback and changes that pages already open must survive
- [Testing](testing.md) holds maintainability and scalability, which apply to every site
- Evidence for these checks: [Evidence: topic modules, part 2](../reference/evidence-topics-2.md#application-and-data)
