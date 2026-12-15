# Notifications

Applies when: `notifications`

Web push, SMS and in-app messages. On iOS and iPadOS, [web push works](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/) for a site that the user has added to the Home Screen and that opens as a web app, and the permission request has to follow a user action. [Before iOS 26](https://webkit.org/blog/17333/) a site opens as a web app only when its manifest sets `display` to `standalone` or `fullscreen`, or its head carries the `apple-mobile-web-app-capable` meta tag.

## Checks

- <a id="ntfy-001"></a>**NTFY-001** Opt-in per channel, with each kind easy to turn off
  - Required
  - Verify (runtime): the settings of a test account, and each kind switched off

- <a id="ntfy-002"></a>**NTFY-002** Marketing texts need the consent the recipient's country requires, sender registration where carriers or regulators require it, a working opt-out keyword and quiet hours where the law sets them
  - Required, the marketing laws listed in [Regulations and standards](../../reference/regulations.md)
  - Verify (records, runtime): the consent record, the sender registration, a reply with the opt-out keyword and the send times of the last marketing texts

- <a id="ntfy-003"></a>**NTFY-003** Transactional texts carry no marketing
  - Required
  - Verify (records): the templates of the transactional texts

- <a id="ntfy-004"></a>**NTFY-004** People's phone numbers are personal data: the privacy policy says how they are used, and SMS consent is not passed to third parties
  - Required
  - Verify (live, records): the privacy policy, and the vendors that receive phone numbers

- <a id="ntfy-005"></a>**NTFY-005** Messages put nothing sensitive on a lock screen
  - Required
  - Verify (runtime): each kind of message, as a locked phone shows it

- <a id="ntfy-006"></a>**NTFY-006** Where the site signs people up for marketing texts, a terms page ([PAGE-005](../site-basics.md#page-005)) sets out the text program: its name, what it sends and how often, that message and data rates may apply, how to reach customer care and how to opt out. The sign-up links to the terms and to the Privacy Policy. In the US, the wireless industry association CTIA asks for these disclosures in its [Messaging Principles and Best Practices](https://api.ctia.org/wp-content/uploads/2023/05/230523-CTIA-Messaging-Principles-and-Best-Practices-FINAL.pdf) and its [Short Code Monitoring Program Handbook](https://api.ctia.org/wp-content/uploads/2024/01/CTIA-Short-Code-Monitoring-Handbook-v1.9-FINAL.pdf)
  - Required, house convention
  - Verify (live): the sign-up and its two links, and the terms against the items listed

## Related

- [UX-008](../content-design.md#ux-008) holds permission prompts until a related user action
- [ETH-006](../project.md#eth-006) keeps messages from revealing anything where a visit could endanger someone
- [MKT-006](../search-marketing.md#mkt-006) and [MKT-007](../search-marketing.md#mkt-007) hold the consent records and the law on marketing messages
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#notifications)
