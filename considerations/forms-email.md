# Forms and email

Forms, the notifications they send and the site's other automated email. The built-in submissions inbox of a hosted builder or a form service is covered here too.

## Forms

- <a id="form-001"></a>**FORM-001** Every form has correct input types
  - Recommended when `forms`
  - Verify (source, runtime): the field markup, and the keyboard each field brings up on a phone

- <a id="form-002"></a>**FORM-002** One-time codes and card numbers use `type="text"` with `inputmode="numeric"`, not `type="number"`, and accept spaces and dashes
  - Recommended when `forms`
  - Verify (source, runtime): the field markup, and a code pasted with spaces

- <a id="form-003"></a>**FORM-003** Field text of 16 CSS px or more avoids the focus zoom on iPhone ([WebKit source](https://github.com/WebKit/WebKit/blob/main/Source/WebKit/UIProcess/API/ios/WKWebViewIOS.mm))
  - Recommended when `forms`
  - Verify (runtime): a field focused in Safari on an iPhone

- <a id="form-004"></a>**FORM-004** Input is validated on the server, whatever the browser checks
  - Required when `forms`
  - Verify (live): an invalid submission sent straight to the endpoint with `curl`

- <a id="form-005"></a>**FORM-005** Email fields accept every valid address, including a plus tag, a long or new top-level domain and an internationalized domain
  - Recommended when `forms`
  - Verify (runtime, records): a test address of each kind submitted, and the message it receives

- <a id="form-006"></a>**FORM-006** Spam protection is privacy- and accessibility-respecting (honeypot, rate limiting, invisible challenge) before resorting to puzzles
  - Recommended when `forms`
  - Verify (source, runtime): the protection in use on each form, and what a person meets when it triggers

- <a id="form-007"></a>**FORM-007** A person a challenge wrongly blocks has another route (a different challenge or a contact address)
  - Required when `forms`
  - Verify (runtime): the challenge failed on purpose, and the route offered

- <a id="form-008"></a>**FORM-008** An oversized payload fails cleanly
  - Recommended when `forms`
  - Verify (runtime): a submission over the size limit, by hand or by script

- <a id="form-009"></a>**FORM-009** Submissions are stored or queued before any downstream call (CRM, email, webhook), with an alert when delivery fails
  - Required when `forms`
  - Verify (runtime, records): a submission made while the downstream service is unreachable, kept and alerted

- <a id="form-010"></a>**FORM-010** A form submission arrives where someone reads it: it reaches a monitored destination. The thank-you message is not proof
  - Required when `forms`
  - Verify (records): a matching test entry at the destination

- <a id="form-011"></a>**FORM-011** Submissions are kept for the recorded retention period
  - Recommended when `forms`
  - Verify (records): the retention setting of the inbox or the store that holds them

- <a id="form-012"></a>**FORM-012** Each submission is confirmed to the user
  - Recommended when `forms`
  - Verify (runtime, records): the message a test submission shows, and whether it can be kept (an email or a reference)

- <a id="form-013"></a>**FORM-013** Invalid input, an interrupted submission and a retry are handled. A retry makes no duplicate. The same holds for orders and bookings
  - Required when `forms` or `shop` or `bookings`
  - Verify (runtime): each of the three cases by hand and the destination checked for duplicates. A refresh and a Back after success submit nothing

- <a id="form-014"></a>**FORM-014** A process of several steps lists its steps and marks the current one, says at the start what documents or information it will need and lets the user go back a step without losing what was entered
  - Recommended when `forms`
  - Verify (runtime): the process walked through, with a step back from the middle and from the last step

- <a id="form-015"></a>**FORM-015** Automatic replies never echo submitted text or links to an unverified address, so the form cannot relay someone else's text or links from the site's domain
  - Required when `forms`
  - Verify (runtime): a submission that gives a third party's address and a link, and the reply that address gets

## Form notifications and automated email

- <a id="mail-001"></a>**MAIL-001** Form notifications are sent with the site's own domain in `From` and the visitor in `Reply-To`. A visitor's address in `From` can fail DMARC, and the receiver may then quarantine or reject the message
  - Required when `email`
  - Verify (records): the headers of a received notification

- <a id="mail-002"></a>**MAIL-002** Where a submission is sensitive, the notification carries a link, not the contents
  - Required when `email`
  - Verify (records): a received notification for a sensitive form

- <a id="mail-003"></a>**MAIL-003** Hard bounces and spam complaints feed a suppression list automatically, shared by every system that sends. Soft bounces follow a retry policy
  - Recommended when `email`
  - Verify (records): a bounced test address, found on the list of each sending system

- <a id="mail-004"></a>**MAIL-004** Transactional email comes from an authenticated domain (SPF, DKIM, DMARC alignment)
  - Required when `email`
  - Verify (records): the `Authentication-Results` header of a received message

- <a id="mail-005"></a>**MAIL-005** Emails have a plain-text part and real text with headings and alt text. They stay readable in dark mode and with images off
  - Recommended when `email`
  - Verify (runtime): each template in a mail client, in dark mode and with images off

- <a id="mail-006"></a>**MAIL-006** Automated messages have defined triggers, recipients, owners and maintained templates
  - Recommended when `email`
  - Verify (records): the list of automated messages, each with its trigger, recipient and owner

- <a id="mail-007"></a>**MAIL-007** Every automated email says how to reach a person, and a no-reply message names another route
  - Recommended when `email`
  - Verify (records): one received message of each template

- <a id="mail-008"></a>**MAIL-008** Automated emails are tested end to end, including intended recipient and template. Missing data, localization, links, duplicate prevention, delivery failures and unsubscribe behavior are tested where applicable
  - Recommended when `email`
  - Verify (runtime, records): each message triggered with test data, and the result received

- <a id="mail-009"></a>**MAIL-009** Transactional and promotional mail stay distinct in purpose and, at volume, in sending subdomain or stream, so marketing complaints do less harm to critical mail. A provider can still pause a whole account
  - Recommended when `email`
  - Verify (records): the sending domain or stream of each kind of mail

- <a id="mail-010"></a>**MAIL-010** HTML email is tested in target clients with real accounts or a preview service such as [Litmus](https://www.litmus.com/email-testing), including mobile layouts and assistive technology. A browser preview alone does not establish email-client compatibility
  - Recommended when `email`
  - Verify (records): the test results for each target client

- <a id="mail-011"></a>**MAIL-011** An email action link (sign-in, confirmation, reset, unsubscribe) still works after an automated fetch
  - Required when `email`
  - Verify (live, runtime): `curl -sL` the link, then complete it in a browser

## Related

- [A11Y-033](accessibility.md#a11y-033) holds visible labels and accessible error messages, and [A11Y-038](accessibility.md#a11y-038) holds `autocomplete` tokens
- [I18N-003](i18n.md#i18n-003) keeps forms open to names, addresses and phone numbers of every culture
- [SEC-012](security.md#sec-012) rate limits the endpoints behind forms and throttles rapid repeat submissions
- [DNS-008](infrastructure.md#dns-008) to [DNS-011](infrastructure.md#dns-011) hold the records of a sending domain, and [MKT-007](search-marketing.md#mkt-007) the law on marketing messages
- [PRIV-029](privacy-legal.md#priv-029) and [PRIV-030](privacy-legal.md#priv-030) set the retention schedule that [FORM-011](#form-011) follows and delete submissions when it ends. [SEC-005](security.md#sec-005) limits who can read the inbox
- [APP-019](application-data.md#app-019) makes the links in email act on POST
- Evidence for these checks: [Evidence: topic modules, part 2](../reference/evidence-topics-2.md#forms-and-email)
