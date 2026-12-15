# Launch and operations

The steps before, on and after launch day, then what keeps the site running and what lets someone else take it over.

## Launch strategy

- <a id="lnch-001"></a>**LNCH-001** A launch owner and a written launch checklist exist, and go/no-go is an explicit decision
  - Recommended
  - Verify (records): the owner, the checklist and the recorded decision

- <a id="lnch-002"></a>**LNCH-002** Soft vs hard launch is decided, and the announcement plan is ready
  - Recommended
  - Verify (records): the decision and the plan

- <a id="lnch-003"></a>**LNCH-003** Launch falls at a low-traffic time with the team available afterward. It does not fall just before a weekend or holiday
  - Recommended
  - Verify (records): the launch date and who is on call after it

- <a id="lnch-004"></a>**LNCH-004** A redesign, a platform change, a URL restructure and a domain change are separate launches where there is a choice. Each added change makes a traffic drop harder to diagnose
  - Recommended when `replacing`
  - Verify (records): the launch plan, with the changes each launch carries

## Pre-launch

Checks that live in other modules are confirmed again before launch.

| Area | Confirmed again | Checks |
|---|---|---|
| Site and content | Staging behind auth | [INFRA-015](infrastructure.md#infra-015) |
| Site and content | The secret scan | [SEC-007](security.md#sec-007) |
| Site and content | HTTPS and renewal on each production hostname | [SEC-003](security.md#sec-003) |
| Site and content | The redirect map | [URL-004](infrastructure.md#url-004) |
| Site and content | Proofreading and quality | [CONT-001](content-design.md#cont-001), [CONT-003](content-design.md#cont-003) |
| Site and content | The Markdown specimen page | [CONT-013](content-design.md#cont-013) |
| Site and content | The review of component states and themes | [DSGN-003](content-design.md#dsgn-003) |
| Tests and accounts | The test matrices and repeatable checks | [QA-001](testing.md#qa-001), [QA-004](testing.md#qa-004) |
| Tests and accounts | The DevTools Issues panel | [QA-009](testing.md#qa-009) |
| Tests and accounts | Forms and automated email, end to end | [FORM-010](forms-email.md#form-010), [MAIL-008](forms-email.md#mail-008) |
| Tests and accounts | Analytics test events | [ANLT-014](third-parties-analytics.md#anlt-014) |
| Tests and accounts | The search consoles | [SEO-007](search-marketing.md#seo-007) |
| Tests and accounts | Budgets and spend caps | [INFRA-009](infrastructure.md#infra-009) |
| Tests and accounts | Backups | [OPS-006](#ops-006) |
| Tests and accounts | Rollback | [INFRA-017](infrastructure.md#infra-017) |

- <a id="lnch-005"></a>**LNCH-005** A named owner approves release, with legal and other stakeholder review where required
  - Recommended
  - Verify (records): the approval, with its date and the reviews it rests on

- <a id="lnch-006"></a>**LNCH-006** No placeholder text, sample data, default icons or `localhost`/staging URLs remain
  - Recommended
  - Verify (source, live): a search of the built site for placeholder strings, `localhost` and the staging hostname

- <a id="lnch-007"></a>**LNCH-007** Content migrated completely: counts match the inventory, with media, metadata and internal links carried over
  - Recommended when `replacing`
  - Verify (records, live): the page and media counts of the old and the new site, and a crawl for broken internal links

- <a id="lnch-008"></a>**LNCH-008** Where the old site has accounts or customers: accounts, orders, subscriptions, payment tokens, consent records and suppression lists migrated and reconciled. Password hashes carried over and upgraded at next sign-in where the old system exports them and the new one can check them, not reset in bulk. Users told ahead of any step they must take
  - Required when `replacing`
  - Verify (records, runtime): the reconciliation counts, the notice sent to users with its date and a sign-in with an account from the old site

- <a id="lnch-009"></a>**LNCH-009** Content, orders and sign-ups frozen on the old site from the final export until cutover, or a plan carries late changes across
  - Required when `replacing`
  - Verify (records): the freeze notice, or the plan for late changes

- <a id="lnch-010"></a>**LNCH-010** Rankings, traffic and top landing pages recorded as a baseline
  - Recommended when `replacing`
  - Verify (records): the baseline, dated before the launch

- <a id="lnch-011"></a>**LNCH-011** DNS TTLs lowered to 300 s at least one old TTL ahead (the largest old TTL sets the wait, delegations included)
  - Recommended when `dns-move`
  - Verify (live): `dig` on each record that will change

- <a id="lnch-012"></a>**LNCH-012** New host tested under the production hostname before DNS moves (`curl --resolve` or a hosts-file entry)
  - Recommended when `dns-move`
  - Verify (live): `curl --resolve` against the new host, for a page, a redirect and the 404

- <a id="lnch-013"></a>**LNCH-013** Where the nameservers move: the full DNS zone exported, or listed record by record where the provider has no export. Mail and verification records recreated before a nameserver move, then mail tested both ways
  - Required when `dns-move`
  - Verify (records, live): the export, the zone at the new nameservers and a message sent each way

- <a id="lnch-014"></a>**LNCH-014** Where the nameservers move and DNSSEC is on: `DS` record removed and expired before a nameserver move, unless DNSSEC keys are migrated
  - Required when `dns-move`
  - Verify (live): `dig DS` at the parent zone

- <a id="lnch-015"></a>**LNCH-015** Where the registrar changes: registrar transfer done before any change to registrant details (under ICANN's [Transfer Policy](https://www.icann.org/en/contracted-parties/accredited-registrars/resources/domain-name-transfers/policy), a material change of registrant name, organization or email, not a typo fix, starts a 60-day transfer lock unless the registrar lets the registrant opt out first. Country-code domains follow their registry's rules)
  - Recommended when `dns-move`
  - Verify (records): the order of the two steps in the plan

- <a id="lnch-016"></a>**LNCH-016** Each locale reviewed in context by a fluent reviewer: reciprocal `hreflang`, legal pages, emails, error states, text expansion and RTL
  - Recommended when `multilingual`
  - Verify (records): the review of each locale, with its reviewer

- <a id="lnch-017"></a>**LNCH-017** Live keys, endpoints and webhooks replace sandbox ones, where the site has payments or other sandboxed integrations. For payments, the processor's go-live checks pass and the first real payment is reconciled. A test with a real card is made only where the processor's terms allow it
  - Required
  - Verify (records, runtime): the keys in the production configuration, and the first real payment reconciled

- <a id="lnch-018"></a>**LNCH-018** Support, sales and editors briefed on what changes and who answers what the launch brings in
  - Recommended
  - Verify (records): the briefing and who received it

## Launch day

Confirmed again on launch day:

| Confirmed again | Checks |
|---|---|
| The response headers on a page and on the 404 | [HDR-018](security.md#hdr-018) |
| Edge bot rules against `robots.txt` | [AI-003](ai-agents.md#ai-003), [AI-004](ai-agents.md#ai-004) |
| The platform hostname | [URL-005](infrastructure.md#url-005) |
| Sitemap submission | [SEO-008](search-marketing.md#seo-008) |
| Share previews | [MKT-025](search-marketing.md#mkt-025) |
| Map and search profiles | [SEO-018](search-marketing.md#seo-018) |
| A test alert that reaches its owner | [OPS-010](#ops-010) |

- <a id="lnch-019"></a>**LNCH-019** Pre-launch `noindex` and access gate removed, only from pages meant to be public
  - Recommended
  - Verify (live): `curl -sI` on public pages for `X-Robots-Tag` and the gate, and the `robots` meta value

- <a id="lnch-020"></a>**LNCH-020** Private areas still refuse a signed-out visitor. Staging stays protected
  - Required
  - Verify (live): each private area and the staging address, requested signed out

- <a id="lnch-021"></a>**LNCH-021** Any `robots.txt` and sitemap answer on the live host, and the served `robots.txt` matches the repository copy
  - Recommended
  - Verify (live): `curl -s` on both, and a diff of `robots.txt` against the repository

- <a id="lnch-022"></a>**LNCH-022** On the live host, redirects, canonical, 404 status and HTTPS are verified. Cookies and storage match the inventory
  - Required
  - Verify (live, runtime): `curl -sI` on a page, a redirect and a missing URL. Then DevTools → Application against the inventory

- <a id="lnch-023"></a>**LNCH-023** `/.git/HEAD`, `/.env`, backup files and agent or tool configuration (`/AGENTS.md`, `/.mcp.json`) answer `404` on the live host unless published on purpose
  - Required
  - Verify (live): `curl -sI` on each path

- <a id="lnch-024"></a>**LNCH-024** The live site is the intended release, checked by a build marker, a version string or a known change. A failed deploy can leave the old version serving
  - Recommended
  - Verify (live): the marker on the live site, against the release

- <a id="lnch-025"></a>**LNCH-025** Ad destinations, email templates, social profiles and app deep links point at live URLs
  - Recommended when `replacing`
  - Verify (live): each destination followed

- <a id="lnch-026"></a>**LNCH-026** Announce, on a hard launch
  - Recommended
  - Verify (records): the announcement sent on each planned channel

## Post-launch (first 4–8 weeks)

Finished after launch: the HSTS ramp ([HDR-002](security.md#hdr-002)) and, where preload was decided, the submission to hstspreload.org ([HDR-003](security.md#hdr-003)).

- <a id="lnch-027"></a>**LNCH-027** Daily errors, 404s, uptime. Weekly index coverage, Core Web Vitals and analytics baselines
  - Recommended
  - Verify (records): the daily and weekly notes of the first weeks

- <a id="lnch-028"></a>**LNCH-028** A search for the site's name shows the right page, title and description in each index that matters
  - Recommended when `indexed`
  - Verify (live): the search run in each engine

- <a id="lnch-029"></a>**LNCH-029** A retrospective is held after launch
  - Recommended
  - Verify (records): the notes and the actions taken from them

- <a id="lnch-030"></a>**LNCH-030** Rankings and traffic compared with the pre-launch baseline
  - Recommended when `replacing`
  - Verify (records): the comparison, and the likely cause recorded for each material drop

- <a id="lnch-031"></a>**LNCH-031** The old site and its unused hosting, accounts and DNS records are decommissioned, while the domain and redirects stay indefinitely
  - Required when `replacing`
  - Verify (records, live): the closed accounts, and the old addresses still redirecting

## Monitoring and operations

- <a id="ops-001"></a>**OPS-001** Uptime, certificate renewal and expiry and domain expiry are monitored with alerts to a named person
  - Required
  - Verify (records): each monitor and the person its alert reaches. [OPS-011](#ops-011) says what an uptime check asserts beyond the status

- <a id="ops-002"></a>**OPS-002** Unexpected certificates (Certificate Transparency logs) and DNS changes are monitored with alerts to a named person
  - Recommended
  - Verify (records): each monitor and the person its alert reaches

- <a id="ops-003"></a>**OPS-003** Client-side errors, 404s and redirect chains are reviewed
  - Recommended
  - Verify (records): the last review and what it changed

- <a id="ops-004"></a>**OPS-004** Error telemetry scrubs form input, URL tokens and personal data before it leaves the browser
  - Required
  - Verify (runtime): an error forced on a filled form, and the report that is sent

- <a id="ops-005"></a>**OPS-005** Security reports (CSP violations, `security.txt` contact) reach someone who acts on them
  - Recommended
  - Verify (records): a test report to each address, answered

- <a id="ops-006"></a>**OPS-006** Backups exist and restores are tested
  - Required
  - Verify (records): the last backup, and the date and result of the last restore test

- <a id="ops-007"></a>**OPS-007** There is an incident plan
  - Recommended
  - Verify (records): the plan, with who decides and who is told

- <a id="ops-008"></a>**OPS-008** There is a fast way to post a site-wide notice or switch to maintenance or read-only mode. Larger sites also have a status page
  - Recommended
  - Verify (runtime, live): the notice and the maintenance mode switched on in a test environment, and the address of the status page

- <a id="ops-009"></a>**OPS-009** Alerts, the status page and incident contacts do not depend on what they watch: not mail at the monitored domain, not the same DNS, host or sign-in
  - Recommended
  - Verify (records): where each alert goes, and what the status page runs on

- <a id="ops-010"></a>**OPS-010** Monitors are tested: a deliberate failure raises the alert. Monitoring is on at launch, and a test alert reached its owner
  - Recommended
  - Verify (records): the test alert and who received it

- <a id="ops-011"></a>**OPS-011** Uptime checks assert expected content (a parked page or the previous release also answers `200`)
  - Recommended
  - Verify (records): the content rule of each uptime check

- <a id="ops-012"></a>**OPS-012** Scheduled jobs (backups, deletions, rebuilds) report in so that silence alerts
  - Recommended
  - Verify (records): a job held back on purpose, and the alert its silence raised

## Maintenance, governance and handover

- <a id="gov-001"></a>**GOV-001** Recurring tasks are scheduled with owners
  - Recommended
  - Verify (records): the schedule and its owners, against the table under Recurring maintenance

- <a id="gov-002"></a>**GOV-002** An expiry register lists everything with an end date and an owner: domains, certificates not renewed automatically, API keys, OAuth and SSO secrets, signing certificates, licenses, cards on file, `security.txt`, pinned AI model versions, third-party API version sunsets and runtime, framework and CMS end-of-life dates
  - Recommended
  - Verify (records): the register, with the next date for each entry

- <a id="gov-003"></a>**GOV-003** Accounts and billing belong to the organization, and credentials sit in its shared password manager, with no single point of failure
  - Required
  - Verify (records): the owner of each account, and a second person who can reach each one

- <a id="gov-004"></a>**GOV-004** Documentation (README, runbook, architecture decisions, vendor list) lets someone new take over
  - Recommended
  - Verify (source, records): the documents, read by someone new to the project

- <a id="gov-005"></a>**GOV-005** Contracts establish ownership or sufficient licenses for code, design and content, with rights and source files available for maintenance and transfer
  - Required
  - Verify (records): the clause in each contract, and where the source files are kept

- <a id="gov-006"></a>**GOV-006** An end-of-life plan exists: archive, redirects, data deletion and domain retention
  - Recommended
  - Verify (records): the plan

## Recurring maintenance

A schedule to start from. [GOV-001](#gov-001) asks that each task has an owner.

| Cadence | Task |
|---|---|
| Continuous | Dependabot/Renovate. Uptime, cert and domain alerts. CSP reports |
| Monthly | Routine dependency/CMS updates. Link check. 404 and analytics review. Core tasks on the live site, forms included. Zero-result site searches |
| Quarterly | Accessibility spot audit. Performance vs budgets. DNS review. Third-party inventory. Restore test. AI-crawler policy. `security.txt` expiry. Every `noindex` URL listed with its reason |
| Yearly | Legal pages and accessibility statement. Full WCAG audit. Content audit. Access review. Business listings. Regulations in scope. Browser support policy. Key and token rotation. Expiry register. Incident and rollback drill |
| On change | Re-audit privacy policy after vendor changes. Re-test share previews after meta changes. Revoke access the day a person or vendor leaves |

## Related

- Evidence for these checks: [Evidence: topic modules, part 2](../reference/evidence-topics-2.md#launch-and-operations)
