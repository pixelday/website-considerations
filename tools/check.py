#!/usr/bin/env python3
"""Check the reference and build its two generated files.

    python3 tools/check.py           check everything, write nothing
    python3 tools/check.py --build   rewrite reference/index.md and
                                     website-considerations.md, then check
    python3 tools/check.py --links   request every external link and list
                                     the ones that fail (run by hand)

Standard library only. Exit status 1 when a check fails.

What is checked
  - Every check in a module follows the pattern in CONTRIBUTING.md: an anchor
    and an identifier, a mark line and a verify line.
  - Identifiers are well formed, unique and belong to a declared family.
  - Tags come from the vocabulary defined in README.md under "Tags".
  - Relative links and their anchors resolve.
  - House style in prose: no em dashes, semicolons or contractions.
    Serial commas and British spellings are reported as warnings.
  - No hand-maintained file comes near 100,000 characters.
  - Every tag is named by a check, a module or a regime (warning).
  - A short name used in two or more files has a glossary entry (warning).
  - Every link inside the full edition has exactly one target.
  - Every regime entry and every dated radar entry has a Sources line with
    a link, and every basis that names a law or a standard has a link.
  - The WCAG crosswalk lists every Level A and AA criterion once, and names
    every check whose basis links a criterion.
  - The generated files are current, byte for byte.

The evidence pages are checked like the other reference pages, except that
their link text, which holds publishers' own titles, is not linted. The full
edition links them and leaves them out.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONT = "README.md"
PORTAL = "getting-started.md"   # defines the tags and the module families
EDITION = "website-considerations.md"
INDEX = "reference/index.md"
SIZE_LIMIT = 90000
UNCONVERTED = "<!-- not yet converted:"
REFERENCE_PAGES = {"reference/radar.md", "reference/sources.md", "reference/glossary.md",
                   "checklists/baseline.md", "checklists/profiles.md", "checklists/automated-tools.md",
                   "guides/what-is-a-website.md",
                   "guides/worked-examples.md", "guides/editors-notes.md", "reference/regulations.md", INDEX}
# Lists of sources for each check: linked from the full edition, not part of it.
EVIDENCE = ("reference/evidence-topics-1.md", "reference/evidence-topics-2.md", "reference/evidence-features.md")
REFERENCE_PAGES |= set(EVIDENCE)
GLOSSARY = "reference/glossary.md"
REGULATIONS = "reference/regulations.md"
RADAR = "reference/radar.md"
ACCESSIBILITY = "considerations/accessibility.md"
WCAG = "https://www.w3.org/TR/WCAG22/#"
WCAG_CRITERIA = 55      # success criteria at Level A and AA in WCAG 2.2
# Checked for house style and links only. They are not part of the full edition.
ROOT_PAGES = ("CONTRIBUTING.md", "CHANGELOG.md")
SHELVES = ("considerations", "checklists", "guides", "reference")
# Short names every reader knows, or that the text explains where it uses them.
COMMON = set("""AI EU UK US HTML CSS HTTP HTTPS JSON PDF PDFs URL URLs API APIs SMS TV ID UI UX QR FAQ IP IPv4
IPv6 CPU MB KB OS JPEG PNG SVG GIF ICO XML XL AVIF WOFF2 README TXT GET POST AA AAA II III CA AB SB SP EN IEC
ISO RFC W3C IETF MDN LD XR VAT LLMs CDNs CAs TTLs KPIs DPAs CAPTCHAs GA4 A2A AP2 ACP UCP NS AAAA IAB""".split())
SURFACES = ("source", "live", "runtime", "records")

ID = r"[A-Z][A-Z0-9]{1,4}-\d{3}"
CHECK_RE = re.compile(r'^- <a id="([a-z0-9]+-\d{3})"></a>\*\*(%s)\*\* (.+)$' % ID)
TAG = r"\(?`[a-z0-9-]+`\)?"
MARK_RE = re.compile(
    r"^  - (Required|Recommended|Omit)"
    r"(?: when (%s(?: (?:and|or) %s)*))?"
    r"(?:, (.+?))?"
    r"(\. Recommended otherwise)?$" % (TAG, TAG))
VERIFY_RE = re.compile(r"^  - Verify \(((?:%s)(?:, (?:%s))*)\)(?:: (.+))?$"
                       % ("|".join(SURFACES), "|".join(SURFACES)))
APPLIES_RE = re.compile(r"^Applies when: (%s(?: (?:and|or) %s)*)\.?$" % (TAG, TAG))
LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)")
HEADING_RE = re.compile(r"^(#{1,6}) (.+)$")

BRITISH = ["colour", "behaviour", "favour", "honour", "centre", "licence", "organis", "optimis",
           "recognis", "minimis", "analyse", "catalogue", "programme", "artefact", "defence",
           "judgement", "cancelled", "labelled", "labelling", "modelled", "travelled", "grey"]
CONTRACTION = re.compile(
    r"\b(?:\w+n't|\w+'(?:re|ve|ll|d|m)|(?:it|that|there|here|what|let|who|he|she)'s)\b", re.I)
# Proper names, kept as their owners spell them.
NAMES = ("Let's Encrypt", "Code of Practice on marking and labelling")
SERIAL = re.compile(r", (?:and|or) (\S+)")
LIST_ITEM = re.compile(r"[\w -]+")
# A comma before "and" or "or" followed by one of these words joins a clause.
CLAUSE_WORDS = set("""it its they their this that these those there he she we you what which who whose
where when why how each every no none nothing so then not only both all""".split())
MONTH_DAY = re.compile(r"(?:January|February|March|April|May|June|July|August|September|October"
                       r"|November|December) \d{1,2}, $")
# Commas before "and" that join full clauses, read and allowed by hand. A changed
# wording brings its warning back.
SERIAL_OK = ("not all, and a very large", "dated before the build, and the test matrix",
             "defines language, and a design guide", "run on the new domain, and the warm-up",
             "then a replay, and the signature", "rules for file uploads, and",
             "messages are validated, and page scripts", "an adapted version, and ShareAlike",
             "assistive technology, and the findings", "changes are approved, and the container",
             "for the terms, and an assistant", "where there are any, and",
             "records, link to link, and link")

errors, warnings = [], []


def err(path, line, msg):
    errors.append("%s:%s: %s" % (path, line, msg))


def warn(path, line, msg):
    warnings.append("%s:%s: %s" % (path, line, msg))


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def slug(text):
    """GitHub's heading anchor, near enough: formatting dropped, punctuation removed."""
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("`", "").replace("*", "").strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def prose(line):
    """The line without code spans, link targets and HTML, for style checks."""
    line = re.sub(r"`[^`]*`", "", line)
    line = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line)
    return re.sub(r"<[^>]+>", "", line)


