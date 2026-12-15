# Gated areas and portals

Applies when: `gated`

Member, customer, partner or staff areas, intranets.

## Checks

- <a id="gate-001"></a>**GATE-001** Single sign-on (OIDC or SAML) with automated deprovisioning (SCIM) where organizations are the customers
  - Recommended
  - Verify (runtime, records): a test user removed at the identity provider, and the access that ends with it

- <a id="gate-002"></a>**GATE-002** Roles are enforced on the server
  - Required
  - Verify (runtime): each role's pages and actions requested as a lower role

- <a id="gate-003"></a>**GATE-003** Invitation and offboarding flows, where an organization manages who has access
  - Required
  - Verify (runtime): a member invited, then removed, with the sessions that end

- <a id="gate-004"></a>**GATE-004** An audit log of sign-ins and administrative actions
  - Required
  - Verify (records): the log entries for a test sign-in and a test change of role

- <a id="gate-005"></a>**GATE-005** Idle and absolute session timeouts
  - Required
  - Verify (runtime): a session left idle, and one kept active past the absolute limit

- <a id="gate-006"></a>**GATE-006** Private content sits behind authentication (not `noindex` alone) and out of shared caches, analytics URLs and link previews
  - Required
  - Verify (live, runtime): a private address requested signed out, with its cache headers and what a link preview of it shows

- <a id="gate-007"></a>**GATE-007** Support access is consented and logged
  - Required
  - Verify (records): the consent and the log entry of the last support session

- <a id="gate-008"></a>**GATE-008** Internal tools keep the accessibility target
  - Required
  - Verify (runtime): the checks of [Accessibility](../accessibility.md) run on the internal tool

## Related

- [User accounts](accounts.md) for sign-in itself
- [APP-007](../application-data.md#app-007) to [APP-010](../application-data.md#app-010) hold authorization, sessions and what stays on the device
- [CACHE-008](../infrastructure.md#cache-008) keeps private pages out of the shared cache, and [LNCH-020](../launch-operate.md#lnch-020) confirms on launch day that private areas refuse a signed-out visitor
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#gated-areas-and-portals)
