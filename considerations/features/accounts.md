# User accounts

Applies when: `accounts`

Sign-in, passwords, passkeys, recovery and the account's own data.

## Checks

- <a id="acct-001"></a>**ACCT-001** A maintained identity provider or library in place of hand-rolled authentication
  - Required
  - Verify (source): the provider or library, and its version against the latest

- <a id="acct-002"></a>**ACCT-002** Passkeys/WebAuthn or MFA are offered
  - Required
  - Verify (runtime): a passkey or a second factor enrolled and used on a test account

- <a id="acct-003"></a>**ACCT-003** NIST SP 800-63B-4-aligned passwords: 15 characters minimum as the only factor or 8 with MFA, breached-password checks, no composition rules, periodic rotation or security questions. A password is changed when there is evidence it was compromised. A password refused as breached says why. NIST also recommends accepting 64 or more characters, allowing paste and offering to show the password as it is typed
  - Required, [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html)
  - Verify (runtime): a short, a long, a pasted and a known-breached password tried at sign-up

- <a id="acct-004"></a>**ACCT-004** Passwords are stored with a slow salted hash (Argon2id, scrypt or bcrypt) ([OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html))
  - Required
  - Verify (source): the hashing call and its parameters

- <a id="acct-005"></a>**ACCT-005** Session identifiers and other bearer tokens are not kept in `localStorage` or `sessionStorage`, where any script running on the site's pages can read them, unless a recorded decision says why ([OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html))
  - Recommended
  - Verify (runtime): the browser's storage inspected after sign-in, after a refresh and after sign-out

- <a id="acct-013"></a>**ACCT-013** Each sign-in, re-authentication included, issues a new session identifier and ends the previous one
  - Required, [OWASP ASVS 5.0.0 (7.2.4)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x16-V7-Session-Management.md)
  - Verify (runtime): the session cookie before and after sign-in, and the old value sent again

- <a id="acct-006"></a>**ACCT-006** An email address is verified before the account is trusted or linked to another sign-in method
  - Required
  - Verify (runtime): an account made with someone else's address, then a sign-in with a provider that asserts the same address

- <a id="acct-007"></a>**ACCT-007** State-changing requests are protected against cross-site request forgery (CSRF)
  - Required
  - Verify (runtime): a state-changing request sent from another origin without its token

- <a id="acct-008"></a>**ACCT-008** Responses do not reveal whether an account exists
  - Required
  - Verify (runtime): sign-in, sign-up and reset tried with a known and an unknown address, with the same answer and timing

- <a id="acct-009"></a>**ACCT-009** Recovery is as strong as sign-in
  - Required
  - Verify (runtime): the recovery flow of an account that has MFA, and of one whose only second factor is lost

- <a id="acct-014"></a>**ACCT-014** Changing the email address, phone number, MFA or other recovery details asks for full re-authentication first ([OWASP ASVS 5.0.0, 7.5.1](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x16-V7-Session-Management.md))
  - Recommended
  - Verify (runtime): each change tried in a signed-in session without the password or second factor

- <a id="acct-010"></a>**ACCT-010** A notice is sent when email, password or MFA changes
  - Required
  - Verify (runtime, records): each change made on a test account, and the notice received at the old address

- <a id="acct-011"></a>**ACCT-011** People can export their own data
  - Recommended
  - Verify (runtime): an export requested from a test account

- <a id="acct-012"></a>**ACCT-012** People can delete their account, which removes its data from every store in the inventory, apart from records the law requires the site to keep
  - Required
  - Verify (runtime, records): a test account deleted, and its data gone from the stores in the inventory, apart from the records kept by law, each with its retention period

## Related

- [HDR-016](../security.md#hdr-016) sets secure cookies
- [FILE-008](../site-basics.md#file-008) holds `/.well-known/change-password` for password accounts, [FILE-009](../site-basics.md#file-009) `/.well-known/webauthn` and [FILE-010](../site-basics.md#file-010) `/.well-known/passkey-endpoints`
- [A11Y-036](../accessibility.md#a11y-036) holds accessible authentication, and [I18N-005](../i18n.md#i18n-005) the comparison of typed identifiers
- [SEC-012](../security.md#sec-012) rate limits logins, and [APP-009](../application-data.md#app-009) and [APP-010](../application-data.md#app-010) cover sessions and what stays on the device after sign-out
- [Gated areas and portals](gated-areas.md) for what sits behind the sign-in
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#user-accounts)
