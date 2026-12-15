# Privacy and legal

What the site collects, what it stores on the device, consent, rights in content and the wording the law governs. [Regulations and standards](../reference/regulations.md) lists what each regime asks and when.

## Inventory and notice

- <a id="priv-001"></a>**PRIV-001** Data collected is inventoried and minimized: what, why, lawful basis, where stored, who processes it, how long it is kept ([ICO: Documentation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/documentation/))
  - Required
  - Verify (records, runtime): the inventory, against what the site, its forms and each third party are seen to collect

- <a id="priv-002"></a>**PRIV-002** The inventory includes what the host and CDN receive and log when they serve each request (IP addresses, where logs are kept), even when the site itself collects nothing
  - Required
  - Verify (records): the host and CDN entries in the inventory, against their logging settings

- <a id="priv-003"></a>**PRIV-003** Data sent server to server (conversion APIs, server-side tagging, CRM and audience uploads, hashed identifiers) is in the inventory and follows the same consent and opt-out state as browser tags, GPC included. Browser inspection cannot see it
  - Required
  - Verify (records): its entry in the inventory, tag server configuration and vendor event logs

- <a id="priv-004"></a>**PRIV-004** Users understand how their data is used, in plain language
  - Required
  - Verify (live, records): the privacy policy, read against the inventory by someone outside the project

- <a id="priv-005"></a>**PRIV-005** Every claim in the privacy policy matches what the served site does (e.g. "no cookies" is checked against real responses), and the policy changes in the same release as the behavior
  - Required
  - Verify (live, runtime, records): each claim against the responses, storage and requests of the served site, and the release that last changed the behavior against the date the policy changed

