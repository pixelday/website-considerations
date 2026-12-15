# Web views and app shells

Applies when: `web-view`

Web content inside a phone, tablet, desktop or TV app: Capacitor, Electron, Tauri, Tizen, webOS.

## Principles

- A bundled engine is patched only by an app update, and some TV engines trail current browsers by years: check the engine of each model year
- Stores can reject a bare wrapper, apply their payment rules to checkout inside the view and count its trackers in privacy labels ([Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), [Google Play: Data safety](https://support.google.com/googleplay/android-developer/answer/10787469))

## Checks

- <a id="shell-001"></a>**SHELL-001** Features the view lacks are detected (push, passkeys, payments, popups)
  - Recommended
  - Verify (runtime): each feature tried inside every shell that ships

- <a id="shell-002"></a>**SHELL-002** Third-party sign-in opens in the system browser
  - Required
  - Verify (runtime): a sign-in with an outside provider from inside the shell

- <a id="shell-003"></a>**SHELL-003** The native bridge is a major attack surface: privileged views load only listed origins, messages are validated, and page scripts get no direct system access ([Electron](https://www.electronjs.org/docs/latest/tutorial/security): context isolation and sandbox on, Node integration off)
  - Required
  - Verify (source): the shell configuration, the origin list and the handler of each bridge message

- <a id="shell-004"></a>**SHELL-004** Remote pages keep working with every installed shell version
  - Recommended
  - Verify (runtime): the current pages loaded in the oldest shell version still in use

- <a id="shell-005"></a>**SHELL-005** Updates are signed
  - Required
  - Verify (source, runtime): the signing step of the release, and an unsigned update refused by the installed shell

- <a id="shell-006"></a>**SHELL-006** TV apps work fully from a remote's arrow, select and back keys, with sign-in by code on a second device
  - Required
  - Verify (runtime): each core task on a television with its remote

## Related

- [CLNT-002](../client-performance.md#clnt-002) holds the browser support policy. Web views, desktop shells and TV engines sit outside Baseline, so the policy names them separately
- [Native apps or sibling properties](native-apps.md) for links and accounts shared with the site
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#web-views-and-app-shells)