def all_files():
    out = [FRONT, PORTAL]
    for shelf in SHELVES:
        for base, _dirs, names in sorted(os.walk(os.path.join(ROOT, shelf))):
            for name in sorted(names):
                if name.endswith(".md"):
                    out.append(os.path.relpath(os.path.join(base, name), ROOT).replace(os.sep, "/"))
    return out


class Doc(object):
    def __init__(self, rel):
        self.rel = rel
        self.text = read(rel)
        self.lines = self.text.split("\n")
        self.converted = UNCONVERTED not in self.text
        self.title = None
        self.anchors = {}      # anchor -> count
        self.checks = []       # dicts
        self.applies = None
        fence = False
        self.code = set()      # line numbers inside fenced blocks
        for n, line in enumerate(self.lines, 1):
            if line.startswith("```"):
                fence = not fence
                self.code.add(n)
                continue
            if fence:
                self.code.add(n)
                continue
            m = HEADING_RE.match(line)
            if m:
                text = re.sub(r"\s*<!--.*?-->\s*$", "", m.group(2))
                if m.group(1) == "#" and self.title is None:
                    self.title = text
                base = slug(text)
                k = self.anchors.get(base, 0)
                self.anchors[base] = k + 1
                if k:
                    self.anchors["%s-%d" % (base, k)] = 1
            for a in re.findall(r'<a id="([^"]+)"></a>', line):
                self.anchors[a] = self.anchors.get(a, 0) + 1