- <a id="priv-006"></a>**PRIV-006** Host and CDN features that inject scripts or cookies or rewrite served files are inventoried and off unless a recorded decision enables them (Cloudflare [Email Obfuscation](https://developers.cloudflare.com/waf/tools/scrape-shield/email-address-obfuscation/), [Rocket Loader and Web Analytics auto-inject](https://developers.cloudflare.com/rules/configuration-rules/response-body-inspection/), [Zaraz](https://developers.cloudflare.com/zaraz/advanced/load-zaraz-manually/), [bot cookies](https://developers.cloudflare.com/fundamentals/reference/policies-compliances/cloudflare-cookies/), managed `robots.txt` / [Bot Preference Sync](https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/), [Netlify snippets](https://docs.netlify.com/build/post-processing/snippet-injection/))
  - Required
  - Verify (live, records): view source for scripts the build did not ship (on Cloudflare, `cdn-cgi` paths). Diff the served `robots.txt` against the repository copy. The inventory entry and the recorded decision for each feature left on

## Consent

- <a id="priv-007"></a>**PRIV-007** A site that does no non-essential storage, device access or tracking shows no consent banner: none is needed. The claim that it does none is checked, not assumed
  - Recommended
  - Verify (runtime, live, records): DevTools, `curl -sI` and the tracker inventory. Response headers alone do not show pixels or fingerprinting

- <a id="priv-008"></a>**PRIV-008** Consent mechanism is a recorded choice: none needed, a first-party banner or a consent management platform
  - Recommended when `trackers`
  - Verify (records): the decision and its reason

- <a id="priv-009"></a>**PRIV-009** Consent is obtained before non-essential storage or tracking (EU/UK). In the UK, storage or access whose sole purpose is statistics to improve the service or adapting the site's appearance or function to the user needs no consent where the user gets clear information and a simple, free way to object. For statistics, what is collected is shared only with those who help make the improvements
  - Required when `trackers` and (`eu` or `uk`), [ePrivacy Directive and UK PECR](../reference/regulations.md#eprivacy-directive-uk-pecr)
  - Verify (runtime): a first visit with DevTools open shows no non-essential request or storage before a choice. For a UK exception, the information and the way to object

- <a id="priv-010"></a>**PRIV-010** Any consent mechanism blocks non-essential tags until a choice
  - Required when `trackers`
  - Verify (runtime): a first visit with DevTools open, and the tags that load before and after a choice

- <a id="priv-011"></a>**PRIV-011** Consent banner with equal "Reject all"
  - Required when `trackers`
  - Verify (runtime): the first layer of the banner

- <a id="priv-012"></a>**PRIV-012** Consent is as easy to withdraw as to give: the mechanism offers withdrawal through a persistent footer link to change or withdraw consent
  - Required when `trackers`
  - Verify (runtime): the link on every page, and the tags that stop after withdrawal

- <a id="priv-013"></a>**PRIV-013** Choices are recorded with time and banner version
  - Required when `trackers`
  - Verify (records): the stored record of a test choice

- <a id="priv-014"></a>**PRIV-014** The consent mechanism works by keyboard and screen reader
  - Required when `trackers`
  - Verify (runtime): the banner and its settings, by keyboard alone and with a screen reader

- <a id="priv-015"></a>**PRIV-015** A Google-certified consent platform (IAB TCF) is used where AdSense, Ad Manager or AdMob serves personalized ads in the EEA, UK or Switzerland. Without one, Google serves at most non-personalized or limited ads there ([Google AdSense Help](https://support.google.com/adsense/answer/13554116?hl=en))
  - Recommended when `ads`
  - Verify (records, runtime): the platform on Google's certified list, and the consent string sent with ad requests

- <a id="priv-016"></a>**PRIV-016** Consent Mode v2 passes the visitor's choice to Google tags. Google requires the consent signals for measurement, ad personalization and remarketing for visitors in the EEA ([Google Ads Help](https://support.google.com/google-ads/answer/13695607))
  - Recommended when `trackers`
  - Verify (runtime): the consent state sent with each Google tag request, before and after a choice

- <a id="priv-017"></a>**PRIV-017** A hosted consent platform is a third-party script: it joins the inventory and the performance budget
  - Recommended when `trackers`
  - Verify (records): its entry in the third-party inventory and in the budget

- <a id="priv-018"></a>**PRIV-018** Opt-out preference signals (Global Privacy Control) are honored where law requires: honor `Sec-GPC: 1`. [California](../reference/regulations.md#ccpa-as-amended-by-cpra) also requires showing that the opt-out was applied
  - Required when `us`, the state privacy laws listed in [Regulations and standards](../reference/regulations.md)
  - Verify (runtime): a visit with the signal on shows no sale or sharing request and shows the opt-out status

- <a id="priv-019"></a>**PRIV-019** Third-party fonts and embeds are assessed for storage, tracking, personal data and transfers. Gate requests where applicable consent rules require it
  - Required when `third-party`
  - Verify (runtime, records): inspect requests, and read what each provider says it stores and sends

## Device storage

- <a id="priv-020"></a>**PRIV-020** Anything stored on the device (localStorage, IndexedDB, caches) is disclosed and can be cleared by the user
  - Required
  - Verify (runtime, live): DevTools → Application → Storage, against the privacy policy and the control that clears it

- <a id="priv-021"></a>**PRIV-021** The site still works when storage is blocked
  - Recommended
  - Verify (runtime): the core tasks with site storage blocked in the browser

- <a id="priv-022"></a>**PRIV-022** Device storage is never the only copy of something the user would miss: browsers evict it, and [Safari deletes script-written storage](https://webkit.org/tracking-prevention/) after seven days of use without interaction with the site
  - Required
  - Verify (source, runtime): what the site writes to storage, and where else each item is kept

## Sensitive data and files

- <a id="priv-023"></a>**PRIV-023** Sensitive data (health, biometrics, finances, children, precise location) is avoided or specially handled. A page URL or title sent to an analytics or ad vendor can itself reveal it (a condition, a debt, a legal problem)
  - Required when `personal-data` or `analytics` or `ads`
  - Verify (records, runtime): the inventory, and the URLs and titles sent to vendors from pages on sensitive subjects

- <a id="priv-024"></a>**PRIV-024** Published files carry no unintended metadata: location, device and author data are removed from images and documents (ICC color profiles and intended rights fields are kept. Content Credentials are kept where provenance matters)
  - Recommended
  - Verify (live): `exiftool` on a sample of published images and documents

- <a id="priv-025"></a>**PRIV-025** Documents ship without tracked changes, comments, hidden layers or redactions that can be undone
  - Required
  - Verify (live): each published document opened in an editor, with its properties and its redacted passages inspected

## Vendors, requests and retention

- <a id="priv-026"></a>**PRIV-026** Vendors have data-processing agreements (DPAs), and international transfers have a legal basis
  - Required when `personal-data`
  - Verify (records): the agreement and the transfer basis for each vendor in the inventory

- <a id="priv-027"></a>**PRIV-027** Data-subject requests can be fulfilled within legal deadlines: a DSAR process exists, and the privacy policy or the account area names the route
  - Required when `personal-data`
  - Verify (records): the written process, and one test request carried through

- <a id="priv-028"></a>**PRIV-028** There is a breach-response plan
  - Required when `personal-data`
  - Verify (records): the plan, with who is told and by when

- <a id="priv-029"></a>**PRIV-029** A retention schedule sets limits that allow for legal retention duties and holds
  - Recommended when `personal-data`
  - Verify (records): the schedule, with a limit for each kind of data

- <a id="priv-030"></a>**PRIV-030** Scheduled deletion enforces the retention limits and reaches processors, logs and, [on rotation, backups](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure/)
  - Recommended when `personal-data`
  - Verify (records): the deletion job and its last run, and a record past its limit that is gone

- <a id="priv-031"></a>**PRIV-031** High-risk processing gets a data protection impact assessment
  - Required when `personal-data` and (`eu` or `uk`), [GDPR and UK GDPR](../reference/regulations.md#gdpr-uk-gdpr). Recommended otherwise
  - Verify (records): the assessment, or the reason none was needed

- <a id="priv-033"></a>**PRIV-033** Where Quebec's private-sector privacy law applies, a project to acquire, develop or overhaul an information system or an electronic service delivery system that handles personal information gets a privacy impact assessment
  - Required when `personal-data` and `canada`, Quebec's [Act respecting the protection of personal information in the private sector](https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1), section 3.3
  - Verify (records): the assessment for the site project, dated before launch

- <a id="priv-034"></a>**PRIV-034** Where Quebec's private-sector privacy law applies and the site collects personal information with technology that can identify, locate or profile the person, those functions are off until the person turns them on. The person is told first of the technology and how to turn the functions on. Privacy settings that the site offers are at their most protective by default, cookie settings aside
  - Required when `personal-data` and `canada`, Quebec's [Act respecting the protection of personal information in the private sector](https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1), sections 8.1 and 9.1, with section 8.1 as the [Commission d'accès à l'information](https://www.cai.gouv.qc.ca/protection-renseignements-personnels/information-entreprises-privees/collecte-renseignements-personnels_entreprises) reads it
  - Verify (runtime): a first visit, with the identifying, locating and profiling functions off until turned on and the notice shown before collection. The default state of each privacy setting

- <a id="priv-032"></a>**PRIV-032** A DPO or EU/UK representative is appointed where the law requires one
  - Required when `personal-data` and (`eu` or `uk`), [GDPR and UK GDPR](../reference/regulations.md#gdpr-uk-gdpr)
  - Verify (records): the appointment, or the reason none is required

## Rights and licenses

- <a id="legal-001"></a>**LEGAL-001** Each asset has a rights basis, such as ownership, a compatible license or public-domain status
  - Required
  - Verify (records): the rights basis recorded for each image, font, icon, video and text

- <a id="legal-002"></a>**LEGAL-002** Model and property releases are obtained where needed. A license to a photo or video does not by itself clear the people, private property or trademarks shown in it: what it grants and any releases that come with it are checked ([Creative Commons FAQ](https://creativecommons.org/faq/))
  - Required
  - Verify (records): the release on file for each asset that shows a person or private property

- <a id="legal-003"></a>**LEGAL-003** Usage of third-party code, fonts, icons and media is compatible with their licenses, and attribution requirements are met
  - Required
  - Verify (source, live): each license against the use made of it, and the attributions the site shows. A NonCommercial license rules out commercial use, a NoDerivatives license rules out sharing an adapted version, and ShareAlike binds an adaptation. An attribution names the author, the source and the license, the title where one is given (CC licenses before 4.0 require it), and notes any change ([Creative Commons: Recommended practices for attribution](https://wiki.creativecommons.org/Recommended_practices_for_attribution))

- <a id="legal-004"></a>**LEGAL-004** Copyleft terms (GPL, AGPL) in dependencies are checked before adoption
  - Recommended
  - Verify (source): a license scan of the dependency tree

- <a id="legal-005"></a>**LEGAL-005** A rights register records source, creator, license/version, receipt, permitted uses, modifications, attribution, releases and expiry
  - Recommended
  - Verify (records): the register, against a sample of assets on the site. Each entry keeps the license page as it stood when the asset was taken, with the date

- <a id="legal-006"></a>**LEGAL-006** Webfont embedding, self-hosting/subsetting, redistribution and commercial or editorial restrictions are checked
  - Recommended
  - Verify (records): the license terms of each font and each stock asset, against how the site uses it. A font licensed for desktop use may not cover the web or an app. Where a font or asset comes with a subscription, its terms say what may stay in use once the subscription ends

## Content and claims

- <a id="legal-007"></a>**LEGAL-007** Content is not defamatory and does not infringe on anyone's rights (copyright, trademark)
  - Required
  - Verify (records): the review of content before publication, and any complaint received

- <a id="legal-008"></a>**LEGAL-008** The site name, domain and handles are cleared for trademark conflicts first
  - Recommended
  - Verify (records): the trademark searches, with their dates

- <a id="legal-009"></a>**LEGAL-009** Material complies with local law, including consumer protection and advertising rules
  - Required
  - Verify (records): the review of the material against the laws in scope

- <a id="legal-010"></a>**LEGAL-010** Claims about price, environment, health, performance or competitors are substantiated before publication
  - Required
  - Verify (records): the evidence on file for each claim

- <a id="legal-011"></a>**LEGAL-011** Every page carries a copyright notice
  - Recommended
  - Verify (live): the footer of a sample of pages

- <a id="legal-012"></a>**LEGAL-012** Terms that must bind users are accepted by an explicit action, recorded with version and time
  - Recommended
  - Verify (runtime, records): the acceptance step, and the stored record of a test acceptance

## Laws in scope and regulated sectors

- <a id="legal-013"></a>**LEGAL-013** The accessibility and privacy laws that apply are identified by market, sector and audience, not only the WCAG target
  - Required
  - Verify (records): the list of laws in scope, each with its reason and the date it was checked against [Regulations and standards](../reference/regulations.md)

- <a id="legal-014"></a>**LEGAL-014** Regulated sectors (health, finance, legal services, gambling, alcohol, education, public sector, political content) bring their own disclosures and approvals
  - Required when `regulated-sector` or `public-sector`
  - Verify (records, live): the disclosures the sector requires, each found on the site. The approvals on file

- <a id="legal-015"></a>**LEGAL-015** Age-restricted content or goods bring age assurance, and some regimes no longer accept a self-declared age, the [UK Online Safety Act](https://www.legislation.gov.uk/ukpga/2023/50/section/230) among them
  - Required
  - Verify (runtime): the age check met by a first-time visitor, and the method it uses

- <a id="legal-016"></a>**LEGAL-016** Sanctions and export controls decide whether and how any country, person or product must be refused, where the site sells goods or services or offers software or technology for download. A free download can be an export: US rules treat encryption software made available for transfer abroad over the web as exported ([15 CFR 734.17](https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-734/section-734.17))
  - Required
  - Verify (records): the screening rule and where it is applied

- <a id="legal-017"></a>**LEGAL-017** Where business customers ask, security attestations (SOC 2, ISO 27001) and a published subprocessor list with notice of changes are ready
  - Recommended
  - Verify (records, live): the current reports, and the subprocessor page with its change notice

## Legal wording

- <a id="legal-018"></a>**LEGAL-018** Regulated or legally required wording (disclosures, disclaimers, license numbers) is stored once, reviewed by a named person and kept as dated versions. It is used verbatim, never reworded by writers or AI tools
  - Recommended
  - Verify (records, live): the stored text and its reviewer, against the text the site shows

- <a id="legal-019"></a>**LEGAL-019** Legal pages carry an effective date and a change log
  - Recommended
  - Verify (live): each legal page

- <a id="legal-020"></a>**LEGAL-020** Where sector rules govern wording, a compliance writing guide lists mandated text, claims that are banned or need evidence, how prominent and near the claim each disclosure sits, who approves copy before publication and how long the published record is kept (e.g. "fair, clear and not misleading" financial promotions, fair balance for medicines, authorized health claims)
  - Recommended when `regulated-sector`
  - Verify (records): the guide, and the approval record of a recent page

- <a id="legal-021"></a>**LEGAL-021** Legal, consent and safety text is plain and precise, in the sense of ISO 24495 (Part 2 for legal text). The reference asks for short sentences, defined terms used consistently, a summary above long documents and no brand playfulness that could blur a right or an obligation
  - Recommended
  - Verify (live): the legal pages, the consent banner and the safety notices read against those four points

## Related

- [PAGE-004](site-basics.md#page-004), [PAGE-005](site-basics.md#page-005), [PAGE-006](site-basics.md#page-006) and [PAGE-009](site-basics.md#page-009) hold the Privacy Policy, terms, accessibility statement and provider identification pages, and [PAGE-010](site-basics.md#page-010) the cookie policy
- E-commerce, payments, UGC, advertising, children's data and AI features trigger additional obligations (see the [Conditional features](../getting-started.md#conditional-features) table)
- [Third parties and analytics](third-parties-analytics.md) holds the choice of analytics tool and the third-party inventory
- [APP-031](application-data.md#app-031) strips metadata from the files that users upload
- Evidence for these checks: [Evidence: topic modules, part 1](../reference/evidence-topics-1.md#privacy-and-legal)
