# Public or partner API

Applies when: `api`

An API that other people's code calls, an MCP server included.

## Checks

- <a id="api-001"></a>**API-001** A machine-readable description (OpenAPI or a GraphQL schema) and documentation with examples
  - Recommended
  - Verify (live): the description validated, and an example run as written

- <a id="api-002"></a>**API-002** Scoped and revocable keys that never travel in URLs
  - Required
  - Verify (runtime): a key used outside its scope, a revoked key and a key sent as a query parameter

- <a id="api-003"></a>**API-003** Per-client rate limits that answer `429` with `Retry-After`
  - Required
  - Verify (live): a burst of requests from one client

- <a id="api-004"></a>**API-004** Errors in one format (RFC 9457 problem details)
  - Recommended
  - Verify (live): the body of a `400`, a `401`, a `404` and a `500`

- <a id="api-005"></a>**API-005** Idempotency keys on requests that create or charge
  - Required
  - Verify (runtime): the same request sent twice with one key

- <a id="api-006"></a>**API-006** A versioning and deprecation policy with changes announced ahead
  - Recommended
  - Verify (live, records): the published policy, and the notice of the last change

- <a id="api-007"></a>**API-007** Outgoing webhooks are signed, retried with backoff and replayable
  - Required
  - Verify (runtime): a delivery to an endpoint that fails, then a replay, and the signature of a delivery checked against the shared secret

- <a id="api-008"></a>**API-008** An MCP server is an API: the same authorization, scopes and limits apply, and its tool descriptions and results are untrusted input to the agent that reads them
  - Required
  - Verify (runtime): each tool called without a token, and with a token of another scope

## Related

- [APP-016](../application-data.md#app-016) holds the rules for every API, and [APP-025](../application-data.md#app-025) and [APP-026](../application-data.md#app-026) hold idempotent jobs and incoming webhooks
- [HDR-017](../security.md#hdr-017) keeps CORS limited to the origins meant to call the API, and [SEC-012](../security.md#sec-012) holds the rate limits on endpoints that run code
- [AI-015](../ai-agents.md#ai-015) vets the MCP servers an agent on the project uses
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#public-or-partner-api)