def load_vocabulary(portal):
    """Tags are the first-cell code spans of the tables under "Tags" and "Conditional features"."""
    tags, inside = set(), False
    for line in portal.lines:
        m = HEADING_RE.match(line)
        if m:
            inside = m.group(2).strip().lower() in ("tags", "conditional features")
            continue
        if inside:
            m = re.match(r"^\| `([a-z0-9-]+)` \|", line)
            if m:
                tags.add(m.group(1))
    return tags


def load_families(portal):
    """Families are declared in the portal's module tables: a row that links a module
    file and has a cell made only of family prefixes."""
    fam = {}
    for line in portal.lines:
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        m = re.search(r"\]\(((?:%s)/[^)#\s]+\.md)\)" % "|".join(SHELVES), line)
        if not m:
            continue
        for cell in cells:
            tokens = [x for x in re.split(r"[,\s]+", cell) if x]
            if tokens and all(re.match(r"^[A-Z][A-Z0-9]{1,4}$", x) for x in tokens):
                for token in tokens:
                    fam[token] = m.group(1)
    return fam


def parse_module(doc, tags):
    """Read the checks of a converted module and report pattern errors."""
    section = ""
    n = 0
    L = doc.lines
    while n < len(L):
        line = L[n]
        n += 1
        if n in doc.code:
            continue
        m = HEADING_RE.match(line)
        if m:
            section = m.group(2).strip()
            continue
        m = APPLIES_RE.match(line)
        if m:
            doc.applies = m.group(1)
            for t in re.findall(r"`([a-z0-9-]+)`", m.group(1)):
                if t not in tags:
                    err(doc.rel, n, "tag `%s` is not in the vocabulary" % t)
            continue
        if line.startswith("Applies when"):
            err(doc.rel, n, "malformed Applies when line")
            continue
        m = CHECK_RE.match(line)
        if m:
            anchor, ident, statement = m.groups()
            if anchor != ident.lower():
                err(doc.rel, n, "anchor %s does not match %s" % (anchor, ident))
            if statement.rstrip().endswith("."):
                err(doc.rel, n, "%s: a statement ends without a period" % ident)
            mark = MARK_RE.match(L[n]) if n < len(L) else None
            verify = VERIFY_RE.match(L[n + 1]) if n + 1 < len(L) else None
            if not mark:
                err(doc.rel, n + 1, "%s: the first sub-item must be a mark line" % ident)
            else:
                for t in re.findall(r"`([a-z0-9-]+)`", mark.group(2) or ""):
                    if t not in tags:
                        err(doc.rel, n + 1, "%s: tag `%s` is not in the vocabulary" % (ident, t))
            if not verify:
                err(doc.rel, n + 2, "%s: the second sub-item must be a verify line" % ident)
            doc.checks.append({"id": ident, "file": doc.rel, "line": n, "statement": statement,
                               "mark": mark.group(1) if mark else "?",
                               "when": (mark.group(2) or "") if mark else "",
                               "basis": (mark.group(3) or "") if mark else "",
                               "section": section})
            continue
        if line.startswith("- ") and doc.rel not in REFERENCE_PAGES:
            if re.match(r"^- (?:<a id|\*\*%s\*\*)" % ID, line):
                err(doc.rel, n, "malformed check line")
            elif section.lower() not in ("principles", "related"):
                err(doc.rel, n, "a bullet without an identifier belongs under Principles or Related")


