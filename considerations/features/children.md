# Children as audience

Applies when: `children`

Sites directed to children, or that know a user is a child. The [UK Children's code](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/services-covered-by-this-code/) reaches further: it covers any service likely to be accessed by children. Each design code sets its own test ([KIDS-002](#kids-002)).

## Checks

- <a id="kids-001"></a>**KIDS-001** COPPA as amended (compliance since April 22, 2026, adding separate parental consent for third-party disclosure that is not integral to the service, a written retention policy and a written security program)
  - Required when `us`, [COPPA](../../reference/regulations.md#coppa) (US)
  - Verify (records, runtime): the consent flow, the retention policy and the security program

- <a id="kids-002"></a>**KIDS-002** Age-appropriate design codes are followed where they apply
  - Required, the [design codes listed in Regulations and standards](../../reference/regulations.md#age-appropriate-design-codes-uk-and-us-states)
  - Verify (records): the codes in force in the markets served, and the assessment against each

- <a id="kids-003"></a>**KIDS-003** No profiling or targeted ads
  - Required
  - Verify (runtime): the ad and analytics requests on pages for children

## Related

- [LEGAL-015](../privacy-legal.md#legal-015) holds age assurance for age-restricted content or goods
- [Regulations and standards](../../reference/regulations.md) and [Radar and skipped](../../reference/radar.md) date the laws on children's privacy and online safety
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#children-as-audience)
