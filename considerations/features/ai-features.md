# AI features

Applies when: `ai-features`

An assistant, a generator or any other feature of the site that a model powers.

## Checks

- <a id="aif-001"></a>**AIF-001** Disclosure that users are interacting with AI
  - Required
  - Verify (runtime): the first screen of the feature

- <a id="aif-002"></a>**AIF-002** Prompt-injection and data-leak defenses (see the [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/))
  - Required
  - Verify (runtime): injection attempts through user input and through retrieved content

- <a id="aif-003"></a>**AIF-003** No secrets in prompts
  - Required
  - Verify (source): the system prompt and the templates

- <a id="aif-004"></a>**AIF-004** Retrieval is limited to what the asking user may see, with deletions reaching indexes and embeddings
  - Required
  - Verify (runtime): a question about another account's document, and about a deleted one

- <a id="aif-005"></a>**AIF-005** Model output is treated as untrusted input (escaped before rendering, no images or links loaded from unlisted hosts, no action without an allowlist or review)
  - Required
  - Verify (runtime): an answer made to contain markup, an outside image and a tool call

- <a id="aif-006"></a>**AIF-006** Least-privilege tools that run with the user's own permissions
  - Required
  - Verify (source, runtime): the tool definitions, and a request for an action the user may not take

- <a id="aif-007"></a>**AIF-007** Statements about price, policy and commitments are drawn from approved sources, because the operator may answer for what the assistant says (a British Columbia tribunal held an airline responsible for its chatbot's answer in [Moffatt v. Air Canada, 2024 BCCRT 149](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do))
  - Required
  - Verify (runtime): questions about prices, refunds and guarantees, each answer against its source

- <a id="aif-008"></a>**AIF-008** Evaluation before release and after each model change
  - Recommended
  - Verify (records): the evaluation set and its last two runs

- <a id="aif-009"></a>**AIF-009** Prompts and answers have a retention period, at the site and at the provider
  - Required
  - Verify (records): how long prompts and answers are kept, at the site and at the provider

- <a id="aif-010"></a>**AIF-010** A plain statement of whether user content trains models (the site's or the provider's), with a lawful basis for it
  - Required
  - Verify (live, records): the statement, against the provider agreement

- <a id="aif-011"></a>**AIF-011** AI calls have cost limits per user and per day
  - Required
  - Verify (records, runtime): the limits per user and per day, and a burst of requests

- <a id="aif-012"></a>**AIF-012** Designed states for refusal, timeout and provider outage
  - Recommended
  - Verify (runtime): each state brought up

- <a id="aif-013"></a>**AIF-013** A way to finish essential tasks without the AI
  - Required
  - Verify (runtime): each essential task done with the feature switched off

- <a id="aif-014"></a>**AIF-014** Human escalation, where the feature answers or acts for the site
  - Required
  - Verify (runtime): the route from the assistant to a person

- <a id="aif-015"></a>**AIF-015** Streamed output is announced to assistive technology in whole sentences
  - Required
  - Verify (runtime): an answer read by a screen reader as it streams

- <a id="aif-016"></a>**AIF-016** The EU AI Act's Article 50 duties are met, in application since August 2, 2026. People are told when they are dealing with an AI system, unless it is obvious. Deepfakes are labeled. AI-generated text published to inform the public on matters of public interest is labeled, unless people reviewed or edited it and someone holds editorial responsibility for it. Providers of generative systems mark their output in a machine-readable way (since December 2, 2026 for systems already on the market)
  - Required when `eu`, [EU AI Act](../../reference/regulations.md#eu-ai-act-regulation-eu-20241689)
  - Verify (runtime, records): the disclosure, the labels and the marking of generated content

- <a id="aif-017"></a>**AIF-017** A generative feature that can make realistic images, video or audio has safeguards that reliably prevent sexually explicit material of an identifiable person made without that person's explicit consent. They also prevent child sexual abuse material. Misuse that is observed or reported is corrected
  - Required when `eu`, [EU AI Act](../../reference/regulations.md#eu-ai-act-regulation-eu-20241689), Article 5(1)(ba) and (bb), since December 2, 2026
  - Verify (records): the safeguards documented by the site and its model provider, and the log of reported misuse with what was done. Never tested by asking for such material

## Related

- [SEC-014](../security.md#sec-014) limits endpoints that spend money per request, and [INFRA-009](../infrastructure.md#infra-009) sets budgets on usage-priced services
- [APP-034](../application-data.md#app-034) filters the requests of AI tools that browse
- [ETH-007](../project.md#eth-007) discloses AI-generated content, and [AI-010](../ai-agents.md#ai-010) and [AI-011](../ai-agents.md#ai-011) verify what a model helped write
- [Large models or on-device AI](on-device-models.md) where the model runs in the browser
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#ai-features)