def serial_comma(p):
    """True where a comma before a last "and" or "or" may close a list. It is
    passed over where the word after it starts a clause, where the item before it
    holds "and" or "or" already, where it follows the year of a date, or where
    its wording is in SERIAL_OK."""
    for m in SERIAL.finditer(p):
        i = m.start()
        j = p.rfind(", ", 0, i)
        if j < 1 or not (p[j - 1].isalnum() or p[j - 1] == "_"):
            continue
        item = p[j + 2:i]
        if not LIST_ITEM.fullmatch(item) or re.search(r"\b(?:and|or)\b", item):
            continue
        if m.group(1).strip("[(").lower() in CLAUSE_WORDS:
            continue
        if re.fullmatch(r"\d{4}", item) and MONTH_DAY.search(p, 0, j + 2):
            continue
        if any(0 <= p.find(ok) <= i < p.find(ok) + len(ok) for ok in SERIAL_OK):
            continue
        return True
    return False


def check_style(doc):
    for n, line in enumerate(doc.lines, 1):
        if n in doc.code:
            continue
        p = prose(re.sub(r"\[[^\]]*\]\(", "[link](", line) if doc.rel in EVIDENCE else line)
        if "—" in p:
            err(doc.rel, n, "em dash")
        if ";" in p:
            err(doc.rel, n, "semicolon in prose")
        named = p
        for name in NAMES:
            named = named.replace(name, "")
        m = CONTRACTION.search(named)
        if m:
            err(doc.rel, n, "contraction: %s" % m.group(0))
        # Link text is often a publisher's title, kept as written: the next two
        # checks read the line with each link's text replaced by "link".
        plain = prose(re.sub(r"\[[^\]]*\]\(", "[link](", line))
        for name in NAMES:
            plain = plain.replace(name, "")
        if serial_comma(plain):
            warn(doc.rel, n, "possible serial comma")
        low = plain.lower()
        for word in BRITISH:
            if word in low:
                warn(doc.rel, n, "possible British spelling: %s" % word)


def check_links(doc, docs):
    here = os.path.dirname(doc.rel)
    for n, line in enumerate(doc.lines, 1):
        if n in doc.code:
            continue
        for _text, target in LINK_RE.findall(re.sub(r"`[^`]*`", "", line)):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                continue
            path, _, anchor = target.partition("#")
            rel = os.path.normpath(os.path.join(here, path)).replace(os.sep, "/") if path else doc.rel
            if rel not in docs:
                if rel not in (EDITION, INDEX) and not os.path.exists(os.path.join(ROOT, rel)):
                    err(doc.rel, n, "link target does not exist: %s" % target)
                continue
            if anchor and anchor not in docs[rel].anchors:
                err(doc.rel, n, "anchor not found: %s" % target)


def check_sources(docs, report):
    """A dated or legal claim carries its link at the claim."""
    external = re.compile(r"\]\(https?://")
    doc = docs.get(REGULATIONS)
    if doc:
        name, start, found = None, 0, False
        for n, line in enumerate(doc.lines + ["### end"], 1):
            m = HEADING_RE.match(line)
            if m:
                if name and not found:
                    report(doc.rel, start, "regime entry has no Sources line with a link: %s" % name)
                name = plain(m.group(2)) if m.group(1) == "###" and n <= len(doc.lines) else None
                start, found = n, False
            elif name and line.startswith("- Sources:") and external.search(line):
                found = True
    doc = docs.get(RADAR)
    if doc:
        section = ""
        for n, line in enumerate(doc.lines, 1):
            m = HEADING_RE.match(line)
            if m:
                section = m.group(2).lower()
            elif line.startswith("- ") and not external.search(line):
                if "radar" in section or re.search(r"\b20\d\d\b", prose(line)):
                    report(doc.rel, n, "dated entry has no source link")
    for rel, d in docs.items():
        if rel in REFERENCE_PAGES or rel in (FRONT, PORTAL):
            continue
        for n, line in enumerate(d.lines, 1):
            m = MARK_RE.match(line)
            if m and m.group(3) and m.group(3) != "house convention" and "](" not in m.group(3):
                report(rel, n, "a basis that names a law or a standard has no link")


