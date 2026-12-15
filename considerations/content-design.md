# Content and design

What the site says, how it is edited, how it behaves for the person using it and how it looks.

## Principles

- Content is truthful, informative and useful
- **Information architecture**: Pages are grouped and ordered by what visitors look for, and each flow puts the next step where the visitor expects it
- Visitors finish their tasks without help, dead ends or input asked twice
- Views and navigation use familiar patterns, so visitors can predict where things are and what they do
- The interface responds at once and stays stable while it loads (the targets in [Client and performance](client-performance.md#performance-targets))
- Visitors can see who runs the site, what each action will do and how to get help
- Layout, type, color and space follow one consistent system that fits the purpose, audience and brand

## Content

- <a id="cont-001"></a>**CONT-001** Text is correctly spelled and grammatical. Content is proofread
  - Recommended
  - Verify (live, records): a sample of pages read, and who proofread the site

- <a id="cont-002"></a>**CONT-002** Text is concise, in a consistent voice
  - Recommended
  - Verify (live): a sample of pages read against the style guide

- <a id="cont-003"></a>**CONT-003** Image, video and audio content is clear and purposeful. Text, media and interfaces meet the agreed quality, rights and audience-fit criteria, regardless of production method
  - Recommended
  - Verify (records, live): the agreed criteria, and a sample of pages judged against them

- <a id="cont-004"></a>**CONT-004** Assets are sourced deliberately: original work, commissions, stock media, open resources or generated material. Examples include [Unsplash](https://unsplash.com/license), [Pexels](https://www.pexels.com/license/), [Adobe Stock](https://helpx.adobe.com/stock/web/common-questions/usage-licensing.html), [Google Fonts](https://fonts.google.com/faq) and [Lucide icons](https://lucide.dev/license). Each asset's terms are checked. Free access does not establish unrestricted rights
  - Recommended
  - Verify (records): the source and the terms noted for each asset

- <a id="cont-005"></a>**CONT-005** **Plain language**: Reading level suits the audience, jargon is explained and inclusive language is used
  - Recommended
  - Verify (live): key pages read by someone from the audience, or scored with a readability tool

- <a id="cont-006"></a>**CONT-006** **Trust signals**: Clear ownership, about and contact information, authorship and dates where relevant
  - Recommended
  - Verify (live): who runs the site and how to reach them, found from any page

- <a id="cont-007"></a>**CONT-007** Material corrections are noted where they are made
  - Recommended
  - Verify (live): a corrected page and its note

- <a id="cont-008"></a>**CONT-008** A support or feedback route is named, with the response time people can expect
  - Recommended
  - Verify (live, records): the route on the site, and a test message answered within the stated time

- <a id="cont-009"></a>**CONT-009** Where people depend on reaching the organization, a second contact route exists. Each route states when it is answered and any charge for using it
  - Recommended
  - Verify (live, records): the routes on the site with their hours, and a test message through each

- <a id="cont-010"></a>**CONT-010** **Governance**: Every page has an owner and a review date, and outdated content is updated, redirected or removed
  - Recommended
  - Verify (records): the content inventory with owners and dates, and the pages past their date

- <a id="cont-011"></a>**CONT-011** Empty, loading, zero-result, error and success states are written, not left to defaults
  - Recommended
  - Verify (runtime): each state brought up in the interface

- <a id="cont-012"></a>**CONT-012** Markdown content has a defined dialect, extensions and raw HTML policy
  - Recommended when `markdown`
  - Verify (source, records): the renderer configuration, against the written policy

- <a id="cont-013"></a>**CONT-013** A specimen page tests default styles for headings 1–6, paragraphs, links, emphasis, nested lists, blockquotes, images, inline/fenced code and thematic breaks, plus supported tables, task lists, footnotes, math and other extensions. Long content, narrow screens, themes and interactive states are checked. Supported Markdown elements pass a specimen or representative-page review
  - Recommended when `markdown`
  - Verify (live): the specimen page, at a narrow width and in each theme

- <a id="cont-014"></a>**CONT-014** Untrusted rendered HTML is sanitized
  - Required when `markdown` or `ugc`
  - Verify (runtime): a script tag and an event-handler attribute entered as content, shown inert

## Content management

- <a id="cms-001"></a>**CMS-001** The CMS model (none, Git-based, headless, traditional) fits the editors and the update frequency
  - Recommended
  - Verify (records): the decision, with the editors and the update frequency it assumed

- <a id="cms-002"></a>**CMS-002** Content is modeled as structured fields so it can be reused and localized
  - Recommended when `cms`
  - Verify (source): the content model

- <a id="cms-003"></a>**CMS-003** Editorial workflow supports draft, preview, review, schedule, publish and unpublish
  - Recommended when `cms`
  - Verify (runtime): one page taken through each step

- <a id="cms-004"></a>**CMS-004** Roles and permissions follow least privilege, and editor accounts use MFA, directly or through SSO
  - Required when `cms`
  - Verify (records): the role and the sign-in method of each editor account

- <a id="cms-005"></a>**CMS-005** Revision history allows rollback
  - Recommended when `cms`
  - Verify (runtime): an earlier revision of a page restored

- <a id="cms-006"></a>**CMS-006** Media library asks for alt text, or an explicit decorative choice, and generates responsive renditions automatically
  - Recommended when `cms`
  - Verify (runtime): an image uploaded without alt text, and the renditions made from it

- <a id="cms-007"></a>**CMS-007** Slug changes create redirects automatically
  - Recommended when `cms`
  - Verify (live): a slug changed on a test page, and the old address followed

- <a id="cms-008"></a>**CMS-008** Required SEO and share fields are validated at entry, with recommended lengths shown as guides
  - Recommended when `cms`
  - Verify (runtime): a page saved with the fields empty

- <a id="cms-009"></a>**CMS-009** Content can be exported in an open format, media and field relationships included, so a move away from the CMS stays possible
  - Recommended when `cms`
  - Verify (records): a test export, checked for media and field relationships

- <a id="cms-010"></a>**CMS-010** Content is backed up
  - Required when `cms`
  - Verify (records): the date of the last backup of the content

- <a id="cms-011"></a>**CMS-011** Publishing triggers rebuilds/cache purges reliably. Unpublishing does too and reaches the sitemap, feeds and site-search index
  - Recommended when `cms`
  - Verify (live): a page published and then unpublished, checked at its address, in the sitemap, in the feed and in site search

- <a id="cms-012"></a>**CMS-012** An urgent removal uses the search engines' removal tools
  - Recommended when `cms`
  - Verify (records): the written steps for an urgent removal

- <a id="cms-013"></a>**CMS-013** Preview links and draft media are access-controlled and expire
  - Required when `cms`
  - Verify (live): a preview link opened signed out, and again after its expiry

- <a id="cms-014"></a>**CMS-014** An unpublished file is not reachable at a guessable URL
  - Required when `cms`
  - Verify (live): the address of an unpublished file, requested signed out

- <a id="cms-015"></a>**CMS-015** Editors are trained and have written guidance
  - Recommended when `cms`
  - Verify (records): the guidance, and who has been trained

- <a id="cms-016"></a>**CMS-016** The CMS is kept patched, and its plugins and themes are few, maintained, from trusted sources and removed when unused
  - Required when `cms`
  - Verify (records): the installed version against the latest, and the list of plugins and themes with the date of each one's last update

## Usability

- <a id="ux-001"></a>**UX-001** Error messages exist for likely edge cases, explain what happened and say how to recover
  - Recommended
  - Verify (runtime): each likely error brought up, and its message read

- <a id="ux-002"></a>**UX-002** Non-sensitive state worth sharing (search, filters, tabs, page) lives in the URL
  - Recommended
  - Verify (runtime): a filtered view copied as a link and opened in a new session

- <a id="ux-003"></a>**UX-003** Unsaved input survives errors and expired sessions
  - Recommended
  - Verify (runtime): a long form submitted with an error, and again after the session expires

- <a id="ux-004"></a>**UX-004** Destructive actions ask for confirmation or offer undo
  - Required
  - Verify (runtime): each delete or cancel action tried

- <a id="ux-005"></a>**UX-005** Direct links and refresh open the intended view. Back and Forward restore state and scroll position, and links can be opened in a new tab
  - Recommended
  - Verify (runtime): a deep view refreshed, then left and returned to, then opened in a new tab

- <a id="ux-006"></a>**UX-006** Users can always find their way: clear navigation, breadcrumbs where deep, search where large, a helpful 404
  - Recommended
  - Verify (runtime): a deep page reached from the home page, the way back from a mistyped address and a link to the home page on every template

- <a id="ux-007"></a>**UX-007** A link or button says beforehand what would surprise: that it opens a new window, starts a download (with the format and size), leads to a page in another language or needs a sign-in or payment
  - Recommended
  - Verify (live): a sample of each kind of link, with its visible text and its accessible name

- <a id="ux-008"></a>**UX-008** Permission prompts (notifications, location, camera) appear only after a related user action
  - Recommended
  - Verify (runtime): a first visit, with no prompt before an action that needs the permission

- <a id="ux-009"></a>**UX-009** Nothing covers content on arrival except a notice the law requires (consent, age check). A sign-up wall over public content counts as a cover
  - Recommended
  - Verify (runtime): a first visit on a phone and on a desktop browser

- <a id="ux-010"></a>**UX-010** Browser behavior is left alone: no scroll-jacking, and text selection, copy, paste, zoom and the context menu keep working
  - Required
  - Verify (runtime): each behavior tried on a content page and in a form

## Design and brand

- <a id="dsgn-001"></a>**DSGN-001** Animations and transitions show a change of state or place, never delay a task and respect reduced motion ([CLNT-010](client-performance.md#clnt-010))
  - Recommended
  - Verify (runtime): the animations with reduced motion emulated

- <a id="dsgn-002"></a>**DSGN-002** Repeated UI uses consistent components and states, with reusable design tokens for color, type, spacing and motion where useful
  - Recommended
  - Verify (source, live): the components in use on three templates, and the tokens they draw on

- <a id="dsgn-003"></a>**DSGN-003** Component states and themes pass a specimen or representative-page review, where the site has reusable UI
  - Recommended
  - Verify (live): the specimen page or the representative pages, in each state and theme

- <a id="dsgn-004"></a>**DSGN-004** Light and dark themes are deliberate if offered
  - Recommended
  - Verify (runtime): each template in each theme

- <a id="dsgn-005"></a>**DSGN-005** Quality is judged independently of production method. Filler, incoherence, visual artifacts and generic styling that undermines the purpose are rejected. Near-human faces, voices or motion may evoke an uncanny-valley response. Audience sensitivity varies, so intended users review the result
  - Recommended
  - Verify (records): the review by intended users, and what was rejected

- <a id="dsgn-006"></a>**DSGN-006** Any existing brand, marketing and design style guidelines are followed
  - Recommended
  - Verify (live, records): key pages against the guidelines

- <a id="dsgn-007"></a>**DSGN-007** Brand assets are consistent across favicon, manifest, social profiles and structured data
  - Recommended
  - Verify (live): the name, logo and colors in each of the four places

- <a id="dsgn-008"></a>**DSGN-008** A brand guide defines identity and voice, an editorial style guide defines language, and a design guide defines visual and interaction rules. A small site may need one short guide and a specimen page
  - Recommended
  - Verify (records, live): the guides, or the one short guide and the specimen page

- <a id="dsgn-009"></a>**DSGN-009** A tone-of-voice guide shows how tone shifts by situation (errors, payments, bad news, legal notices), with wording to use and to avoid that writers and AI tools can follow. On a small site this is part of the one short guide
  - Recommended
  - Verify (records): the guide, and an error message and a payment message read against it

- <a id="dsgn-010"></a>**DSGN-010** A design system connects rules, tokens, reusable components and documented behavior. Larger systems need ownership, versioning and an update process. A small site may need only the short guide and a specimen page
  - Recommended
  - Verify (source, records): the tokens and components in use, and the owner and version of the system

## Related

- [A11Y-014](accessibility.md#a11y-014) holds what client-side navigation does to the title, focus and announcements
- [LEGAL-001](privacy-legal.md#legal-001) to [LEGAL-006](privacy-legal.md#legal-006) hold the rights basis and license of each asset
- [SEC-005](security.md#sec-005) holds MFA and least privilege for every account, and [OPS-006](launch-operate.md#ops-006) holds backups and restore tests for the whole site
- Editor's notes (opinion): [Delight](../guides/editors-notes.md#delight), [Connection](../guides/editors-notes.md#connection), [The human self](../guides/editors-notes.md#the-human-self), [Simple and clean](../guides/editors-notes.md#simple-and-clean) and [Easter eggs](../guides/editors-notes.md#easter-eggs)
- Evidence for these checks: [Evidence: topic modules, part 1](../reference/evidence-topics-1.md#content-and-design)
