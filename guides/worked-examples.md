# Worked examples

Each example starts from the short brief in [What is a website?](what-is-a-website.md), answers the scoping questions and names what is loaded, what is left out and why. A small project brings fewer tags and so fewer checks. The checks that do apply are met in full.

## An illustrator's portfolio

The brief: this site helps art directors and collectors see the work and get in touch, when they arrive from a social profile or a search. It needs project pages, an about page and a contact address, connects to nothing, remembers nothing and is kept current by the illustrator. It must work on a phone, is paid for by the illustrator and lasts as long as the practice.

- **Scoping.** A static site generator on a static host, with a custom domain and a mailbox at that domain that sends and receives. No form, no analytics, one language and one web font. The site represents a one-person business, and images are its content
- **Tags.** `indexed`, `custom-domain`, `mail-send`, `business`, `commercial`, `web-fonts`
- **Loaded.** The baseline profile and the modules that [Getting started](../getting-started.md#modules) loads for every public site
- **Left out.** Forms and email, because there is no form and no automated email. Application and data, because `backend` does not hold. The second section of Internationalization, and every feature module
- **First acceptance criteria.**
  - [LEGAL-001](../considerations/privacy-legal.md#legal-001): every image is the illustrator's own work or has a recorded license. Owner: the illustrator
  - [PERF-013](../considerations/client-performance.md#perf-013), [PERF-014](../considerations/client-performance.md#perf-014), [PERF-015](../considerations/client-performance.md#perf-015): every image carries `srcset`, with `sizes` where it lists widths, and `width` and `height`. The main image is loaded eagerly and with high priority. Owner: whoever builds the templates
  - [A11Y-024](../considerations/accessibility.md#a11y-024): every image has a text alternative written by the illustrator, empty for decorative ones
  - [DNS-008](../considerations/infrastructure.md#dns-008), [DNS-009](../considerations/infrastructure.md#dns-009), [DNS-010](../considerations/infrastructure.md#dns-010): the domain passes SPF, DKIM and DMARC, since the contact address is at the domain
  - [AI-002](../considerations/ai-agents.md#ai-002): a written decision on which AI crawlers may read the work, and for what
- **Open decisions.** Whether a contact form replaces the address, which would bring `forms` and `email`. Which markets the site serves on purpose, which decides [PAGE-009](../considerations/site-basics.md#page-009)

## A local-news publication

The brief: this site helps residents read local news and sign up for a weekly newsletter, when they arrive from search, social posts and the newsletter itself. It needs articles, sections, an archive, a newsletter signup and a tips form, connects to an email service and an analytics tool, remembers nothing itself and is kept current by five editors. It must work on old phones on mobile data, answers to readers in the UK, is paid for by donations and has to keep its archive reachable for years.

- **Scoping.** A hosted CMS with five editors, a custom domain, a newsletter sent through an email service, a tips form and cookieless analytics. One language. Readers are in the UK
- **Tags.** `indexed`, `cms`, `forms`, `email`, `mail-send`, `custom-domain`, `analytics`, `third-party`, `personal-data`, `feed`, `uk`, `business`. Not `commercial`, because donations pay for it and it sells and advertises nothing
- **Back end.** The subscriber list lives in the email service, a hosted platform's own store, so `backend` does not hold. Marketing and Privacy and legal cover the list
- **Loaded.** The baseline profile, the add-ons for a contact form, a business and a publication on a CMS, the modules that [Getting started](../getting-started.md#modules) loads for every public site, then Forms and email and the UK entries of Regulations and standards
- **Left out.** Application and data, the feature modules and the second section of Internationalization
- **First acceptance criteria.**
  - [CMS-004](../considerations/content-design.md#cms-004): each editor has an account of their own with MFA and the least role that lets them work. Owner: the managing editor
  - [MKT-012](../considerations/search-marketing.md#mkt-012), [MKT-015](../considerations/search-marketing.md#mkt-015): the newsletter signup uses double opt-in, and its consent is a choice of its own
  - [FORM-010](../considerations/forms-email.md#form-010): a tip sent through the form reaches the newsdesk inbox, tested on the live site every month ([TASK-004](../considerations/testing.md#task-004))
  - [PRIV-026](../considerations/privacy-legal.md#priv-026): a data-processing agreement is on file with the email service and with the analytics tool
  - [CONT-007](../considerations/content-design.md#cont-007): a correction is noted on the article it corrects
- **Open decisions.** Comments would bring `ugc` and its feature module. The UK Online Safety Act would follow only if readers could do more than comment on the stories. Advertising would bring `ads` and `commercial`, and `trackers` with the consent checks where the ads track readers

## A subscription web app

The brief: this app helps freelancers track time and send invoices, when they arrive from its marketing pages or a bookmark. It needs sign-in, projects, timers, invoices as PDFs and an API for accounting tools, connects to a payment service that acts as seller of record, remembers every customer's records and is kept current by a team of three. It must work on phones and laptops, answers to customers in the US and the EU, is paid for by subscriptions and has to last, because customers need their records for years.

- **Scoping.** Custom server code and a managed database, accounts, a private area for each customer, subscriptions through a merchant of record, a partner API and automated email, at a custom domain and on services billed by usage. Only the marketing pages are public
- **Tags.** `backend`, `accounts`, `gated`, `shop`, `subscriptions`, `payments`, `api`, `personal-data`, `email`, `mail-send`, `custom-domain`, `documents`, `third-party`, `usage-priced`, `eu`, `us`, `business`, `commercial`, and `indexed` for the marketing pages
- **Loaded.** The baseline profile, the add-on for accounts and the modules that [Getting started](../getting-started.md#modules) loads for every public site. Application and data in full. The feature modules for accounts, gated areas, e-commerce, subscriptions, payments and the API. Forms and email. The EU and US entries of Regulations and standards
- **Left out.** The search checks for everything behind the sign-in. The consumer-law checks of E-commerce, as long as every customer is a business
- **First acceptance criteria.**
  - [APP-007](../considerations/application-data.md#app-007): a request for another customer's invoice by its identifier is refused. Owner: the engineering lead
  - [ACCT-003](../considerations/features/accounts.md#acct-003), [ACCT-004](../considerations/features/accounts.md#acct-004): passwords follow NIST SP 800-63B-4 and are stored with a slow salted hash
  - [PAY-001](../considerations/features/payments.md#pay-001): the payment service is the seller of record, and the contract is on file
  - [SUBS-006](../considerations/features/subscriptions.md#subs-006): canceling takes no more steps than subscribing
  - [APP-004](../considerations/application-data.md#app-004), [APP-005](../considerations/application-data.md#app-005): backups have a stated recovery point and time, a restore has been tested and it reapplies the erasures made since
  - [API-002](../considerations/features/public-api.md#api-002): keys are scoped, can be revoked and never travel in URLs
  - [PRIV-026](../considerations/privacy-legal.md#priv-026): a data-processing agreement is on file for each vendor that processes personal data for the app, with a transfer basis where the data leaves the EU
- **Open decisions.** Where the data is stored ([APP-006](../considerations/application-data.md#app-006)). Whether consumers may subscribe, which would bring the consumer-law checks. Whether business customers will ask for security attestations ([LEGAL-017](../considerations/privacy-legal.md#legal-017))
