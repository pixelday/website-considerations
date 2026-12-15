# E-commerce

Applies when: `shop`

Prices, checkout, orders and what the law asks of a seller.

## Checks

- <a id="shop-001"></a>**SHOP-001** The full price with taxes and unavoidable fees is shown before checkout. Where [the law asks for it](../../reference/regulations.md#uk-dmcc-act-2024-us-ftc-rules-rosca-and-state-auto-renewal-laws) (the UK, California, US live-event tickets and short-term lodging), the advertised price itself includes the unavoidable fees
  - Required
  - Verify (runtime): the price on a product page, against the total at the last step

- <a id="shop-002"></a>**SHOP-002** Product pages and the cart show stock and delivery estimates
  - Recommended
  - Verify (runtime): a product page and the cart

- <a id="shop-003"></a>**SHOP-003** For digital goods and services, the page says before purchase how and when access arrives, how long it lasts if it ends and what devices or software it is known to work with
  - Required when `eu`, [EU consumer law](../../reference/regulations.md#eu-consumer-law-consumer-rights-directive-as-amended-omnibus-directive-gpsr), Consumer Rights Directive Article 6(1)(g), (o), (r) and (s). Recommended otherwise
  - Verify (runtime): the product page read before paying, then a test purchase followed to the delivered access

- <a id="shop-004"></a>**SHOP-004** Delivery restrictions and the accepted means of payment are shown by the start of the ordering process, not first at the payment step
  - Required when `eu`, [EU consumer law](../../reference/regulations.md#eu-consumer-law-consumer-rights-directive-as-amended-omnibus-directive-gpsr). Recommended otherwise
  - Verify (runtime): the product and cart pages read before checkout starts, for a region that is served and one that is not

- <a id="shop-005"></a>**SHOP-005** Buyers can check out without an account
  - Recommended
  - Verify (runtime): an order placed without an account

- <a id="shop-006"></a>**SHOP-006** The payment methods each market expects (wallets, local methods)
  - Recommended
  - Verify (runtime): the methods offered to a buyer in each market served

- <a id="shop-007"></a>**SHOP-007** Where payment is not taken at once (a pre-order, a back-order, a free trial), the page says when it will be
  - Required when `eu`, [EU consumer law](../../reference/regulations.md#eu-consumer-law-consumer-rights-directive-as-amended-omnibus-directive-gpsr), Consumer Rights Directive Article 6(1)(g). Recommended otherwise
  - Verify (runtime, records): the order review page, against the time the test payment was captured

- <a id="shop-008"></a>**SHOP-008** Duties and import fees are shown for cross-border orders
  - Required
  - Verify (runtime): an order to another country, before payment

- <a id="shop-009"></a>**SHOP-009** Paid or boosted placement in listings is labeled
  - Required
  - Verify (runtime): a listing that holds a boosted item

- <a id="shop-010"></a>**SHOP-010** Coupons, credits and referrals are checked on the server against stacking and replay
  - Required
  - Verify (runtime): a code used twice, and two codes sent together straight to the endpoint

- <a id="shop-011"></a>**SHOP-011** An accessible checkout including hosted payment fields
  - Required
  - Verify (runtime): an order placed by keyboard alone and with a screen reader

- <a id="shop-012"></a>**SHOP-012** Each order is confirmed by email
  - Required
  - Verify (records): the confirmation of a test order

- <a id="shop-013"></a>**SHOP-013** An order has one reference, shown on the confirmation page and in the email. An invoice, where one is issued, can be fetched again later from the account or a secure link
  - Recommended
  - Verify (runtime, records): a test order, its reference in both places and its invoice downloaded a second time

- <a id="shop-014"></a>**SHOP-014** A returns policy that states the time limit, how and where to return, who pays for the return and when and how a refund is made
  - Required
  - Verify (live): the policy, linked from the product page and the checkout

- <a id="shop-015"></a>**SHOP-015** Before an order, the store says how to complain, with its complaint handling policy where it has one
  - Required when `eu`, [EU consumer law](../../reference/regulations.md#eu-consumer-law-consumer-rights-directive-as-amended-omnibus-directive-gpsr), Consumer Rights Directive Article 6(1)(d) and (g). Recommended otherwise
  - Verify (live): the published route, reachable before the order

- <a id="shop-018"></a>**SHOP-018** A complaint is acknowledged with a reference and the next step
  - Recommended
  - Verify (records): the acknowledgment of a test complaint

- <a id="shop-016"></a>**SHOP-016** Product data (`Product` markup, merchant feeds) matches the page
  - Recommended
  - Verify (live): the price and availability in the markup and in the feed, against the product page

- <a id="shop-017"></a>**SHOP-017** A marketplace collects, checks and shows who its sellers are. In the EU a marketplace where consumers buy from traders obtains each trader's details and makes its best efforts to check them, unless it is run by a micro or small enterprise. In the US the marketplace collects and verifies the details of each high-volume third-party seller: one with 200 or more sales of new or unused consumer products and $5,000 or more in revenue in any 12 months of the last 24. Once such a seller's annual revenue on that marketplace reaches $20,000, buyers see its name, address and contact details on its listings, or in the order confirmation and the account's transaction history. A seller who works only from home gives a narrower disclosure
  - Required when `eu` or `us`, [EU Digital Services Act](../../reference/regulations.md#eu-digital-services-act) and [US INFORM Consumers Act](https://www.ftc.gov/business-guidance/resources/informing-businesses-about-inform-consumers-act). Recommended otherwise
  - Verify (runtime, records): a listing with its seller details, and the verification on file

## Related

- [Payments](payments.md) and [Subscriptions, memberships and paywalls](subscriptions.md), where [SUBS-006](subscriptions.md#subs-006) keeps cancellation as easy as sign-up
- [REG-005](../../reference/regulations.md#reg-005) to [REG-011](../../reference/regulations.md#reg-011) hold the consumer-law items for the EU, such as the withdrawal function ([REG-006](../../reference/regulations.md#reg-006)). [Regulations and standards](../../reference/regulations.md) lists what other markets ask
- [A11Y-037](../accessibility.md#a11y-037) lets a buyer reverse an order afterward or review and correct it before it is final
- [PAGE-005](../site-basics.md#page-005) holds the terms page, and [I18N-008](../i18n.md#i18n-008) the EU rule against geo-blocking
- [SEO-016](../search-marketing.md#seo-016) holds the `Product` markup itself
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#e-commerce)
