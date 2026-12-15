# Profiles

A profile is a curated list of checks for one kind of site. The [Baseline profile](baseline.md) is the floor for any public site. Each add-on below names the checks to take first when its tags hold. A profile is a place to start: the tags still bring every other check that applies, and [the index](../reference/index.md#by-tag) lists them tag by tag.

## A contact form

Tags: `forms`, `email` and the mail tag of the domain.

- The form validates on the server and resists abuse ([FORM-004](../considerations/forms-email.md#form-004), [FORM-006](../considerations/forms-email.md#form-006), [SEC-012](../considerations/security.md#sec-012))
- A submission arrives where someone reads it, is kept only as long as recorded and is confirmed to the visitor ([FORM-010](../considerations/forms-email.md#form-010), [FORM-011](../considerations/forms-email.md#form-011), [FORM-012](../considerations/forms-email.md#form-012))
- Notifications come from the site's own domain, and automatic replies cannot relay spam ([MAIL-001](../considerations/forms-email.md#mail-001), [FORM-015](../considerations/forms-email.md#form-015))
- The sending domain is authenticated ([DNS-008](../considerations/infrastructure.md#dns-008), [DNS-009](../considerations/infrastructure.md#dns-009), [DNS-010](../considerations/infrastructure.md#dns-010), [MAIL-004](../considerations/forms-email.md#mail-004))
- Fields are labeled and accept the names and addresses of every culture ([A11Y-033](../considerations/accessibility.md#a11y-033), [I18N-003](../considerations/i18n.md#i18n-003))

## A business

Tags: `business`. `commercial` where the site sells, advertises or promotes a trade. `local-business` where customers visit or are served in an area.

- Contact and About pages, and provider identification where the market asks for it ([PAGE-008](../considerations/site-basics.md#page-008), [PAGE-009](../considerations/site-basics.md#page-009))
- Listings match the site and are claimed with the organization's own logins ([SEO-017](../considerations/search-marketing.md#seo-017), [SEO-018](../considerations/search-marketing.md#seo-018))
- `LocalBusiness` data for a business that customers visit or that serves an area ([SEO-015](../considerations/search-marketing.md#seo-015))
- Reviews are real, incentives are disclosed and claims are substantiated ([MKT-009](../considerations/search-marketing.md#mkt-009), [MKT-010](../considerations/search-marketing.md#mkt-010), [LEGAL-010](../considerations/privacy-legal.md#legal-010))

## A publication on a CMS

Tags: `cms`, `feed`.

- Editor accounts follow least privilege with MFA, and the CMS is kept patched ([CMS-004](../considerations/content-design.md#cms-004), [CMS-016](../considerations/content-design.md#cms-016))
- Publishing and unpublishing reach every copy, and previews and drafts stay private ([CMS-011](../considerations/content-design.md#cms-011), [CMS-013](../considerations/content-design.md#cms-013), [CMS-014](../considerations/content-design.md#cms-014))
- Content is backed up, and every page has an owner and a review date ([CMS-010](../considerations/content-design.md#cms-010), [CONT-010](../considerations/content-design.md#cont-010))
- A feed, and article markup on articles ([FILE-006](../considerations/site-basics.md#file-006), [SEO-016](../considerations/search-marketing.md#seo-016))

## A store

Tags: `shop`, `payments`.

- The full price before checkout, a returns policy and an accessible checkout ([SHOP-001](../considerations/features/ecommerce.md#shop-001), [SHOP-014](../considerations/features/ecommerce.md#shop-014), [SHOP-011](../considerations/features/ecommerce.md#shop-011))
- A seller of record, and card data kept out of scope through a hosted payment page or hosted payment fields ([PAY-001](../considerations/features/payments.md#pay-001), [PAY-002](../considerations/features/payments.md#pay-002))
- Prices and discounts computed on the server, idempotent payments and card-testing controls ([PAY-004](../considerations/features/payments.md#pay-004), [SHOP-010](../considerations/features/ecommerce.md#shop-010), [PAY-007](../considerations/features/payments.md#pay-007), [PAY-011](../considerations/features/payments.md#pay-011))
- An order can be reviewed and corrected before it commits ([A11Y-037](../considerations/accessibility.md#a11y-037))
- For consumers in the EU, an order button that names the obligation to pay and, where there is a right of withdrawal, a withdrawal function ([REG-005](../reference/regulations.md#reg-005), [REG-006](../reference/regulations.md#reg-006))
- Live keys, and the first real payment reconciled ([LNCH-017](../considerations/launch-operate.md#lnch-017))

## Accounts

Tags: `accounts`, `gated` where signed-in people have pages of their own, and `backend` where the owner's own code or data store holds the accounts. On a hosted platform that keeps the accounts, record which of these controls the provider supplies.

- A maintained identity provider or library, and passwords sized and stored as NIST SP 800-63B-4 asks ([ACCT-001](../considerations/features/accounts.md#acct-001), [ACCT-003](../considerations/features/accounts.md#acct-003), [ACCT-004](../considerations/features/accounts.md#acct-004))
- A verified email address, recovery as strong as sign-in and answers that do not reveal who has an account ([ACCT-006](../considerations/features/accounts.md#acct-006), [ACCT-009](../considerations/features/accounts.md#acct-009), [ACCT-008](../considerations/features/accounts.md#acct-008))
- Authorization on every request, sessions that expire and private data cleared or kept apart from the next account after sign-out ([APP-007](../considerations/application-data.md#app-007), [APP-009](../considerations/application-data.md#app-009), [APP-010](../considerations/application-data.md#app-010))
- Secure cookies, and rate limits on sign-in ([HDR-016](../considerations/security.md#hdr-016), [SEC-012](../considerations/security.md#sec-012))
- Sign-in works with a password manager, and an account can be deleted ([A11Y-036](../considerations/accessibility.md#a11y-036), [ACCT-012](../considerations/features/accounts.md#acct-012))
- Roles enforced on the server, and private content behind authentication and out of shared caches and link previews ([GATE-002](../considerations/features/gated-areas.md#gate-002), [GATE-006](../considerations/features/gated-areas.md#gate-006))

## Analytics or other trackers

Tags: `analytics`. `trackers` where a tool stores or reads non-essential data on the device or tracks people.

- The least invasive tool, and an inventory of every third party ([ANLT-002](../considerations/third-parties-analytics.md#anlt-002), [THIRD-001](../considerations/third-parties-analytics.md#third-001))
- A recorded choice of consent mechanism, which blocks tags until a choice ([PRIV-008](../considerations/privacy-legal.md#priv-008), [PRIV-010](../considerations/privacy-legal.md#priv-010))
- Consent first in the EU and the UK, outside the exceptions those laws allow, an equal "Reject all", easy withdrawal and recorded choices ([PRIV-009](../considerations/privacy-legal.md#priv-009), [PRIV-011](../considerations/privacy-legal.md#priv-011), [PRIV-012](../considerations/privacy-legal.md#priv-012), [PRIV-013](../considerations/privacy-legal.md#priv-013))
- A cookie policy ([PAGE-010](../considerations/site-basics.md#page-010))

## More than one language

Tags: `multilingual`.

- A URL strategy per locale, with alternates linked by `hreflang` ([I18N-011](../considerations/i18n.md#i18n-011), [HEAD-009](../considerations/site-basics.md#head-009))
- An explicit, remembered choice of language and a switcher that lands on the same page ([I18N-012](../considerations/i18n.md#i18n-012), [I18N-013](../considerations/i18n.md#i18n-013))
- Localized metadata, legal pages and forms, reviewed in context before launch ([I18N-017](../considerations/i18n.md#i18n-017), [LNCH-016](../considerations/launch-operate.md#lnch-016))

## Replacing an existing site

Tags: `replacing`. `dns-move` where a DNS record, the nameservers or the registrar change.

- A legacy URL map with redirects kept for good, tested ([URL-004](../considerations/infrastructure.md#url-004))
- Content migrated completely, with a traffic baseline recorded before and compared after ([LNCH-007](../considerations/launch-operate.md#lnch-007), [LNCH-010](../considerations/launch-operate.md#lnch-010), [LNCH-030](../considerations/launch-operate.md#lnch-030))
- DNS prepared: lower TTLs, and the new host tested under the production hostname ([LNCH-011](../considerations/launch-operate.md#lnch-011), [LNCH-012](../considerations/launch-operate.md#lnch-012))
- The old site decommissioned while the domain and its redirects stay ([LNCH-031](../considerations/launch-operate.md#lnch-031))
