# AI and agents

AI meets a site in five roles: reader, visitor acting for a person, content producer, feature and builder.

## Principles

- Machine legibility is the same work as [Search and marketing](search-marketing.md) and [Accessibility](accessibility.md): content in the served HTML, semantic markup, structured data and stable URLs. Some agents act through the accessibility tree, so names, roles and states matter to them too

## Roles

- <a id="ai-001"></a>**AI-001** Each of the five roles is decided on purpose and revisited on the same cadence as the AI-crawler policy
  - Recommended
  - Verify (records): the decision recorded for each role, and the date it was last reviewed

## Reader

- <a id="ai-002"></a>**AI-002** An explicit AI-crawler policy exists (search, training, user-initiated fetches), set per class of crawler
  - Recommended
  - Verify (records, live): the written policy, against the served `robots.txt`

- <a id="ai-003"></a>**AI-003** `robots.txt` is only a request: where the policy blocks a crawler, the host or CDN refuses it too, and the two agree. Edge bot rules agree with `robots.txt`: blocked crawlers are refused. Tokens that only state a usage preference have no user agent to refuse
  - Recommended
  - Verify (live): `curl -A` with the user agent of each blocked crawler

- <a id="ai-004"></a>**AI-004** Where a CDN or host bot feature is on, allowed crawlers, share unfurlers and feed readers get `200` unchallenged
  - Recommended
  - Verify (live, records): real-crawler tools or bot logs. A spoofed user agent only tests user-agent rules

- <a id="ai-005"></a>**AI-005** Crawler load is cached and rate limited. On usage-priced hosting it is a bill
  - Recommended
  - Verify (records): the share of requests and of cost that crawlers account for, and the rate limit they meet

## Visitor

- <a id="ai-006"></a>**AI-006** Whether agents acting for a person are welcome is decided, and bot defenses, CAPTCHAs and terms of use match that decision
  - Recommended
  - Verify (records, runtime): the decision, and a core task attempted with an agent browser

- <a id="ai-007"></a>**AI-007** Core tasks can be completed through real links, buttons and labeled form fields
  - Recommended
  - Verify (runtime): each core task driven through the accessibility tree alone

- <a id="ai-008"></a>**AI-008** Agent browsers can look like ordinary browsers inside a signed-in session, so high-impact actions keep a confirmation step ([Anthropic: How Anthropic-hosted browsers identify themselves](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf))
  - Required when `accounts`
  - Verify (runtime): each purchase, deletion and change of credentials, with its confirmation step

## Content

- <a id="ai-009"></a>**AI-009** Each deliverable has a chosen workflow: human, model-assisted or hybrid. LLMs can help with planning, copy, translation and code. Appropriate image, audio, video and 3D tools can help with media. Briefs, review points and an accountable owner are defined
  - Recommended
  - Verify (records): the workflow, the reviewer and the owner noted for each deliverable

- <a id="ai-010"></a>**AI-010** Claims, rights, accessibility and audience fit are verified before release
  - Recommended
  - Verify (records): the review of each deliverable before release

- <a id="ai-011"></a>**AI-011** Testimonials, client logos, statistics and credentials are never invented
  - Required
  - Verify (records, live): the source of each testimonial, logo, statistic and credential on the site

- <a id="ai-012"></a>**AI-012** Private or client material goes to a model provider only under an agreement that covers it
  - Required
  - Verify (records): the agreement with each model provider, against the material sent

## Builder

These checks apply where AI agents work on the project.

- <a id="ai-013"></a>**AI-013** Project instructions (e.g. `AGENTS.md`) define agent scope, permitted actions, required reviews and the checks that must pass before work is reported done. Project instructions stay short: commands, constraints and what the code cannot show. Reference documents such as this one are loaded on demand, not pasted in
  - Recommended
  - Verify (source): the instructions file

- <a id="ai-014"></a>**AI-014** Agents work in isolated previews with scoped credentials and recoverable changes ([OWASP Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html))
  - Required
  - Verify (records): the environment and the credentials an agent session gets

- <a id="ai-015"></a>**AI-015** MCP servers and agent skills are vetted and pinned like any dependency
  - Required
  - Verify (source): the configured servers and skills, each with its source and pinned version