def check_crosswalk(docs):
    """The crosswalk in the accessibility module lists every criterion once and names
    every check whose basis links to a criterion."""
    doc = docs.get(ACCESSIBILITY)
    rows = {}
    for n, line in enumerate(doc.lines if doc else [], 1):
        m = re.match(r"^\| \[[^\]]+\]\(%s([a-z0-9-]+)\) \| (?:A|AA) \| (.+) \|$" % re.escape(WCAG), line)
        if m:
            if m.group(1) in rows:
                err(doc.rel, n, "criterion listed twice in the crosswalk: %s" % m.group(1))
            rows[m.group(1)] = m.group(2)
    if not rows:
        return
    if len(rows) != WCAG_CRITERIA:
        err(doc.rel, 1, "the crosswalk lists %d criteria, not %d" % (len(rows), WCAG_CRITERIA))
    for d in docs.values():
        for c in d.checks:
            for anchor in re.findall(re.escape(WCAG) + r"([a-z0-9-]+)", c["basis"]):
                if anchor not in rows:
                    err(c["file"], c["line"], "%s: its basis links a criterion the crosswalk does not list: %s" % (c["id"], anchor))
                elif not re.search(r"\b%s\b" % c["id"], rows[anchor]):
                    err(c["file"], c["line"], "%s: the crosswalk row for %s does not name it" % (c["id"], anchor))


def check_external(docs):
    """Request every external link. Slow, and it depends on other people's servers,
    so it runs only when asked for and never fails the ordinary check."""
    import concurrent.futures
    import urllib.error
    import urllib.request
    where = {}
    for rel, doc in docs.items():
        if rel in (INDEX, EDITION):
            continue
        for n, line in enumerate(doc.lines, 1):
            for _text, target in LINK_RE.findall(line):
                if target.startswith("http"):
                    where.setdefault(target.split("#")[0], []).append("%s:%d" % (rel, n))
    agent = "Mozilla/5.0 (compatible; link check)"

    def ask(url):
        for method in ("HEAD", "GET"):
            request = urllib.request.Request(url, method=method, headers={"User-Agent": agent})
            try:
                with urllib.request.urlopen(request, timeout=30) as response:
                    return response.status
            except urllib.error.HTTPError as error:
                status = error.code
            except Exception as error:   # DNS, TLS, timeout
                status = type(error).__name__
        return status

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        results = dict(zip(sorted(where), pool.map(ask, sorted(where))))
    bad = [(url, status) for url, status in sorted(results.items()) if status != 200]
    for url, status in bad:
        print("%s  %s  (%s)" % (status, url, ", ".join(where[url][:3])))
    print("links: %d requested, %d did not answer 200. A 403 or 429 often means the server "
          "refuses scripts: open those by hand." % (len(results), len(bad)))
    return 0


def edition_order(portal, docs):
    order = [FRONT, PORTAL]
    for _text, target in LINK_RE.findall(docs[FRONT].text + "\n" + portal.text):
        path = target.partition("#")[0]
        if path.split("/")[0] in SHELVES and path in docs and path not in order and path != INDEX \
                and path not in EVIDENCE:
            order.append(path)
    for rel in docs:
        if rel not in order and rel != INDEX and rel not in EVIDENCE:
            err(rel, 1, "not linked from the front page or Getting started")
            order.append(rel)
    return order


