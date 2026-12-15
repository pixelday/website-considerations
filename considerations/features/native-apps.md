# Native apps or sibling properties

Applies when: `native-app`

Apps, sibling sites or marketplaces that share accounts, content or legal documents with the site.

## Checks

- <a id="napp-001"></a>**NAPP-001** Deep links open the app (`apple-app-site-association`, `assetlinks.json`) with a web fallback
  - Recommended
  - Verify (runtime): a link opened on a phone with the app installed, and on one without it

- <a id="napp-002"></a>**NAPP-002** An app banner only where the app serves the task better
  - Recommended
  - Verify (runtime): the pages that show the banner

- <a id="napp-003"></a>**NAPP-003** The pages app stores ask for are published: a privacy policy and support ([Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)). For an app that creates accounts, [Google Play](https://support.google.com/googleplay/android-developer/answer/13327111) also asks for a web page where people can request deletion. [Apple](https://developer.apple.com/support/offering-account-deletion-in-your-app/) asks for a way to start deletion within the app
  - Required
  - Verify (live): each page at the address given in the store listing

- <a id="napp-004"></a>**NAPP-004** Accounts and passkeys that are shared across domains and apps work on each (associated domains, and `/.well-known/webauthn` for origins outside the relying party ID's domain)
  - Required when `accounts`
  - Verify (runtime): a passkey made on the site and used in the app

- <a id="napp-005"></a>**NAPP-005** Cookie and session scope fits the domain plan (subdirectory, subdomain or separate domain)
  - Required
  - Verify (runtime): the `Domain` and `Path` of each cookie, against the plan

- <a id="napp-006"></a>**NAPP-006** Embedded sign-in and widgets are tested in browsers that block or partition cross-site cookies ([WebKit: Tracking Prevention](https://webkit.org/tracking-prevention/))
  - Required
  - Verify (runtime): the embedded flow in Safari and in a browser with third-party cookies blocked

- <a id="napp-007"></a>**NAPP-007** One set of design tokens, legal documents and consent records across products
  - Recommended
  - Verify (records): the shared source of each

## Related

- [FILE-012](../site-basics.md#file-012) holds the two association files, [FILE-009](../site-basics.md#file-009) `/.well-known/webauthn` and [FILE-013](../site-basics.md#file-013) `app-ads.txt` if the app shows programmatic ads
- [HDR-016](../security.md#hdr-016) sets the cookie attributes, and [PROJ-014](../project.md#proj-014) names the site's role among the other properties
- [Web views and app shells](web-views.md) where the app shows web content
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#native-apps-or-sibling-properties)
