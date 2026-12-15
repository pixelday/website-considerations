# Domain or origin change

Applies when: `domain-change`

A rebrand, a new TLD or a move from subdomain to subdirectory.

## Principles

- Browser state stays with the old origin, so sessions, stored data, permissions and installed apps do not follow on their own. Passkeys follow only where the new domain shares the relying party ID or is listed as a related origin
- Stored consent choices do not carry over on their own

## Checks

- <a id="move-001"></a>**MOVE-001** The plan covers a fresh sign-in, a data hand-off and passkeys through `/.well-known/webauthn` or re-enrollment
  - Required
  - Verify (records, runtime): the plan, and a test account taken across the move

- <a id="move-002"></a>**MOVE-002** Where a service worker was registered, the old origin keeps serving a no-op worker at its URL, because browsers reject a redirected worker script
  - Required
  - Verify (live): `curl -s` on the old worker URL, which answers `200` without a redirect and returns the no-op worker

- <a id="move-003"></a>**MOVE-003** Page-to-page 301s, plus Search Console's [Change of Address](https://support.google.com/webmasters/answer/9370220) for each verified variant of the old domain (with and without `www`: the tool moves both protocols together) where the move qualifies
  - Required
  - Verify (live, records): a sample of old addresses followed, and the Change of Address request for each variant

- <a id="move-004"></a>**MOVE-004** The old domain stays registered with a valid certificate and working mail indefinitely: once it lapses and someone else registers it, its mail, password resets and backlinks can reach the new owner
  - Required
  - Verify (records, live): the renewal setting of the old domain, its certificate and a message sent to it

- <a id="move-005"></a>**MOVE-005** The new domain needs its own email authentication and sender warm-up, HSTS ramp and verification records
  - Required
  - Verify (live, records): the DNS and header checks of [Infrastructure](../infrastructure.md) and [Security](../security.md), run on the new domain, and the warm-up schedule with the sending reputation of the new domain

- <a id="move-006"></a>**MOVE-006** Domain-bound settings move too (OAuth redirect URIs, API key referrer restrictions, CAPTCHA and wallet domains, app links, CSP and CORS allowlists, font licenses)
  - Required
  - Verify (records, runtime): each setting listed, and each flow tried on the new domain

## Related

- [URL-004](../infrastructure.md#url-004) and [URL-007](../infrastructure.md#url-007) hold the redirect map and the rule that a domain move ships as 301 from the start
- [DNS-008](../infrastructure.md#dns-008) to [DNS-013](../infrastructure.md#dns-013) and [HDR-002](../security.md#hdr-002) hold the records and the HSTS ramp the new domain repeats
- [FILE-009](../site-basics.md#file-009) holds `/.well-known/webauthn`, and [CACHE-011](../infrastructure.md#cache-011) the service worker's kill switch
- [LNCH-004](../launch-operate.md#lnch-004) keeps a domain change apart from a redesign where there is a choice
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#domain-or-origin-change)
