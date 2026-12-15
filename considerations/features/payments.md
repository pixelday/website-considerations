# Payments

Applies when: `payments`

Stores, subscriptions, bookings and donations. The rule set behind several of these checks is PCI DSS v4.0.1, listed with its dates in [Regulations and standards](../../reference/regulations.md#pci-dss-v401).

## Checks

- <a id="pay-001"></a>**PAY-001** A seller of record is named, or for a donation the organization that receives it: a merchant-of-record service, or the site itself with the tax registration, collection and filing its sales call for
  - Required
  - Verify (records): the contract with the service, or the tax registrations and the last filing

- <a id="pay-002"></a>**PAY-002** PCI DSS v4.0.1 scope is minimized via the processor's hosted payment page or hosted payment fields. PCI DSS also allows integrations with a wider scope, where the merchant's own site serves part of the payment page ([FAQ 1291](https://www.pcisecuritystandards.org/faqs/1291/)). Keeping the scope small is this reference's default
  - Required
  - Verify (runtime, records): the payment page or the card fields are served by the processor, and the self-assessment questionnaire on file matches the integration

- <a id="pay-003"></a>**PAY-003** Payment-page scripts are inventoried and monitored (requirements 6.4.3 and 11.6.1, or, where the page embeds the processor's payment form, the SAQ A confirmation that the site is not susceptible to script attacks)
  - Required, PCI DSS v4.0.1 ([FAQ 1588](https://www.pcisecuritystandards.org/faqs/1588/))
  - Verify (records, runtime): the inventory against the scripts the payment page loads, and an alert raised by a changed script

- <a id="pay-004"></a>**PAY-004** Prices, stock and totals are computed on the server
  - Required
  - Verify (runtime): a request with an altered price or quantity is refused or recomputed

- <a id="pay-005"></a>**PAY-005** Money is held as integer minor units or decimals with its currency and written rounding rules, never binary floating point
  - Required
  - Verify (source): the amount fields in the schema and the code that rounds

- <a id="pay-006"></a>**PAY-006** A scheduled reconciliation runs against the processor's records
  - Recommended
  - Verify (records): the schedule and the last report, with its differences resolved

- <a id="pay-007"></a>**PAY-007** Payment requests are idempotent
  - Required
  - Verify (runtime): the same request sent twice charges once

- <a id="pay-008"></a>**PAY-008** Webhooks are signed
  - Required
  - Verify (runtime): a webhook with a missing or altered signature is refused

- <a id="pay-009"></a>**PAY-009** 3-D Secure is used where required
  - Required
  - Verify (runtime, records): a test card that calls for the challenge, and the processor setting

- <a id="pay-010"></a>**PAY-010** Refund and chargeback handling is in place
  - Required
  - Verify (records, runtime): the written procedure, and one refund carried through in test mode

- <a id="pay-011"></a>**PAY-011** Card-testing controls on every card form (donation forms included)
  - Required
  - Verify (runtime): repeated declined attempts meet a limit and then a challenge

- <a id="pay-012"></a>**PAY-012** Wallet domain verification (Apple Pay), where wallets are offered: the domain association file at the path Apple or the payment provider names (`/.well-known/apple-developer-merchantid-domain-association`, with `.txt` when the domain is registered in Apple's developer account, as [Apple's merchant registration guide](https://developer.apple.com/documentation/applepaywebmerchantregistrationapi/preparing-merchant-domains-for-verification) and [TN3103](https://developer.apple.com/documentation/technotes/tn3103-apple-pay-on-the-web-troubleshooting-guide) say) is kept in place through redesigns
  - Recommended
  - Verify (live, runtime): the verification file answers on the live host, and the wallet button completes a test payment

- <a id="pay-013"></a>**PAY-013** A payment method is kept for later only by the buyer's explicit choice, with any recurring mandate explained. A saved method can be replaced or removed
  - Recommended
  - Verify (runtime, records): a one-off purchase that leaves no saved method at the processor, and a saved method removed from the account

## Related

- [SEC-014](../security.md#sec-014) sets the limits on endpoints that spend money per request
- [APP-026](../application-data.md#app-026) verifies every incoming webhook by signature and timestamp, of which [PAY-008](#pay-008) is the payment case
- [HDR-006](../security.md#hdr-006) allows `payment` on pages with wallet buttons or a payment iframe
- [LNCH-017](../launch-operate.md#lnch-017) replaces sandbox keys with live ones and reconciles the first real payment
- [A11Y-037](../accessibility.md#a11y-037) lets a buyer reverse an order or payment afterward or review and correct it before it is final
- [SUBS-006](subscriptions.md#subs-006) makes canceling a subscription as easy as signing up. A recurring donation does not bring `subscriptions`, but stopping one should be just as easy
- [E-commerce](ecommerce.md) and [Subscriptions, memberships and paywalls](subscriptions.md) for what is sold and how it renews
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#payments)
