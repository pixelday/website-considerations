# User-generated content

Applies when: `ugc`

What people post, who may see it and what the law asks of the site that hosts it.

## Checks

- <a id="ugc-001"></a>**UGC-001** Terms license what users post and say whether it is used or licensed for AI training
  - Required
  - Verify (live): the clause in the terms

- <a id="ugc-002"></a>**UGC-002** Each post can be reported to moderators, who decide on each report
  - Required
  - Verify (runtime, records): a test post reported, and the decision taken on it

- <a id="ugc-003"></a>**UGC-003** People can appeal a moderation decision
  - Recommended
  - Verify (runtime): the appeal offered with a decision

- <a id="ugc-014"></a>**UGC-014** An online platform under the EU Digital Services Act gives the people its moderation decisions affect a free, electronic complaint system, open for at least six months from the day the person is told of the decision, unless the platform is a micro or small enterprise that is not a very large online platform
  - Required when `eu`, [EU Digital Services Act](../../reference/regulations.md#eu-digital-services-act), Article 20
  - Verify (runtime, records): a complaint lodged online and at no charge against a test decision, and the period the system stays open

- <a id="ugc-004"></a>**UGC-004** Tools for users to edit and delete what they posted
  - Required
  - Verify (runtime): a test post edited, then deleted

- <a id="ugc-005"></a>**UGC-005** A contributor can preview a post or an upload and amend it before it becomes public
  - Recommended
  - Verify (runtime): a test post with text and an image, previewed, changed and then published

- <a id="ugc-006"></a>**UGC-006** Tools for users to block or mute others and to export what they posted
  - Recommended
  - Verify (runtime): each tool used on a test account

- <a id="ugc-007"></a>**UGC-007** DMCA agent (US): to keep the safe harbor of the Digital Millennium Copyright Act, [section 512](https://copyright.gov/512/), a designated agent is registered with the Copyright Office and named on the site
  - Required when `us`
  - Verify (live, records): the agent named on the site and in the Copyright Office directory

- <a id="ugc-008"></a>**UGC-008** Anyone can report illegal content through a notice-and-action mechanism (EU)
  - Required when `eu`, [EU Digital Services Act](../../reference/regulations.md#eu-digital-services-act)
  - Verify (runtime): a notice sent through the mechanism, and the reasons given for the decision

- <a id="ugc-009"></a>**UGC-009** A service in scope of the UK Online Safety Act has its assessments on file. A service where users can only comment on or review the site's own content is exempt
  - Required when `uk`, [UK Online Safety Act](../../reference/regulations.md#uk-online-safety-act)
  - Verify (records): the assessments on file, with their dates

- <a id="ugc-010"></a>**UGC-010** Known child sexual abuse material is detected by hash matching where images or video are hosted, and reported as the law requires
  - Required
  - Verify (records): the matching service in use, and the reporting procedure

- <a id="ugc-011"></a>**UGC-011** On a covered platform, non-consensual intimate imagery is removed within 48 hours of a valid request, with reasonable efforts to find and remove known identical copies
  - Required when `us`, [US Take It Down Act](https://www.ftc.gov/business-guidance/resources/complying-take-it-down-act)
  - Verify (records, runtime): the request route, and the time taken on a test request

- <a id="ugc-012"></a>**UGC-012** [`rel="ugc"`](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) on user links
  - Recommended
  - Verify (source): the markup of a posted link

- <a id="ugc-013"></a>**UGC-013** Hidden instructions aimed at visitors' AI agents are treated as abuse
  - Required
  - Verify (live, records): the rule in the terms or the moderation policy

## Related

- [PAGE-005](../site-basics.md#page-005) holds the terms page, and [LEGAL-012](../privacy-legal.md#legal-012) the explicit acceptance of terms
- [APP-033](../application-data.md#app-033) sanitizes uploaded SVG and HTML, [APP-030](../application-data.md#app-030) to [APP-032](../application-data.md#app-032) hold the other rules for file uploads, and [CONT-014](../content-design.md#cont-014) sanitizes rendered HTML
- [ETH-005](../project.md#eth-005) keeps the site's own pages free of hidden instructions aimed at visitors' AI agents
- [Regulations and standards](../../reference/regulations.md) dates the duties of the Digital Services Act, the Online Safety Act and the Take It Down Act
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#user-generated-content)