def build_edition(order, docs):
    titles = dict((rel, slug(docs[rel].title or rel)) for rel in order)
    out = []
    for rel in order:
        doc = docs[rel]
        here = os.path.dirname(rel)

        def relink(m, here=here, rel=rel):
            text, target = m.group(1), m.group(2)
            if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                return m.group(0)
            path, _, anchor = target.partition("#")
            dest = os.path.normpath(os.path.join(here, path)).replace(os.sep, "/") if path else rel
            if dest == EDITION:
                return text
            if dest not in titles:
                return "[%s](%s)" % (text, dest + ("#" + anchor if anchor else ""))
            return "[%s](#%s)" % (text, anchor or titles[dest])

        fence = False
        for line in doc.lines:
            if line.startswith("```"):
                fence = not fence
            elif not fence:
                if rel != FRONT and HEADING_RE.match(line):
                    line = "#" + line if not line.startswith("######") else line
                line = LINK_RE.sub(relink, line)
            out.append(line)
            if rel == FRONT and line.startswith("# ") and not fence:
                out += ["", "> This is the full edition: the front page, Getting started and every module in one file, built by "
                        "`tools/check.py`. Do not edit it. It is longer than 100,000 characters, so a tool "
                        "that reads in windows of that size will not see all of it in one read. Such a "
                        "tool should load Getting started and the modules it needs instead."]
        while out and out[-1] == "":
            out.pop()
        out += ["", ""]
    return "\n".join(out).rstrip("\n") + "\n"


def plain(text):
    """Text without link targets, for the index."""
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)


def regimes_by_tag(docs):
    """Regime entries of the regulations page, by the tags their Tags line names."""
    out, name = {}, None
    doc = docs.get("reference/regulations.md")
    for line in (doc.lines if doc else []):
        m = HEADING_RE.match(line)
        if m:
            name = plain(m.group(2)).strip() if m.group(1) == "###" else None
            if name and len(name) > 60:
                name = name[:57].rsplit(" ", 1)[0] + "..."
        elif name and line.startswith("- Tags:"):
            for tag in re.findall(r"`([a-z0-9-]+)`", line):
                out.setdefault(tag, []).append(name)
    return out


def build_index(docs, families, tags):
    checks = sorted((c for d in docs.values() for c in d.checks), key=lambda c: (c["file"], c["line"]))
    out = ["# Index of checks", "",
           "Generated by `tools/check.py`. Do not edit it. It lists every family, every tag with what "
           "it brings, and every identifier with its opening words.", "", "## Families", "",
           "| Family | Home | Checks | Next free |", "|---|---|---|---|"]
    by_family = {}
    for c in checks:
        by_family.setdefault(c["id"].split("-")[0], []).append(int(c["id"].split("-")[1]))
    for fam in sorted(families):
        nums = by_family.get(fam, [])
        home = os.path.relpath(families[fam], "reference").replace(os.sep, "/")
        out.append("| %s | [%s](%s) | %d | %s-%03d |" % (fam, home, home, len(nums), fam, max(nums or [0]) + 1))

    out += ["", "## By tag", "",
            "For each tag: the modules that apply as a whole when it holds, the checks whose mark names "
            "it, and the regimes it usually brings.", ""]
    regimes = regimes_by_tag(docs)
    for tag in sorted(tags):
        parts = []
        mods = ["[%s](%s)" % (d.title, os.path.relpath(rel, "reference").replace(os.sep, "/"))
                for rel, d in sorted(docs.items()) if d.applies and "`%s`" % tag in d.applies]
        if mods:
            parts.append("module " + ", ".join(mods))
        ids = [c["id"] for c in checks if "`%s`" % tag in c["when"]]
        if ids:
            parts.append(", ".join(ids))
        if tag in regimes:
            parts.append("Regimes: " + ", ".join(regimes[tag]))
        out.append("- `%s`: %s" % (tag, ". ".join(parts) if parts else "no check names it"))

    out += ["", "## Checks by module"]
    current = None
    for c in checks:
        if c["file"] != current:
            current = c["file"]
            target = os.path.relpath(current, "reference").replace(os.sep, "/")
            out += ["", "### [%s](%s)" % (docs[current].title or current, target), ""]
        words = plain(c["statement"])
        if len(words) > 80:
            words = words[:77].rsplit(" ", 1)[0] + "..."
        out.append("- %s %s" % (c["id"], words))
    return "\n".join(out) + "\n"


