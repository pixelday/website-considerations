# Decentralized or onion publishing

Applies when: `decentralized`

IPFS, Arweave, ENS, Tor onion services.

## Principles

- An onion service keeps its own server and headers
- Subdomain gateways isolate origins, but path gateways do not ([IPFS Docs: IPFS Gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/))
- A `<meta>` policy cannot carry `frame-ancestors`, `sandbox` or `report-uri` and has no report-only mode ([W3C: Content Security Policy Level 3](https://www.w3.org/TR/CSP3/)), so a gateway copy that relies on it has no framing protection and sends no violation reports, unless the gateway adds headers of its own

## Checks

- <a id="dweb-001"></a>**DWEB-001** The site records whether this is a mirror or the primary address
  - Recommended
  - Verify (records): the recorded decision

- <a id="dweb-002"></a>**DWEB-002** Content-addressed files cannot be recalled, so they carry no personal data or secrets
  - Required
  - Verify (source): the files to be published, searched for personal data and keys

- <a id="dweb-003"></a>**DWEB-003** A public gateway serves content-addressed files without the site's own response headers or server logic. The site cannot rely on the gateway's headers, so CSP moves to a `<meta>` tag. Links are relative. Forms, accounts and analytics that rely on a server need an HTTP service
  - Recommended
  - Verify (live): the site opened through a public gateway, with its policy, its links and its forms

- <a id="dweb-004"></a>**DWEB-004** Someone owns pinning and the keys that update names
  - Required
  - Verify (records): the owner, the pinning service and where the keys are kept

- <a id="dweb-005"></a>**DWEB-005** An onion mirror is announced with [`Onion-Location`](https://community.torproject.org/onion-services/advanced/onion-location/)
  - Recommended
  - Verify (live): `curl -sI` on the main site

## Related

- [HDR-001](../security.md#hdr-001) holds the policy the main site sends as a header
- [GOV-002](../launch-operate.md#gov-002) lists the keys and names in the expiry register
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#decentralized-or-onion-publishing)