- <a id="ai-016"></a>**AI-016** An agent's destructive actions, spending, external communications and production releases need existing authorization or explicit approval. An accountable owner is named
  - Required
  - Verify (records): the permission settings of the agent, and the owner named in the instructions

- <a id="ai-017"></a>**AI-017** Commit attribution for AI help is a project decision
  - Recommended
  - Verify (records): the recorded decision, against recent commits

- <a id="ai-018"></a>**AI-018** When an agent's work ends, temporary credentials, preview deployments, test accounts and debug output are removed
  - Required
  - Verify (records, live): the tokens, preview deployments and test accounts that remain after the last piece of work

- <a id="ai-019"></a>**AI-019** Whatever an agent reads while it works (web pages, dependencies, issue text, tool output) is treated as data, not instructions
  - Required
  - Verify (source): the instructions file, and the permissions that stop fetched text from triggering actions

## AI crawler controls

Names as of December 2026. They change often, so check each vendor's own page: [OpenAI](https://developers.openai.com/api/docs/bots), [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler), [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers), [Google](https://developers.google.com/crawling/docs/google-extended), [Apple](https://support.apple.com/en-us/119829), [Meta](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers), [Amazon](https://developer.amazon.com/docs/amazonbot/amazonbot) and [Common Crawl](https://commoncrawl.org/ccbot). The policy of [AI-002](#ai-002) answers these four questions.

Allow search and user-fetch bots (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User)? `robots.txt` may not bind user-triggered fetchers: OpenAI says so for ChatGPT-User, Perplexity for Perplexity-User, Meta for Meta-ExternalFetcher and Amazon for Amzn-User. Blocking them takes an access rule at the server or the CDN.

Block training bots (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, Meta-ExternalAgent, Amazonbot, Bytespider) and Common Crawl's CCBot? `Google-Extended` and `Applebot-Extended` are `robots.txt` tokens, not crawlers, so a CDN rule cannot enforce them. `Google-Extended` also governs grounding in Google's generative AI products outside Search. Bytespider is named on the strength of third-party lists. BytePlus classes it as an AI crawler in its CDN documentation without saying what it collects for.

Stay in Google's AI Overviews and AI Mode? `Google-Extended` does not govern them. Search Console's [Search generative AI setting](https://support.google.com/webmasters/answer/16908024) (worldwide since August 31, 2026) removes a whole property from them and from Discover's AI features without affecting ranking elsewhere in Search. `nosnippet`, `data-nosnippet` and `max-snippet` limit them per page.

Stay in Bing's Copilot answers? Today robots meta values are the control: `noarchive` keeps a page out of Copilot answers, `nocache` limits them to URL, title and snippet, and `data-nosnippet` excludes marked passages. From February 1, 2027 Bing honors [separate AI Training and AI Grounding preferences](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) as it crawls. Both default to allow, and once Bing finds either on a site it disregards that site's `noarchive` and `nocache`. After March 1, 2027 it no longer reads the two old values for these purposes. A site that uses `noarchive` or `nocache` on December 15, 2026 can record a temporary grounding preference in Bing Webmaster Tools from that day. It holds for each page until Bing recrawls it or until September 30, 2027, whichever comes first.

## Related

- [AI features](features/ai-features.md) holds the AI feature role
- [ANLT-006](third-parties-analytics.md#anlt-006) measures AI crawlers apart from people, and AI referrals apart from other referrals
- Standards still forming are tracked in [Radar and skipped](../reference/radar.md)
- [FILE-001](site-basics.md#file-001) holds `robots.txt`, and [FILE-014](site-basics.md#file-014) holds `llms.txt`
- [ETH-007](project.md#eth-007) holds the disclosure of AI assistance, [REG-013](../reference/regulations.md#reg-013) the EU duty to label deepfakes and AI-generated text on matters of public interest, and [DSGN-005](content-design.md#dsgn-005) the quality criteria that apply to all output
- [Launch and operations](launch-operate.md) holds the cadence on which the AI-crawler policy and the five roles are reviewed
- [SEC-020](security.md#sec-020) confirms the packages an AI tool suggests
- Evidence for these checks: [Evidence: topic modules, part 2](../reference/evidence-topics-2.md#ai-and-agents)
