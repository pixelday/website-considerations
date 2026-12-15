# Regulations and standards

As of December 2026. A lookup of what most often binds a website in the EU, UK, US and Canada, with pointers to a few other markets. It is not legal advice and not a complete list, and other countries have their own rules. Confirm scope with counsel for the markets served.

Each entry says when a regime applies and lists what it asks of a site, one duty to a line. Tags names the scoping answers that usually bring it. Checks names the checks that carry what it asks, here or in another module. A check rests on a regime only as far as that regime applies to you.

## Accessibility law and standards

### WCAG 2.2 AA (ISO/IEC 40500:2025)

- Applies when: Recommended build target, separate from the legal minimum
- Asks of the site:
  - All applicable A and AA criteria
  - Any further criteria or documentation the governing law or contract asks for
- Checks: [A11Y-001](../considerations/accessibility.md#a11y-001), and the rest of [Accessibility](../considerations/accessibility.md)
- Sources: [W3C: Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), [W3C Web Accessibility Initiative: WCAG 2 Overview](https://www.w3.org/WAI/standards-guidelines/wcag/)

### European Accessibility Act

- Applies when: Consumer e-commerce, banking, e-books, electronic communications, access to audiovisual media services and the websites, apps and ticketing of air, bus, rail and waterborne passenger transport other than urban, suburban and regional transport, in the EU since June 28, 2025. Microenterprises that provide services are exempt
- Asks of the site:
  - The accessibility requirements of Annex I. EN 301 549 is the usual way to meet them, and v4.1.1 gives a presumption of conformity once the EU Official Journal cites it
  - The service information of Annex V
- Tags: `eu`
- Checks: [A11Y-001](../considerations/accessibility.md#a11y-001), [PAGE-013](../considerations/site-basics.md#page-013)
- Sources: [EUR-Lex: Directive (EU) 2019/882](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32019L0882), [European Commission: AccessibleEU: European accessibility standard EN 301 549 has been updated](https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en)

### EN 301 549

- Applies when: ICT accessibility requirements relevant to EU accessibility rules
- Asks of the site:
  - The edition that the EU Official Journal cites for the law that applies. v3.2.1 is the one cited for the Web Accessibility Directive
  - v4.1.1 (WCAG 2.2) was published in September 2026. Once cited, it gives a presumption of conformity with both the European Accessibility Act and the Web Accessibility Directive
- Tags: `eu`
- Checks: [A11Y-001](../considerations/accessibility.md#a11y-001)
- Sources: [European Commission: AccessibleEU: European accessibility standard EN 301 549 has been updated](https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en), [European Commission: Web Accessibility Directive: standards and harmonisation](https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation)

### EU Web Accessibility Directive, UK public sector regulations

- Applies when: Public sector bodies
- Asks of the site:
  - EN 301 549 v3.2.1 in the EU, which builds on WCAG 2.1 AA and adds requirements beyond it
  - WCAG 2.2 AA in the UK
  - An accessibility statement on the model each regime sets, with a feedback route and a link to the enforcement procedure
- Tags: `public-sector`, with `eu` or `uk`
- Checks: [A11Y-001](../considerations/accessibility.md#a11y-001), [PAGE-006](../considerations/site-basics.md#page-006)
- Sources: [EUR-Lex: Directive (EU) 2016/2102](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016L2102), [European Commission: Web Accessibility Directive: standards and harmonisation](https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation), [legislation.gov.uk: The Public Sector Bodies (Websites and Mobile Applications) (No. 2) Accessibility Regulations 2018](https://www.legislation.gov.uk/uksi/2018/952/regulation/4), [legislation.gov.uk: same Regulations, regulation 8](https://www.legislation.gov.uk/uksi/2018/952/regulation/8), [GOV.UK: Understanding accessibility requirements for public sector bodies](https://www.gov.uk/guidance/accessibility-requirements-for-public-sector-websites-and-apps)

### ADA Title II

- Applies when: US state and local government
- Asks of the site:
  - WCAG 2.1 AA by April 26, 2027 for a population of 50,000 or more
  - WCAG 2.1 AA by April 26, 2028 for smaller entities and special districts
- Tags: `us`, `public-sector`
- Checks: [A11Y-001](../considerations/accessibility.md#a11y-001)
- Sources: [ADA.gov: First steps toward complying with the Title II web and mobile application accessibility rule](https://www.ada.gov/resources/web-rule-first-steps/), [Federal Register: Extension of compliance dates, interim final rule of April 20, 2026](https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web)

### ADA Title III

- Applies when: US businesses open to the public
- Asks of the site:
  - No technical rule. The Department of Justice has no regulation that sets detailed standards, and it names WCAG and the Section 508 Standards as helpful guidance
  - A Department settlement has set WCAG 2.0 AA as the measure, and a court can order WCAG conformance as a remedy
- Tags: `us`, `business`
- Checks: [A11Y-001](../considerations/accessibility.md#a11y-001)
- Sources: [ADA.gov: Guidance on web accessibility and the ADA](https://www.ada.gov/resources/web-guidance/), [ADA.gov archive: Settlement agreement with Ahold U.S.A. and Peapod](https://archive.ada.gov/peapod_sa.htm), [U.S. Court of Appeals for the Ninth Circuit: Robles v. Domino's Pizza (2019)](https://cdn.ca9.uscourts.gov/datastore/opinions/2019/01/15/17-55504.pdf)

### Section 508

- Applies when: US federal agencies and their suppliers
- Asks of the site:
  - WCAG 2.0 AA
  - From suppliers, an Accessibility Conformance Report (ACR), usually on the VPAT template, whose use is not required
- Tags: `us`, `public-sector`
- Checks: [A11Y-001](../considerations/accessibility.md#a11y-001), [A11Y-009](../considerations/accessibility.md#a11y-009)
- Sources: [U.S. Access Board: Revised 508 Standards and 255 Guidelines](https://www.access-board.gov/ict/), [Section508.gov: Accessibility Conformance Report (ACR) and VPAT FAQ](https://www.section508.gov/sell/acr-vpat-faq/)

### Section 504 (HHS rule)

- Applies when: Recipients of HHS funding, which include health care providers of all sizes
- Asks of the site:
  - WCAG 2.1 AA by May 11, 2027 for 15 or more employees
  - WCAG 2.1 AA by May 10, 2028 for fewer
- Tags: `us`, `regulated-sector`
- Checks: [A11Y-001](../considerations/accessibility.md#a11y-001)
- Sources: [Federal Register: Extension of compliance dates, interim final rule of May 11, 2026](https://www.federalregister.gov/documents/2026/05/11/2026-09266/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web), [U.S. Department of Health and Human Services: HHS' Office for Civil Rights extends web and mobile accessibility compliance deadline](https://www.hhs.gov/press-room/hhs-extends-mobile-and-web-accessibility-deadline.html)

### AODA, Accessible Canada Act

- Applies when: Ontario public sector and organizations with 50 or more employees in Ontario (AODA). Federally regulated organizations (ACA)
- Asks of the site:
  - WCAG 2.0 AA for public websites and for web content posted after January 1, 2012, except live captions (1.2.4) and prerecorded audio description (1.2.5) (AODA)
  - A published accessibility plan and published progress reports (ACA)
  - A description on the website of how feedback on accessibility is received (ACA). Organizations with 9 or fewer employees are exempt from this duty and the one above
  - CAN/ASC-EN 301 549 for web pages created or updated once the regulations registered on December 5, 2025 apply: from December 5, 2027 for the federal public sector (ACA)
  - The same from December 5, 2028 for federally regulated private-sector entities with 100 or more employees (ACA)
- Tags: `canada`
- Checks: [A11Y-001](../considerations/accessibility.md#a11y-001), [PAGE-006](../considerations/site-basics.md#page-006), [REG-014](#reg-014)
- Sources: [Government of Ontario: O. Reg. 191/11: Integrated Accessibility Standards](https://www.ontario.ca/laws/regulation/110191), [Government of Ontario: How to make websites accessible](https://www.ontario.ca/page/how-make-websites-accessible), [Government of Canada: Summary of the Accessible Canada Regulations](https://www.canada.ca/en/employment-social-development/programs/accessible-canada/regulations-summary-act.html), [Canada Gazette, Part II: Regulations Amending the Accessible Canada Regulations: SOR/2025-255](https://gazette.gc.ca/rp-pr/p2/2025/2025-12-17/html/sor-dors255-eng.html), [Accessibility Standards Canada: Summary: CAN/ASC-EN 301 549:2024](https://accessible.canada.ca/standards-and-technical-guides/standards-and-technical-guides-database/summary-can-asc-en-301-5492024-accessibility-requirements-ict-products-and-services-en-301-5492021-idt)

- <a id="reg-014"></a>**REG-014** A federally regulated organization in Canada with 10 or more employees publishes its accessibility plan and its progress reports, and describes on its website how it receives feedback on accessibility
  - Required when `canada`, Accessible Canada Act
  - Verify (live): the plan, the latest progress report and the description of the feedback process, each reachable on the site

## Privacy and data protection

### GDPR, UK GDPR

- Applies when: The organization is established in the EU or UK, or it offers goods or services to people there or monitors their behavior there
- Asks of the site:
  - A lawful basis for each processing purpose
  - Notice
  - Data-subject rights
  - Processor agreements
  - A basis for transfers
- Tags: `personal-data`, with `eu` or `uk`
- Checks: [PRIV-001](../considerations/privacy-legal.md#priv-001), [PRIV-004](../considerations/privacy-legal.md#priv-004), [PRIV-026](../considerations/privacy-legal.md#priv-026), [PRIV-027](../considerations/privacy-legal.md#priv-027), [PRIV-031](../considerations/privacy-legal.md#priv-031), [PRIV-032](../considerations/privacy-legal.md#priv-032)
- Sources: [EUR-Lex: Regulation (EU) 2016/679](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016R0679), [legislation.gov.uk: Regulation (EU) 2016/679 as it applies in the UK (UK GDPR), Article 3](https://www.legislation.gov.uk/eur/2016/679/article/3), [European Data Protection Board: Guidelines 3/2018 on the territorial scope of the GDPR](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_3_2018_territorial_scope_after_public_consultation_en_1.pdf)

### ePrivacy Directive, UK PECR

- Applies when: Anything is stored on or read from a device in the EU or UK
- Asks of the site:
  - Consent before non-essential storage or access
  - In the UK since February 5, 2026, no consent for storage or access whose sole purpose is statistics to improve the service, where what it collects is shared only with those who help make the improvements
  - In the UK since the same date, no consent for storage or access whose sole purpose is adapting the site's appearance or function to the user
  - For both UK exceptions, clear information and a simple, free way to object
- Tags: `eu` or `uk`
- Checks: [PRIV-007](../considerations/privacy-legal.md#priv-007), [PRIV-009](../considerations/privacy-legal.md#priv-009), [MKT-008](../considerations/search-marketing.md#mkt-008)
- Sources: [EUR-Lex: Directive 2002/58/EC (consolidated December 19, 2009)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02002L0058-20091219), [legislation.gov.uk: The Privacy and Electronic Communications (EC Directive) Regulations 2003, Schedule A1](https://www.legislation.gov.uk/uksi/2003/2426/schedule/A1), [Information Commissioner's Office: What are the exceptions?](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/)

### CCPA as amended by CPRA

- Applies when: For-profit businesses over California's thresholds
- Asks of the site:
  - Notice at collection
  - Where personal information is sold or shared, a "Do Not Sell or Share My Personal Information" link. The Alternative Opt-out Link or frictionless processing of opt-out preference signals may take its place. The Notice of Right to Opt-out is given in every case
  - Where personal information is sold or shared, GPC honored
  - Since January 1, 2026, the opt-out status shown on the site
- Tags: `us`, `commercial`, `personal-data`
- Checks: [REG-001](#reg-001), [PRIV-018](../considerations/privacy-legal.md#priv-018)
- Sources: [California Department of Justice: California Consumer Privacy Act (CCPA)](https://oag.ca.gov/privacy/ccpa), [California Privacy Protection Agency: California Consumer Privacy Act Regulations, effective January 1, 2026](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf)

- <a id="reg-001"></a>**REG-001** For-profit businesses over California's thresholds give notice at collection. Where personal information is sold or shared, the site offers a "Do Not Sell or Share My Personal Information" link, the Alternative Opt-out Link or frictionless processing of opt-out preference signals, with the Notice of Right to Opt-out
  - Required when `us` and `commercial` and `personal-data`, CCPA as amended by CPRA (California)
  - Verify (live, runtime): the notice at each point where data is collected, and the link in the footer or the signal honored on a visit that sends one

### CalOPPA

- Applies when: Commercial sites that collect personally identifiable information from Californians
- Asks of the site:
  - A conspicuously posted privacy policy with its effective date
  - How the site responds to Do Not Track signals, where it collects personally identifiable information about a person's activity over time and across third-party sites
  - Whether other parties may collect such information when people use the site
- Tags: `us`, `commercial`, `personal-data`
- Checks: [REG-002](#reg-002), [PAGE-004](../considerations/site-basics.md#page-004)
- Sources: [California Department of Justice: How to Read a Privacy Policy](https://oag.ca.gov/privacy/facts/online-privacy/privacy-policy), [California Department of Justice: Making Your Privacy Practices Public (May 2014)](https://oag.ca.gov/sites/all/files/agweb/pdfs/cybersecurity/making_your_privacy_practices_public.pdf), [California Legislative Information: Business and Professions Code, Section 22575](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=BPC&sectionNum=22575)

- <a id="reg-002"></a>**REG-002** A conspicuous privacy policy with an effective date. Where the site collects personally identifiable information about a person's activity over time and across third-party sites, the policy says how it responds to Do Not Track signals
  - Required when `us` and `commercial` and `personal-data`, CalOPPA (California)
  - Verify (live): the privacy policy, its date and its statement on Do Not Track

### Other US state privacy laws

- Applies when: A growing list of states, each with its own thresholds and effective dates
- Asks of the site:
  - Opt-out of sale, of targeted advertising and of profiling for decisions with legal or similarly significant effects
  - GPC honored where the law requires it (California, Colorado, Connecticut and others)
  - Opt-in for sensitive data in most: 15 of the states whose laws the Consumer Financial Protection Bureau surveyed in November 2024
  - Washington's My Health My Data Act covers consumer health data at any size
- Tags: `us`, `personal-data`
- Checks: [REG-003](#reg-003), [PRIV-018](../considerations/privacy-legal.md#priv-018), [PRIV-023](../considerations/privacy-legal.md#priv-023)
- Sources: [Colorado Attorney General: Universal Opt-Out and the Colorado Privacy Act](https://coag.gov/opt-out/), [Connecticut Attorney General: The Connecticut Data Privacy Act](https://portal.ct.gov/ag/sections/privacy/the-connecticut-data-privacy-act), [Consumer Financial Protection Bureau: State Consumer Privacy Laws and the Monetization of Consumer Financial Data (November 2024)](https://files.consumerfinance.gov/f/documents/cfpb_state-privacy-laws-report_2024-11.pdf), [Washington State Office of the Attorney General: Protecting Washingtonians' personal health data and privacy](https://www.atg.wa.gov/protecting-washingtonians-personal-health-data-and-privacy)

- <a id="reg-003"></a>**REG-003** In the states whose laws ask for them: opt-out of sale, targeted ads and profiling for decisions with legal or similarly significant effects, plus opt-in for sensitive data
  - Required when `us` and `personal-data`, the privacy laws of the US states served
  - Verify (live, runtime): the opt-out control and what stops after it, and the consent step before sensitive data is collected

### HIPAA

- Applies when: US covered entities and their business associates
- Asks of the site:
  - No third-party trackers that disclose protected health information on pages that handle patient data (portals, logins, appointment forms), unless the HIPAA Privacy Rule permits the disclosure and a business associate agreement is in place, or the patient has given a HIPAA authorization
  - A BAA alone is not enough, and a cookie banner is not an authorization
  - A court vacated one part of the HHS guidance on June 20, 2024: that linking an IP address to a visit to a public page about a health condition or a provider is enough to trigger HIPAA
- Tags: `us`, `regulated-sector`
- Checks: [REG-004](#reg-004)
- Sources: [U.S. Department of Health and Human Services: Use of online tracking technologies by HIPAA covered entities and business associates](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/hipaa-online-tracking/index.html)

- <a id="reg-004"></a>**REG-004** No third-party trackers that disclose protected health information on pages that handle patient data (portals, logins, appointment forms), unless the HIPAA Privacy Rule permits the disclosure and a business associate agreement is in place, or the patient has given a HIPAA authorization. A BAA alone is not enough, and a cookie banner is not an authorization
  - Required when `us` and `regulated-sector`, HIPAA (US)
  - Verify (runtime, records): the third-party requests on each such page, and the agreement with each vendor that receives them

### COPPA

- Applies when: Sites and services directed to children under 13, or that know they collect personal information from a child under 13
- Asks of the site:
  - Verifiable parental consent before a child's personal information is collected, used or disclosed
  - Separate consent for disclosure to third parties, unless the disclosure is integral to the site or service
  - A written retention policy
  - A written security program
- Tags: `us`, `children`
- Checks: [KIDS-001](../considerations/features/children.md#kids-001)
- Sources: [Federal Register: Children's Online Privacy Protection Rule, final rule of April 22, 2025](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule)

### Age-appropriate design codes (UK and US states)

- Applies when: Online services likely to be accessed by children, which in the UK means anyone under 18. Each US state law sets its own scope
- Asks of the site:
  - Conformance with the code that applies
  - In the UK, the 15 standards of the Age appropriate design code (the Children's code). Since September 2, 2021 the Information Commissioner takes the code into account when judging whether a service meets data protection law
  - Maryland (since October 1, 2024), South Carolina (since February 5, 2026) and Nebraska (with penalties since July 1, 2026) have design code laws in force
  - Vermont's takes effect on January 1, 2027, as does California's replacement for its 2022 Act
  - Some of these laws have been challenged in court, so confirm their status
- Tags: `children`, with `uk` or `us`
- Checks: [KIDS-002](../considerations/features/children.md#kids-002)
- Sources: [Information Commissioner's Office: Age appropriate design: a code of practice for online services](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/), [Maryland General Assembly: HB 603 (2024), Maryland Kids Code](https://mgaleg.maryland.gov/mgawebsite/Legislation/Details/hb0603?ys=2024RS), [South Carolina Legislature: H. 3431 (2025-2026)](https://www.scstatehouse.gov/sess126_2025-2026/bills/3431), [Nebraska Legislature: Revised Statutes 87-1309](https://nebraskalegislature.gov/laws/statutes.php?statute=87-1309), [Vermont General Assembly: 9 V.S.A. § 2449a](https://legislature.vermont.gov/statutes/section/09/062/02449a), [California Legislative Information: AB-2246 (2025-2026)](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB2246)

### CIPA, VPPA and other US wiretap and video laws

- Applies when: Session replay, chat tools or pixels that let a third party read what a person types or says or learn which videos a person watched
- Asks of the site:
  - Consent before a third-party tool records a session or a chat, under state wiretap laws such as California's. Its Section 631 reaches eavesdropping by a third party, not recording by a party to the conversation
  - For a business that rents, sells or delivers prerecorded video: informed, written consent before it discloses which videos an identifiable person requested (VPPA)
  - That consent is on a form separate from other legal or financial terms, given each time or for up to two years, with a clear way to withdraw it (VPPA)
- Tags: `us`
- Checks: [ANLT-008](../considerations/third-parties-analytics.md#anlt-008), [REG-015](#reg-015)
- Sources: [Office of the Law Revision Counsel: 18 U.S.C. 2710, Wrongful disclosure of video tape rental or sale records](https://uscode.house.gov/us/usc/t18/s2710/), [California Legislative Information: Penal Code, Section 631](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=PEN&sectionNum=631), [U.S. Court of Appeals for the Ninth Circuit: In re Facebook, Inc. Internet Tracking Litigation (2020)](https://cdn.ca9.uscourts.gov/datastore/opinions/2020/04/09/17-17486.pdf)

- <a id="reg-015"></a>**REG-015** Where the site is in the business of delivering prerecorded video to people in the US, no pixel or other disclosure tells a third party which videos an identifiable person requested, unless the person gave informed, written consent on a form separate from other terms and can withdraw it. The law's other exceptions still apply
  - Required when `us` and `video`, VPPA (18 U.S.C. 2710)
  - Verify (runtime, records): the requests a video page sends to third parties for a signed-in visitor, and the consent record with its withdrawal route

### PIPEDA and Quebec Law 25 (Canada), LGPD (Brazil), Privacy Act (Australia), DPDP Act (India, main duties from 2027, see [Radar and skipped](radar.md)), PIPL (China), FADP (Switzerland)

- Applies when: Each law sets its own reach. PIPEDA covers personal information handled in commercial activity, except where a province's own private-sector law applies, as Quebec's does to personal information handled in carrying on an enterprise. The LGPD, the DPDP Act and the PIPL reach processing abroad that offers goods or services to people in the country. The LGPD and the PIPL also reach processing of data about people there. The FADP reaches anything that has an effect in Switzerland. Australia's Act covers organizations with an Australian link and exempts most businesses with an annual turnover of AUD 3 million or less
- Asks of the site:
  - Notice and local transfer rules
  - Consent or another legal basis where the law asks for one: for most processing in Canada, Quebec, Brazil and China, and for sensitive data and some other uses in Australia
  - In Switzerland, consent where it is needed is explicit for sensitive data and for high-risk profiling
  - In Quebec, before personal information is collected with technology that can identify, locate or profile the person, the person is told of the technology and how to activate those functions. The Commission d'accès à l'information reads this to mean the functions are off until the person turns them on (section 8.1)
  - In Quebec, the privacy settings of a product or service offered to the public are at their most protective by default, cookie settings aside (section 9.1)
  - In Quebec, a privacy impact assessment for a project to acquire, develop or overhaul an information system or electronic service delivery system that handles personal information (section 3.3)
- Tags: `personal-data`, with `canada`, `ch` or another of those markets
- Checks: [PRIV-001](../considerations/privacy-legal.md#priv-001), [PRIV-004](../considerations/privacy-legal.md#priv-004), [PRIV-026](../considerations/privacy-legal.md#priv-026), [PRIV-033](../considerations/privacy-legal.md#priv-033), [PRIV-034](../considerations/privacy-legal.md#priv-034)
- Sources: [Office of the Privacy Commissioner of Canada: PIPEDA fair information principles](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/p_principle/), [Office of the Privacy Commissioner of Canada: Questions and Answers regarding the application of PIPEDA, Alberta and British Columbia's Personal Information Protection Acts](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/r_o_p/02_05_d_26/), [LégisQuébec: Act respecting the protection of personal information in the private sector (chapter P-39.1)](https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1), [Commission d'accès à l'information du Québec: Collecte de renseignements personnels](https://www.cai.gouv.qc.ca/protection-renseignements-personnels/information-entreprises-privees/collecte-renseignements-personnels_entreprises), [Presidência da República: Lei nº 13.709 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), [Federal Register of Legislation (Australia): Privacy Act 1988](https://www.legislation.gov.au/C2004A03712/latest/text), [Ministry of Electronics and Information Technology (India): Digital Personal Data Protection Act, 2023](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf), [Ministry of Electronics and Information Technology (India): Digital Personal Data Protection Rules, 2025](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf), [National People's Congress: Personal Information Protection Law of the People's Republic of China](http://en.npc.gov.cn.cdurl.cn/2021-12/29/c_694559.htm), [Fedlex: Federal Act on Data Protection (FADP)](https://www.fedlex.admin.ch/eli/cc/2022/491/en)

## Consumer and commerce

### EU consumer law (Consumer Rights Directive as amended, Omnibus Directive, GPSR)

- Applies when: Selling to consumers in the EU
- Asks of the site:
  - Pre-contract information and an order button that names the obligation to pay
  - Delivery restrictions and accepted means of payment shown by the start of ordering
  - Since June 19, 2026, where the consumer has a right of withdrawal from a contract made online: a withdrawal function, a labeled control, prominent throughout the withdrawal period, ending in a confirmation and an acknowledgment on a durable medium
  - Beside an announced price reduction, the lowest price of at least the prior 30 days. Member States may set other rules for goods that spoil quickly, for products on the market for less than 30 days and for reductions that grow step by step
  - Where the store gives access to consumer reviews, whether and how it checks that they come from people who used or bought the product
  - On each listing, the manufacturer's name and contact details, the EU responsible person as well where the manufacturer is outside the EU, a picture and other product identification and warnings (GPSR)
  - Since September 27, 2026, for goods, the harmonized notice on the legal guarantee
  - Since September 27, 2026, no generic environmental claims without recognized excellent environmental performance
- Tags: `eu`, `shop`
- Checks: [REG-005](#reg-005) to [REG-011](#reg-011), [SHOP-003](../considerations/features/ecommerce.md#shop-003), [SHOP-004](../considerations/features/ecommerce.md#shop-004), [SHOP-007](../considerations/features/ecommerce.md#shop-007), [SHOP-015](../considerations/features/ecommerce.md#shop-015)
- Sources: [EUR-Lex: Directive 2011/83/EU on consumer rights (consolidated September 27, 2026)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02011L0083-20260927), [EUR-Lex: Directive 2005/29/EC on unfair commercial practices (consolidated September 27, 2026)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02005L0029-20260927), [EUR-Lex: Directive 98/6/EC on price indications (consolidated May 28, 2022)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A01998L0006-20220528), [EUR-Lex: Regulation (EU) 2023/988 on general product safety](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023R0988), [EUR-Lex: Directive (EU) 2024/825](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32024L0825)

- <a id="reg-005"></a>**REG-005** Pre-contract information and an order button that names the obligation to pay
  - Required when `eu` and `shop`, EU consumer law
  - Verify (runtime): the last step of checkout

- <a id="reg-006"></a>**REG-006** Where the consumer has a right of withdrawal, a withdrawal function: a labeled control, prominent throughout the withdrawal period, ending in a confirmation and an acknowledgment on a durable medium
  - Required when `eu` and `shop`, EU consumer law, since June 19, 2026
  - Verify (runtime, records): a test order withdrawn through the control, and the acknowledgment received

- <a id="reg-007"></a>**REG-007** The lowest price of at least the prior 30 days beside an announced price reduction
  - Required when `eu` and `shop`, EU consumer law
  - Verify (runtime, records): a reduced product, against its price history

- <a id="reg-008"></a>**REG-008** Where the store gives access to consumer reviews, it says whether and how it checks that they come from people who used or bought the product
  - Required when `eu` and `shop`, EU consumer law
  - Verify (live): the statement beside the reviews

- <a id="reg-009"></a>**REG-009** The manufacturer's name and contact details, the EU responsible person as well where the manufacturer is outside the EU, a picture and other product identification and warnings on each listing
  - Required when `eu` and `shop`, General Product Safety Regulation (GPSR)
  - Verify (live): a sample of product listings

- <a id="reg-010"></a>**REG-010** The harmonized legal guarantee notice, where the store sells goods
  - Required when `eu` and `shop`, EU consumer law, since September 27, 2026
  - Verify (live): the notice where the store presents its goods

- <a id="reg-011"></a>**REG-011** No generic environmental claims without recognized excellent environmental performance
  - Required when `eu` and `shop`, EU consumer law, since September 27, 2026
  - Verify (live, records): each environmental claim on the site, and the evidence behind it

### EU Geo-blocking Regulation (Regulation (EU) 2018/302)

- Applies when: Selling goods or services to customers in another EU country than the trader's. Purely domestic sales and the services that Article 2(2) of the Services Directive leaves out are outside it
- Asks of the site:
  - No blocking or limiting of access because of a customer's nationality, place of residence or place of establishment
  - No redirection to another version of the site for those reasons without the customer's explicit consent, and the version first sought stays easily accessible
  - Neither rule applies where blocking or redirection is needed to comply with the law
- Tags: `eu`, `shop`
- Checks: [I18N-008](../considerations/i18n.md#i18n-008)
- Sources: [EUR-Lex: Regulation (EU) 2018/302 on unjustified geo-blocking](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32018R0302)

### UK DMCC Act 2024, US FTC rules, ROSCA and state auto-renewal laws

- Applies when: Selling to consumers in the UK or US
- Asks of the site:
  - No fake reviews and no undisclosed incentives. In the US, a connection between a reviewer and the seller that could affect the review's weight is disclosed where consumers would not expect it
  - Headline prices that include unavoidable fees in the UK and California, and for US live-event tickets and short-term lodging
  - California leaves government taxes and fees and reasonable shipping out of the headline price, and exempts the mandatory fees of restaurants and other food sellers shown wherever prices are
  - Clear renewal terms, express consent, renewal reminders where required and online cancellation
  - The UK subscription rules apply to contracts entered into on or after January 1, 2027
  - In the US a court vacated the FTC's click-to-cancel amendments on July 8, 2025. The rule the FTC restored on February 12, 2026 covers only prenotification plans for goods, in which the subscriber must decline each selection
  - Federal law (ROSCA) asks for clear terms, express informed consent and a simple way to stop recurring charges. State laws such as California's ask for more
- Tags: `shop`, with `uk` or `us`
- Checks: [MKT-009](../considerations/search-marketing.md#mkt-009), [MKT-010](../considerations/search-marketing.md#mkt-010), [SHOP-001](../considerations/features/ecommerce.md#shop-001), [SUBS-001](../considerations/features/subscriptions.md#subs-001), [SUBS-002](../considerations/features/subscriptions.md#subs-002), [SUBS-006](../considerations/features/subscriptions.md#subs-006)
- Sources: [legislation.gov.uk: Digital Markets, Competition and Consumers Act 2024, Part 4](https://www.legislation.gov.uk/ukpga/2024/13/part/4), [GOV.UK: Subscription contracts rules, guidance](https://assets.publishing.service.gov.uk/media/6b198c6032c9f5eec411ecb6/subscription-contracts-rules-guidance.pdf), [Federal Trade Commission: The Consumer Reviews and Testimonials Rule: Questions and Answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers), [GovInfo: 16 CFR 255.5, Disclosure of material connections](https://www.govinfo.gov/content/pkg/CFR-2024-title16-vol1/xhtml/CFR-2024-title16-vol1-sec255-5.html), [eCFR: 16 CFR Part 464, Rule on Unfair or Deceptive Fees](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-464), [Federal Register: Revision of the Negative Option Rule, final rule of February 12, 2026](https://www.federalregister.gov/documents/2026/02/12/2026-02866/revision-of-the-negative-option-rule-withdrawal-of-the-cars-rule-removal-of-the-non-compete-rule-to), [eCFR: 16 CFR Part 425, Use of Prenotification Negative Option Plans](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-425), [Office of the Law Revision Counsel: 15 U.S.C. 8403, Negative option marketing on the Internet](https://uscode.house.gov/us/usc/t15/s8403/), [California Legislative Information: Business and Professions Code, Section 17602](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17602&lawCode=BPC), [California Department of Justice: SB 478, Hidden Fees](https://oag.ca.gov/hiddenfees)

### Provider identification (EU e-Commerce Directive Article 5, UK Electronic Commerce Regulations 2002 regulation 6, Germany DDG § 5 and MStV § 18, Austria ECG § 5 and MedienG § 25, Switzerland UWG Article 3)

- Applies when: Commercial sites serving those markets. In Germany also any site that does not serve only personal or family purposes, and in Austria every website
- Asks of the site:
  - An imprint that is easily, directly and permanently accessible, in practice linked from every page
  - The legal name, the address and direct contact, an email address included
  - The supervisory authority where the trade is regulated, and register and VAT numbers where the provider has them
  - Switzerland asks only for identity and a contact address with an email address, which may sit on the contact page
  - A site that is not commercial gives less: in Germany its name and address, and for a legal person its representative's. In Austria the media owner's name, its business purpose where it has one and its residence or seat
  - A site whose content goes beyond the owner's own presentation and can shape public opinion gives more
- Tags: `commercial`, with `eu`, `uk` or `ch`. `eu` alone for the German and Austrian rules on other sites
- Checks: [PAGE-009](../considerations/site-basics.md#page-009), [PAGE-014](../considerations/site-basics.md#page-014)
- Sources: [EUR-Lex: Directive 2000/31/EC on electronic commerce](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32000L0031), [legislation.gov.uk: The Electronic Commerce (EC Directive) Regulations 2002, regulation 6](https://www.legislation.gov.uk/uksi/2002/2013/regulation/6), [Gesetze im Internet: Digitale-Dienste-Gesetz (DDG), § 5](https://www.gesetze-im-internet.de/ddg/__5.html), [Bayern.Recht: Medienstaatsvertrag (MStV), § 18](https://www.gesetze-bayern.de/Content/Document/MStV-18), [RIS: E-Commerce-Gesetz (ECG)](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20001703), [RIS: Mediengesetz (MedienG)](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10000719), [Fedlex: Bundesgesetz gegen den unlauteren Wettbewerb (UWG)](https://www.fedlex.admin.ch/eli/cc/1988/223_223_223/de), [KMU-Portal (Swiss SME portal): Information about the owner](https://www.kmu.admin.ch/en/information-about-the-owner)

## Marketing messages

### CAN-SPAM (US), CASL (Canada), PECR and ePrivacy marketing rules (UK, EU), TCPA (US)

- Applies when: Marketing email or texts sent to people in those places
- Asks of the site:
  - Consent first in the EU, UK and Canada, with narrow exceptions: existing customers, and in the UK since February 5, 2026 a charity's supporters
  - In Canada, consent may also be implied by other existing relationships and by an address the person published conspicuously where the message concerns their business role
  - Sender identity, with a postal address in the US and Canada and a valid opt-out address in the UK
  - A working unsubscribe, honored within 10 business days (US, Canada)
  - Prior express written consent for marketing texts sent with an autodialer (US)
- Tags: any of `us`, `canada`, `uk`, `eu`
- Checks: [MKT-006](../considerations/search-marketing.md#mkt-006), [MKT-007](../considerations/search-marketing.md#mkt-007), [NTFY-002](../considerations/features/notifications.md#ntfy-002), [APP-021](../considerations/search-marketing.md#app-021)
- Sources: [Federal Trade Commission: CAN-SPAM Act: A Compliance Guide for Business](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business), [Innovation, Science and Economic Development Canada: Canada's anti-spam legislation: Getting consent to send email](https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en/getting-consent-send-email), [legislation.gov.uk: The Privacy and Electronic Communications (EC Directive) Regulations 2003, regulation 22](https://www.legislation.gov.uk/uksi/2003/2426/regulation/22), [EUR-Lex: Directive 2002/58/EC (consolidated December 19, 2009)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02002L0058-20091219), [eCFR: 47 CFR 64.1200, Delivery restrictions](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-B/part-64/subpart-L/section-64.1200)

## Platforms, safety and AI

### EU Digital Services Act

- Applies when: Intermediary services offered to people in the EU, from carrying and caching data to hosting it. Hosting user content, running a platform and running a marketplace each bring further duties
- Asks of the site:
  - A contact point, and terms that explain moderation
  - For hosting: notice-and-action, with reasons given for each decision
  - For platforms: complaint handling and no dark patterns
  - For platforms: no ads based on profiling shown to a person the platform knows with reasonable certainty to be a minor
  - For marketplaces where consumers buy from traders: trader details obtained and checked with best efforts. The trader's name and contact details, its register number where it has one and its self-certification shown where the product is presented
  - Micro and small enterprises are exempt from the marketplace duties and from all platform duties but one: on request, they give regulators their average number of monthly active users. They stay exempt for 12 months after they outgrow that status, unless the platform is designated a very large online platform
- Tags: `eu`, with `ugc` or `shop`
- Checks: [REG-012](#reg-012), [UGC-002](../considerations/features/user-content.md#ugc-002), [UGC-008](../considerations/features/user-content.md#ugc-008), [UGC-014](../considerations/features/user-content.md#ugc-014), [ETH-004](../considerations/project.md#eth-004), [ADS-004](../considerations/features/advertising.md#ads-004), [SHOP-017](../considerations/features/ecommerce.md#shop-017)
- Sources: [EUR-Lex: Regulation (EU) 2022/2065](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022R2065)

- <a id="reg-012"></a>**REG-012** A contact point is published
  - Required when `eu` and `ugc`, EU Digital Services Act
  - Verify (live): the contact point on the site

### UK Online Safety Act

- Applies when: User-to-user or search services with links to the UK, at any size. Services where users can only comment on or review the provider's own content are exempt, unless the provider publishes its own pornographic content
- Asks of the site:
  - An illegal-content risk assessment (due by March 16, 2025) and safety measures (since March 17, 2025)
  - A children's access assessment (due by April 16, 2025)
  - Highly effective age verification or estimation to keep children from the most harmful content, pornography included, unless the terms ban that content for every user (since July 25, 2025, and since January 17, 2025 for services that publish their own pornography)
  - Proportionate measures against other content harmful to children, of which age checks are one
- Tags: `uk`, `ugc`
- Checks: [UGC-009](../considerations/features/user-content.md#ugc-009), [LEGAL-015](../considerations/privacy-legal.md#legal-015)
- Sources: [GOV.UK: Online Safety Act: explainer](https://www.gov.uk/government/publications/online-safety-act-explainer/online-safety-act-explainer), [legislation.gov.uk: Online Safety Act 2023, section 4](https://www.legislation.gov.uk/ukpga/2023/50/section/4), [section 12](https://www.legislation.gov.uk/ukpga/2023/50/section/12), [section 61](https://www.legislation.gov.uk/ukpga/2023/50/section/61), [section 230](https://www.legislation.gov.uk/ukpga/2023/50/section/230), [legislation.gov.uk: Online Safety Act 2023, Schedule 1](https://www.legislation.gov.uk/ukpga/2023/50/schedule/1), [Ofcom: Important dates for Online Safety compliance](https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/important-dates-for-online-safety-compliance)

### EU AI Act (Regulation (EU) 2024/1689)

- Applies when: Providers and deployers of AI systems in the EU, and those elsewhere whose AI output is used in the EU. For a website: an AI feature that interacts with people, or AI-generated or manipulated content that the site publishes
- Asks of the site:
  - A system that interacts with people tells them it is AI, unless that is obvious (Article 50, since August 2, 2026)
  - Deepfakes are labeled (Article 50, since August 2, 2026)
  - AI-generated or manipulated text published to inform the public on matters of public interest says so, unless people reviewed or edited it and someone holds editorial responsibility for its publication (Article 50, since August 2, 2026)
  - Providers of generative systems mark synthetic audio, images, video and text in a machine-readable way, as far as that is technically feasible. Assistive editing that does not substantially change the input is exempt (since August 2, 2026, and since December 2, 2026 for systems placed on the market before August 2)
  - No prohibited manipulative or exploitative practices (since February 2, 2025)
  - Since December 2, 2026, no AI system that generates or manipulates realistic sexually explicit images, video or audio of an identifiable person without that person's explicit consent, or child sexual abuse material (Article 5(1)(ba) and (bb), added by Regulation (EU) 2026/1744)
  - A system whose design makes such output reasonably foreseeable needs reasonable and adequate safeguards that reliably prevent it, and a way to correct misuse that is observed or reported
  - High-risk uses such as hiring, credit or education bring further duties from December 2, 2027, and AI in products regulated under Annex I from August 2, 2028
  - The Commission's voluntary Code of Practice on marking and labelling AI-generated content (June 10, 2026) shows one way to meet Article 50
- Tags: `eu`, with `ai-features` or AI-generated content that the site publishes
- Checks: [AIF-001](../considerations/features/ai-features.md#aif-001), [AIF-016](../considerations/features/ai-features.md#aif-016), [AIF-017](../considerations/features/ai-features.md#aif-017), [REG-013](#reg-013)
- Sources: [European Commission: AI Act Service Desk: Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50), [Article 2](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2), [Article 5](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5), [Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113), [EUR-Lex: Regulation (EU) 2026/1744](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026R1744), [European Commission: Code of Practice on marking and labelling AI-generated content](https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content)

- <a id="reg-013"></a>**REG-013** A deepfake is labeled as artificially generated or manipulated. AI-generated or manipulated text published to inform the public on matters of public interest says so, unless people reviewed or edited it and someone holds editorial responsibility for its publication
  - Required when `eu`, EU AI Act, Article 50(4)
  - Verify (live, records): a sample of published items, against the record of how each was made and who reviewed it

## Payments and product security

### PCI DSS v4.0.1

- Applies when: Any site that takes card payments, hosted fields and redirects included
- Asks of the site:
  - The smallest scope the integration allows
  - SAQ A where every element of the payment page comes from a PCI DSS validated provider, by redirect or embedded frame, and its other eligibility criteria are met
  - Payment-page scripts authorized, integrity-checked and monitored for change (requirements 6.4.3 and 11.6.1, mandatory since March 31, 2025)
  - SAQ A merchants are not assessed on those two. One whose page embeds the provider's payment page or form confirms instead that the site is not susceptible to script attacks
- Tags: `payments`
- Checks: [PAY-002](../considerations/features/payments.md#pay-002), [PAY-003](../considerations/features/payments.md#pay-003)
- Sources: [PCI Security Standards Council: FAQ 1588](https://www.pcisecuritystandards.org/faqs/1588/), [FAQ 1291](https://www.pcisecuritystandards.org/faqs/1291/), [Important Updates Announced for Merchants Validating to Self-Assessment Questionnaire A](https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a)

### EU Cyber Resilience Act, NIS2

- Applies when: Products with digital elements made available on the EU market in a commercial activity, paid or free (CRA). A website is not such a product in itself and falls in scope only as remote data processing that a product needs to work. Essential or important entities (NIS2)
- Asks of the site:
  - Vulnerability handling and security updates
  - Incident reporting
  - Under the CRA, reporting of actively exploited vulnerabilities and severe incidents since September 11, 2026
  - The CRA's main duties from December 11, 2027
- Tags: `eu`
- Checks: [SEC-022](../considerations/security.md#sec-022), [OPS-007](../considerations/launch-operate.md#ops-007)
- Sources: [EUR-Lex: Regulation (EU) 2024/2847 (Cyber Resilience Act)](https://eur-lex.europa.eu/eli/reg/2024/2847/oj), [Publications Office of the EU: Commission guidance on the application of Regulation (EU) 2024/2847 (Cyber Resilience Act), C/2026/6013](https://publications.europa.eu/resource/cellar/dcbc848b-e227-11f1-aefc-01aa75ed71a1.0006.01/DOC_1), [EUR-Lex: Directive (EU) 2022/2555 (NIS2)](https://eur-lex.europa.eu/eli/dir/2022/2555/oj), [European Commission: Safer and more secure digital products](https://commission.europa.eu/news-and-media/news/safer-and-more-secure-digital-products-2026-09-11_en)
