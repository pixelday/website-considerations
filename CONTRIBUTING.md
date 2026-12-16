# Contributing

Contributions are welcome from anywhere. The reference is read in many countries, so a change has to hold up outside your own.

## Before you open a pull request

- By opening a pull request you offer your contribution under this repository's MIT License and certify the Developer Certificate of Origin 1.1 (https://developercertificate.org). Sign off each commit with `git commit -s`.
- Cite a primary source for every legal, dated or vendor-specific claim: legislation, a regulator, a standards body or the vendor's own documentation. Well-known references such as MDN, web.dev and OWASP are acceptable for practice. Blogs, trackers and news sites are not.
- Write in your own words. Do not paste text from standards, articles or other checklists.
- Say whether you used AI tools, and check their output yourself. The front page says that the dated and legal claims were checked against primary sources and cite them, so a new claim needs the same. Open the source and read the passage. What a model recalls is not a source.
- Add no statement about a named company or product without a source.
- Name the jurisdiction a rule belongs to. Do not present one country's rule as universal.
- Do not submit private or confidential material.
- Run `python3 tools/check.py` and fix what it reports. It needs Python 3 and nothing else.

## Where things live

- `README.md` is the front page: a short introduction and a list of every module, checklist, guide and reference page.
- `getting-started.md` says how to use the reference and holds the scoping questions, the tags and the module tables.
- `considerations/` holds one module per topic, and `considerations/features/` one per conditional feature. Modules hold the checks.
- `checklists/` holds lists of checks for a purpose: the baseline profile, the add-on profiles and acceptance bars. A bar lists the checks that a set of tools or methods tests, and a project that chooses it at scoping makes them Required. They cite checks by identifier and restate nothing.
- `guides/` holds explanations that are not audited: what a website is, worked examples and the editor's notes, which are opinion and say so. A fact in a guide needs a source like anywhere else.
- `reference/` holds the regulations, the radar, the sources, the evidence pages, the glossary and the index. The full edition links the evidence pages and leaves them out.
- `reference/index.md` and `website-considerations.md` are generated. Do not edit them. `python3 tools/check.py --build` rewrites both and turns every bare identifier in a hand-written page into a link to its check. Nothing runs it automatically, so run it after every edit, including one made on GitHub's web pages, and commit what it changes.
- `CHANGELOG.md` records what changed in each edition.

## Checks

A module opens with its principles and then lists its checks. A principle states a quality that has no pass or fail test. It is a plain bullet under a heading named Principles. Everything that can be audited is a check, written to this pattern:

```markdown
- <a id="sec-006"></a>**SEC-006** Statement, ending without a period
  - Required when `tag` and (`tag` or `tag`), basis. Recommended otherwise
  - Verify (records, live): the evidence to look at
```

- **One testable obligation per check.** Split a statement where its clauses would be assigned, tested or failed separately. Keep together what is always done and tested together.
- **One home per check.** Another module points to a check by its identifier, under a heading named Related. It does not restate it.
- **Identifier.** A family prefix and a number. A new check takes the next free number in its family: the highest one in `reference/index.md` plus one. A number is never reused. A check keeps its identifier when its wording changes or when it moves to another module. A check that is split or retired after an edition has carried it is recorded in `CHANGELOG.md` with what replaced it.
- **Mark.** Required, Recommended or Omit, as Getting started defines them. A condition follows as `when` with tags joined by `and` or `or`. A Required mark names its basis and the jurisdiction where that is a law or a standard. It says `house convention` where it is a preference of this reference. A Required mark with neither is a protective default. Do not mark a check Required because another checklist does.
- **Tags.** Tags come from the two tables in Getting started, under "Tags" and "Conditional features". A new tag needs a row there and a scoping question that sets it. A condition that inspection settles, such as a manifest being shipped or cookies being set, is written into the statement and is not a tag.
- **Verify line.** It names the surfaces an auditor needs (`source`, `live`, `runtime`, `records`) and then the evidence. A tool is named only as an example.
- A feature module opens with `Applies when:` and its tag, so its checks do not repeat it.

## Sources

- A dated, legal or vendor-specific claim carries its link at the claim: in the statement, in the basis or, for an entry in `reference/regulations.md` or `reference/radar.md`, on its Sources line. A basis that names a regime links to that regime's entry in `reference/regulations.md`, which holds the links and the dates.
- The same source is listed in `reference/sources.md` under the matching category, in publisher order, as `- [Publisher: Title](URL)`. Use the canonical URL, with no tracking parameters, mirrors or shortened links.
- Remove a source when the text it backed is removed.
- The evidence pages list further sources for each check, beyond the links in the check. A source on an evidence page is not repeated in `reference/sources.md`. When a check changes, keep its row only where each source still backs the statement. When a check is retired, remove its row.

## House style

- Terse declarative statements in present tense. A check, a principle and a table cell end without a period. Imperatives belong in "How to use this reference".
- American spelling. Dates as "January 1, 2027".
- No em dashes and no semicolons in prose. No contractions.
- No serial comma in lists ("a, b and c"). A comma before "and" only when it joins full clauses.
- Backticks for code, headers, file names, values and tags.
- Marks are Required, Recommended and Omit. A condition is written as `when` with tags, or in the statement. The older forms "Conditional (x)" and "Recommended (x)" are no longer used.
- Time-sensitive pages and sections open with "As of" and the month they were last checked.

## Keeping it current

- Recheck every page or section that opens with "As of" against its sources before changing its month.
- A factual change comes with its source, at the claim and in `reference/sources.md`.
- `python3 tools/check.py --links` requests every external link and lists the ones that fail. Run it before an edition. Nothing runs on a schedule.
- An edition is named by its month, such as `2026-12`, on the front page. Note every material correction in `CHANGELOG.md` and in the pull request description.
