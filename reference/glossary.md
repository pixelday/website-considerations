# Glossary

Short meanings for the terms and short names this reference uses without explaining them. A meaning here is a reminder, not a definition to rely on in a dispute: follow the standard or the law itself for that.

## Terms of this reference

| Term | Meaning |
|---|---|
| Basis | What a Required mark rests on: a named law or standard, or a house convention. A Required mark with no basis is a protective default |
| Check | One auditable statement with an identifier, a mark and a verify line |
| Family | The prefix of an identifier, such as `SEC`. It names a topic and never changes |
| Inclusive layer | An addition that adapts the universal experience to a particular need, such as another language or a simplified reading mode |
| Mark | Required, Recommended or Omit |
| Module | One file of checks on a subject, often with principles first |
| Principle | A statement of intent with no pass or fail test. It is context, not something to audit |
| Profile | A curated list of checks for one kind of site |
| Surface | Where evidence comes from: source, live, runtime or records |
| Tag | A fact about the project that a scoping answer settles, such as `eu` or `forms`. Marks and modules name tags after `when` |
| Universal experience | What every visitor gets, whatever their language, ability, device or connection |

## Web and operations

| Term | Meaning |
|---|---|
| ACME | The protocol by which a certificate authority issues and renews certificates automatically |
| ACR | Accessibility Conformance Report. A vendor's statement of how a product meets an accessibility standard, usually written on the VPAT template |
| AI crawler | A program that fetches pages for an AI company: to train models, to build a search index or to answer one person's request |
| API | Application programming interface. A way for one program to ask another for data or actions, on the web usually over HTTP |
| ARIA | Accessible Rich Internet Applications. Attributes that tell assistive technology the name, role and state of a custom control |
| Assistive technology | Software or hardware that people with disabilities use to operate a device, such as a screen reader, a switch or voice control |
| ASVS | The OWASP Application Security Verification Standard, a catalog of security requirements for applications |
| ATAG | Authoring Tool Accessibility Guidelines. The W3C guidelines for editors and other tools that produce web content |
| Baseline | A label for web features that work across a core set of browsers: Chrome, Edge, Firefox and Safari, on desktop and mobile. Newly available means in their current versions. Widely available means for 30 months ([web.dev](https://web.dev/baseline)) |
| bfcache | Back/forward cache. The browser keeps a page in memory so that Back and Forward show it at once |
| BIMI | A DNS record that lets a mail client show the sender's logo beside authenticated mail ([BIMI Group](https://bimigroup.org/implementation-guide/)) |
| CAA | Certification Authority Authorization. A DNS record that names the certificate authorities allowed to issue for a domain |
| Cache poisoning | Tricking a shared cache into storing a harmful response that it then serves to other visitors |
| Canonical | The address a page names as its preferred version, with `rel="canonical"` |
| CAPTCHA | A challenge meant to tell people from programs |
| CDN | Content delivery network. Servers in many places that keep copies of a site's files and answer each visitor from one nearby |
| CI | Continuous integration. The practice of building and checking every change, usually by a service that runs on each push or pull request |
| CLS | Cumulative Layout Shift. The Core Web Vital that measures how much visible content moves unexpectedly |
| CMS | Content management system. Software for writing, organizing and publishing content without editing code |
| CNAME | A DNS record that makes one name an alias of another |
| Core Web Vitals | Three field measures of loading, responsiveness and visual stability: LCP, INP and CLS |
| CORS | Cross-Origin Resource Sharing. Response headers by which a server lets pages from other origins read its responses |
| CRM | Customer relationship management system. Where an organization keeps its contacts and its dealings with them |
| CSP | Content Security Policy. A response header that lists where a page may load scripts, styles and other resources from |
| CSRF | Cross-site request forgery. Another site makes a signed-in visitor's browser send a request the visitor did not intend |
| DDoS | Distributed denial of service. A flood of requests from many sources meant to make a site unreachable |
| DKIM | DomainKeys Identified Mail. A signature on outgoing mail that a receiver checks against a key in the sender's DNS |
| DMARC | A DNS record that tells receivers what to do with mail that fails SPF and DKIM for a domain, and where to send reports |
| DNS | Domain Name System. The service that turns a domain name into the addresses and other records behind it |
| DNSSEC | Signatures on DNS records that let a resolver check that an answer was not altered |
| DPA | Data processing agreement. The contract between an organization and a vendor that handles personal data for it |
| DPO | Data protection officer |
| DSAR | Data subject access request. A person's request for a copy of the data an organization holds about them. Correction and deletion are separate rights, often asked for at the same time |
| Edge | The servers of a CDN closest to the visitor, where caching and rules run before a request reaches the origin server |
| ETag | A response header that identifies one version of a file, so that a browser can ask whether its copy is still current |
| Facade | A light placeholder shown in place of a third-party embed until the visitor asks for the real thing |
| GPC | Global Privacy Control. A browser signal (`Sec-GPC: 1`) that tells a site the visitor opts out of the sale or sharing of their data |
| GPP | Global Privacy Protocol. A format from the [IAB Tech Lab](https://iabtechlab.com/gpp/) for passing privacy choices, US state opt-outs included, to ad vendors |
| Hosted builder | A service that provides the editor, the hosting and usually the domain in one account |
| hreflang | An attribute that names the language, and optionally the region, of each alternate of a page, so that a search engine can show the right one |
| HSTS | HTTP Strict Transport Security. A response header that tells browsers to use only HTTPS for a domain, for a stated time |
| HTTP and HTTPS | The protocol by which browsers and servers exchange requests and responses. HTTPS is HTTP inside an encrypted TLS connection |
| Hydration | The step in which a JavaScript framework attaches behavior to HTML that the server already rendered |
| ICANN | Internet Corporation for Assigned Names and Numbers. It coordinates domain names and sets the policies registrars follow |
| Identity provider | A service that signs people in on behalf of a site |
| INP | Interaction to Next Paint. The Core Web Vital that measures how long a page takes to respond visibly to input |
| IPFS | InterPlanetary File System. A network that finds a file by its content, not by a location |
| JSON-LD | A way to write structured data as JSON inside a `<script>` element |
| KPI | Key performance indicator. A number chosen to show whether a goal is being met |
| LCP | Largest Contentful Paint. The Core Web Vital that measures when the largest image, video or text block in the viewport is rendered |
| LLM | Large language model |
| MCP | Model Context Protocol. A protocol through which an AI assistant calls tools and reads data that a server offers |
| Media type | The label, such as `text/html`, that a server gives a response in `Content-Type` so that the browser knows how to handle it. A browser may sniff the content where the label is missing |
| MFA | Multi-factor authentication. Signing in with two or more proofs, such as a password and a code |
| MTA-STS | A policy, published over HTTPS, that tells sending mail servers to require TLS when they deliver to a domain |
| MX | The DNS record that names the mail servers of a domain |
| NIST | The US National Institute of Standards and Technology, which publishes the SP 800-63 guidelines on digital identity |
| `noindex` | A robots value, in a meta tag or the `X-Robots-Tag` header, that asks search engines to leave a page out of their results |
| OAuth | A standard by which a person lets one service act on their account at another without sharing a password |
| OIDC | OpenID Connect. A sign-in layer on top of OAuth, used for single sign-on |
| Origin | The scheme, host and port of a URL together. Browsers use it as their main security boundary |
| OWASP | Open Worldwide Application Security Project. The nonprofit behind the ASVS, the Top 10 lists and the cheat sheets |
| Passkey | A sign-in credential kept by the device or a password manager that replaces a password. It is built on WebAuthn |
| Progressive enhancement | Building so that core content works in any browser and richer behavior is added where the browser supports it |
| PWA | Progressive web app. A site that can be installed with its own icon and window, through a web app manifest and often a service worker |
| RACI | A table that says who is responsible, accountable, consulted and informed for each task |
| Registrar | The company through which a domain name is registered and renewed |
| Registry lock | A lock held by the registry of a top-level domain, which changes a domain only after an out-of-band check, such as a phone call from the registry to the registrar |
| `robots.txt` | A file at the root of a site that asks crawlers which paths to fetch. It is a request, not access control |
| RPO and RTO | Recovery point objective and recovery time objective. How much recent data a restore may lose, and how long a restore may take |
| RTL | Right to left, as Arabic and Hebrew are written |
| SAML | An older standard for single sign-on, common in large organizations |
| SAQ | Self-Assessment Questionnaire. The form on which an eligible merchant reports how it meets PCI DSS, chosen by how it takes payments. SAQ A is the one for merchants that hand all card handling to a provider |
| SCIM | A standard for creating and removing user accounts automatically from an identity provider |
| Screen reader | Software that reads the screen aloud or sends it to a braille display |
| Service worker | A script the browser runs in the background for a site. It can answer requests from a cache, which lets a site work offline |
| Site | In browser terms, a registrable domain such as `example.com` and everything under it, with the scheme counted for `SameSite` cookies. It is wider than an origin |
| SPF | Sender Policy Framework. A DNS record that lists the servers allowed to send mail for a domain |
| SSG | Static site generator. A tool that builds every page ahead of time as files |
| SSO | Single sign-on. One sign-in that works across several services |
| Structured data | Machine-readable statements about a page's content, usually in the Schema.org vocabulary |
| Subresource Integrity | An `integrity` attribute that makes the browser refuse a file whose hash does not match |
| TCF | Transparency and Consent Framework. A format from [IAB Europe](https://iabeurope.eu/transparency-consent-framework/) for passing consent choices to ad vendors |
| TLD | Top-level domain, such as `.com` or `.org` |
| TLS | Transport Layer Security. The encryption underneath HTTPS |
| TLS-RPT | A DNS record that asks mail servers to report failures to deliver over TLS |
| TTL | Time to live. How long a DNS answer or a cached response may be reused |
| UGC | User-generated content |
| URL | The address of a resource on the web |
| UTM | Parameters such as `utm_source` that are added to a link to tell an analytics tool which campaign a visit came from |
| VPAT | Voluntary Product Accessibility Template. The usual form for an ACR ([Section508.gov](https://www.section508.gov/sell/how-to-create-acr-with-vpat/)) |
| WAF | Web application firewall. A filter in front of a site that blocks requests matching known attack patterns |
| WAVE | WebAIM's suite of tools for evaluating the accessibility of web content ([WebAIM](https://wave.webaim.org/help)) |
| WCAG | Web Content Accessibility Guidelines. The W3C standard for accessible web content, with success criteria at levels A, AA and AAA |
| Web cache deception | Tricking a shared cache into storing a signed-in visitor's private page, which an attacker then fetches |
| WebAuthn | The browser API behind passkeys and security keys |
| Webhook | An HTTP request that one service sends to another when something happens |

## Laws and standards by short name

[Regulations and standards](regulations.md) says when each applies and what it asks.

| Short name | Full name | Where |
|---|---|---|
| ACA | Accessible Canada Act | Canada |
| ADA | Americans with Disabilities Act | United States |
| AODA | Accessibility for Ontarians with Disabilities Act | Ontario |
| CalOPPA | California Online Privacy Protection Act | California |
| CAN-SPAM | Controlling the Assault of Non-Solicited Pornography and Marketing Act | United States |
| CASL | Canada's anti-spam legislation | Canada |
| CCPA and CPRA | California Consumer Privacy Act, as amended by the California Privacy Rights Act | California |
| CFR | Code of Federal Regulations, the rules of US federal agencies by title and section | United States |
| CIPA | California Invasion of Privacy Act | California |
| COPPA | Children's Online Privacy Protection Act | United States |
| CRA | Cyber Resilience Act | European Union |
| DMCA | Digital Millennium Copyright Act | United States |
| DMCC Act | Digital Markets, Competition and Consumers Act 2024 | United Kingdom |
| DPDP Act | Digital Personal Data Protection Act | India |
| DSA | Digital Services Act | European Union |
| EAA | European Accessibility Act | European Union |
| EEA | European Economic Area | The EU member states with Iceland, Liechtenstein and Norway |
| FADP | Federal Act on Data Protection | Switzerland |
| FTC | Federal Trade Commission | United States |
| GDPR | General Data Protection Regulation | European Union, with a UK version |
| GPSR | General Product Safety Regulation | European Union |
| HIPAA | Health Insurance Portability and Accountability Act | United States |
| LGPD | Lei Geral de Proteção de Dados Pessoais | Brazil |
| NIS2 | Directive on measures for a high common level of cybersecurity | European Union |
| PCI DSS | Payment Card Industry Data Security Standard | Card networks, worldwide |
| PECR | Privacy and Electronic Communications (EC Directive) Regulations 2003 | United Kingdom |
| PIPEDA | Personal Information Protection and Electronic Documents Act | Canada |
| PIPL | Personal Information Protection Law | China |
| TCPA | Telephone Consumer Protection Act | United States |
| VPPA | Video Privacy Protection Act | United States |