BARE_ID = re.compile(r"(?<![\w\[#/*-])(%s)(?![\w\]*-])" % ID)
PROTECTED = re.compile(r"(`[^`]*`|\[[^\]]*\]\([^)]*\)|<[^>]+>|\*\*%s\*\*)" % ID)


def link_identifiers(rel, text, where):
    """Return text with every bare identifier linked to its check. Code spans, links,
    HTML, the bold identifier that defines a check, headings and fenced blocks are left alone."""
    here = os.path.dirname(rel)
    out, fence = [], False
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
            out.append(line)
            continue
        if fence or HEADING_RE.match(line):
            out.append(line)
            continue
        parts = PROTECTED.split(line)

        def link(m):
            ident = m.group(1)
            if ident not in where:
                return ident
            target = where[ident]
            if target == rel:
                return "[%s](#%s)" % (ident, ident.lower())
            return "[%s](%s#%s)" % (ident, os.path.relpath(target, here or ".").replace(os.sep, "/"), ident.lower())
        for i in range(0, len(parts), 2):
            parts[i] = BARE_ID.sub(link, parts[i])
        out.append("".join(parts))
    return "\n".join(out)


def main():
    build = "--build" in sys.argv[1:]
    docs = dict((rel, Doc(rel)) for rel in all_files())
    if "--links" in sys.argv[1:]:
        for rel in ROOT_PAGES:
            if os.path.exists(os.path.join(ROOT, rel)):
                docs[rel] = Doc(rel)
        return check_external(docs)
    portal = docs[PORTAL]
    tags = load_vocabulary(portal)
    families = load_families(portal)
    unconverted = [rel for rel, d in docs.items() if not d.converted]

    for rel, doc in docs.items():
        if not doc.converted or rel == INDEX:
            continue
        for anchor, count in doc.anchors.items():
            if count > 1 and re.match(r"^[a-z0-9]+-\d{3}$", anchor):
                err(rel, 1, "anchor %s is defined %d times" % (anchor, count))
        if rel not in (FRONT, PORTAL):
            parse_module(doc, tags)
        check_style(doc)
        check_links(doc, docs)

    check_sources(docs, err)
    check_crosswalk(docs)

    seen = {}
    for doc in docs.values():
        for c in doc.checks:
            if c["id"] in seen:
                err(c["file"], c["line"], "%s is already defined in %s" % (c["id"], seen[c["id"]]))
            seen[c["id"]] = c["file"]
            fam = c["id"].split("-")[0]
            if fam not in families:
                err(c["file"], c["line"], "family %s is not declared in the module index" % fam)
    for rel, doc in docs.items():
        if not doc.converted or rel == INDEX:
            continue
        for n, line in enumerate(doc.lines, 1):
            if n in doc.code:
                continue
            for ident in re.findall(r"\b(%s)\b" % ID, prose(line)):
                if ident.split("-")[0] in families and ident not in seen:
                    err(rel, n, "unknown identifier %s" % ident)

    for rel in ROOT_PAGES:
        if os.path.exists(os.path.join(ROOT, rel)):
            page = Doc(rel)
            check_style(page)
            check_links(page, docs)
            for n, line in enumerate(page.lines, 1):
                if n not in page.code:
                    for ident in re.findall(r"\b(%s)\b" % ID, prose(line)):
                        if ident.split("-")[0] in families and ident not in seen:
                            err(rel, n, "unknown identifier %s" % ident)

    # every identifier in a hand-written page links to its check
    relinked = 0
    for rel in [r for r in docs if r not in (INDEX, EDITION)] + [r for r in ROOT_PAGES if os.path.exists(os.path.join(ROOT, r))]:
        text = read(rel)
        linked = link_identifiers(rel, text, seen)
        if linked == text:
            continue
        if build:
            with open(os.path.join(ROOT, rel), "w", encoding="utf-8") as f:
                f.write(linked)
            relinked += 1
        else:
            for n, (a, b) in enumerate(zip(text.split("\n"), linked.split("\n")), 1):
                if a != b:
                    err(rel, n, "an identifier is not linked: run with --build")
                    break
    if relinked:
        del errors[:]
        del warnings[:]
        return main()

    for rel, doc in docs.items():
        if rel != INDEX and len(doc.text) > SIZE_LIMIT:
            err(rel, 1, "%d characters, over the limit of %d" % (len(doc.text), SIZE_LIMIT))

    order = edition_order(portal, docs)
    generated = {EDITION: build_edition(order, docs), INDEX: build_index(docs, families, tags)}

    # every tag is used, and every in-document link of the full edition has one target
    used = set(re.findall(r"`([a-z0-9-]+)`", " ".join([c["when"] for d in docs.values() for c in d.checks]
                                                      + [d.applies or "" for d in docs.values()])))
    used |= set(regimes_by_tag(docs))
    for tag in sorted(tags - used):
        warn(PORTAL, 1, "tag `%s` is not named by any check, module or regime" % tag)
    anchors = {}
    fence = False
    for line in generated[EDITION].split("\n"):
        if line.startswith("```"):
            fence = not fence
        if fence:
            continue
        m = HEADING_RE.match(line)
        if m:
            key = slug(m.group(2))
            anchors[key] = anchors.get(key, 0) + 1
        for a in re.findall(r'<a id="([^"]+)"></a>', line):
            anchors[a] = anchors.get(a, 0) + 1
    for target in sorted(set(re.findall(r"\]\(#([^)\s]+)\)", generated[EDITION]))):
        if anchors.get(target, 0) == 0:
            err(EDITION, 1, "the full edition links to #%s, which it does not hold" % target)
        elif anchors[target] > 1:
            err(EDITION, 1, "the full edition links to #%s, which %d headings share" % (target, anchors[target]))
    for rel, text in generated.items():
        full = os.path.join(ROOT, rel)
        if build:
            with open(full, "w", encoding="utf-8") as f:
                f.write(text)
        elif not os.path.exists(full):
            warn(rel, 1, "not built yet: run with --build")
        elif read(rel) != text:
            err(rel, 1, "out of date: run with --build")

    # glossary coverage: a short name used in two or more files should have an entry
    if GLOSSARY in docs:
        known = set()
        for line in docs[GLOSSARY].lines:
            m = re.match(r"^\| ([^|]+) \|", line)
            if m:
                for part in re.split(r" and |, |[ -]", m.group(1).replace("`", "")):
                    known.add(part.strip())
        seen_in = {}
        for rel, doc in docs.items():
            if rel in (INDEX, GLOSSARY, "reference/sources.md") or rel in EVIDENCE:
                continue
            text = re.sub(r"\b%s\b" % ID, " ", " ".join(prose(l) for n, l in enumerate(doc.lines, 1) if n not in doc.code))
            for word in set(re.findall(r"\b[A-Z][A-Z0-9]{1,7}\b", text)):
                seen_in.setdefault(word, set()).add(rel)
        for word in sorted(seen_in):
            if len(seen_in[word]) >= 2 and word not in known and word not in COMMON and word not in families:
                warn(GLOSSARY, 1, "%s is used in %d files and has no glossary entry" % (word, len(seen_in[word])))

    n_checks = sum(len(d.checks) for d in docs.values())
    print("files: %d (%d not yet converted) | checks: %d | families: %d | tags: %d"
          % (len(docs), len(unconverted), n_checks, len(families), len(tags)))
    print("largest files: " + ", ".join("%s %d" % (rel, len(d.text)) for rel, d in
                                        sorted(docs.items(), key=lambda kv: -len(kv[1].text))[:4]))
    print("full edition: %d characters" % len(generated[EDITION]))
    if "--warnings" in sys.argv[1:]:
        for w in warnings:
            print("warning: " + w)
    else:
        print("warnings: %d (show with --warnings)" % len(warnings))
    for e in errors:
        print("ERROR: " + e)
    print("RESULT: %s" % ("FAIL, %d errors" % len(errors) if errors else "pass"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
