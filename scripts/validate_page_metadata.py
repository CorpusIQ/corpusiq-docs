#!/usr/bin/env python3
"""Page-metadata gate: blocks the classes of corruption that reached production.

Two defect classes each shipped to live pages because nothing checked them:

1. DUPLICATE FOOTER LINES. A footer appender ran twice on the same page, so the
   closing italic line rendered twice. Recovered across 150+ pages (docs/ and
   hermes/) on 2026-10-24.
2. DANGLING TITLES. ``docs_perfection.compact()`` cut titles at 60 characters
   and left the last word a connective ("...Native Web Workspace for"), which
   became the <title> tag: the SERP headline read as broken text.
3. LEAKED GITHUB ALERT MARKERS. Release bodies fetched from upstream open with
   `> [!NOTE]`, which MkDocs Material has no syntax for: the marker rendered as
   literal text on v1.0.0 and v1.0.2 and became the changelog index Highlights
   cell for v1.0.0 (2026-12-12).

Warnings (reported, not fatal -- the render hook caps description length):

3. Descriptions longer than 160 characters (``scripts/hooks/
   truncate_meta_description.py`` trims them at a clean boundary at build time).
4. Descriptions that do not end on terminal punctuation (a style question, not
   corruption -- only a dangling connective is a defect).

Usage:
    python3 scripts/validate_page_metadata.py [--warn] [--fix] [repo-root]

--fix repairs dangling titles by rebuilding them from the page H1 (only when
the current title is a strict prefix of the H1, so an intentional short title
is never overwritten). Exit 1 on any fatal finding (fail closed).
"""
import os
import re
import sys

DANGLING = {
    'a', 'an', 'and', 'as', 'at', 'but', 'by', 'for', 'from', 'in', 'into',
    'is', 'it', 'its', 'of', 'on', 'or', 'the', 'to', 'via', 'vs', 'with',
    'your', 'that', 'this', 'those', 'without', 'plus',
    # 2026-10-24: vocabulary gap. "…live access to your business data across."
    # shipped to a live page because 'across' was not in this set, so the gate
    # that exists to catch dangling connectives passed it. Only words that can
    # NEVER end a sentence belong here (adverb-capable words like 'out', 'up',
    # 'off', 'since' stay out: they end legitimate phrases such as 'ships out').
    'across', 'over', 'between', 'through', 'within', 'under',
    'above', 'below', 'behind', 'against', 'among', 'around', 'before',
    'after', 'during', 'until', 'per', 'than', 'whether', 'nor', 'because',
    'although', 'unless', 'toward', 'towards', 'onto', 'upon', 'near',
    'beyond', 'despite', 'except', 'inside', 'outside', 'throughout',
    'alongside', 'regarding', 'including', 'any',
    # NOTE 'about' and 'each' are deliberately absent: preposition stranding /
    # legit ellipsis ("...No One Is Talking About", "...setup steps for each.")
    # are correct English and would make this gate fail on good copy.
}
# Dropped function words inside a phrase: "The largest collection agents the
# internet." shipped live (the of/on were lost by a bulk writer) and no local
# check could see it, because the sentence ends on a valid noun. The signature
# is a head noun, a plural, then a determiner with no preposition between them.
DROPPED_PREP = re.compile(
    r'\b(collection|set|range|list|directory|number|group|suite|library|'
    r'stack|layer|marketplace|choice)\s+[a-z]+s\s+(the|a|an)\b', re.I)

SKIP_DIRS = {'.git', 'site', 'node_modules', '.cache', '__pycache__'}
MAX_DESC = 160
MAX_TITLE = 60

# 2026-12-12: GITHUB ALERT MARKERS LEAKED TO LIVE PAGES. Upstream release bodies
# open with a GitHub-flavoured alert (`> [!NOTE]`), and MkDocs Material has no
# syntax for it: the marker rendered as literal text at the top of v1.0.0 and
# v1.0.2, the v1.0.0 FAQ answer was the marker alone, and the changelog index
# Highlights cell for v1.0.0 read "[!NOTE]". Only a BLOCKQUOTE marker, or a
# marker alone on its line, is a defect: the same token inside inline code is
# legitimate prose ("that should print the `[!IMPORTANT]` block").
ALERT_MARKER = re.compile(r'^\[!(?:NOTE|IMPORTANT|WARNING|TIP|CAUTION)\]$')


def alert_leaks(text):
    """Line numbers carrying a leaked GitHub alert marker (blockquote or bare).

    Fence-aware: a marker shown inside a fenced code block is quoted output,
    not a rendering defect.
    """
    hits, fenced = [], False
    for i, ln in enumerate(text.split('\n'), 1):
        s = ln.strip()
        if s.startswith('```') or s.startswith('~~~'):
            fenced = not fenced
            continue
        if fenced:
            continue
        s = re.sub(r'^(?:>\s*)+', '', s)
        if ALERT_MARKER.match(s):
            hits.append(i)
    return hits

# 2026-11-12: DESCRIPTION TAIL TRUNCATION. A bulk writer (2026-11-01) and the
# freshness lane (2026-11-12, two pages) shortened `description:` values in
# place by deleting the tail. The dangling() vocabulary caught the cases that
# ended on a connective; the ones that ended on a NOUN passed every gate and
# shipped as live meta descriptions reading "... Deterministic at the host",
# "... Sourced from SEC proxy filings, not", "... faithful design-to-code, not".
# Two signatures, both requiring no terminal punctuation so complete
# descriptions (many legitimately run to 160 without a period) stay untouched:
#   1. CUT_WORD  - the last word can never close a sentence ('not' included;
#                  dangling() keeps it out of the title rule because "...are
#                  not." is legitimate English).
#   2. CUT_IN_BODY - the description's trailing 40 or 30 characters appear in
#                  the page body followed by more words that run to a sentence
#                  end, i.e. the description is a cut quote of page copy.
# The 22-character tier is deliberately NOT fatal: at that length a coincidence
# with unrelated body copy is common. The repair tool uses it.
CUT_WORDS = frozenset((
    'not', 'these', 'both', 'either', 'nor', 'and', 'or', 'the', 'of', 'to',
    'for', 'with', 'a', 'an', 'at', 'in', 'on', 'by', 'from', 'as', 'that',
    'which', 'is', 'are', 'was', 'were', 'be', 'been', 'vs', 'via', 'plus',
    'between', 'across', 'through', 'into', 'than', 'including', 'such',
))
DESC_TERM = re.compile(r'[.!?"\')\]]\s*$')


def _plain_body(text):
    m = re.match(r'^---\n.*?\n---\n(.*)$', text, re.S)
    body = m.group(1) if m else text
    body = re.sub(r'[*_`#>\[\]()]', ' ', body)
    return re.sub(r'\s+', ' ', body).strip().lower()


def desc_cut(desc, text):
    """Return a reason string when a live meta description was cut mid-sentence."""
    d = ' '.join(desc.split())
    if not d or len(d) > MAX_DESC or DESC_TERM.search(d):
        return None
    last = d.split(' ')[-1].strip('.,:;').lower()
    if last in CUT_WORDS:
        return 'CUT WORD: ...%s' % d[-40:]
    body = _plain_body(text)
    raw = re.match(r'^---\n.*?\n---\n(.*)$', text, re.S)
    raw = raw.group(1) if raw else text
    dn = d.lower()
    for n in (40, 30, 22):
        if len(dn) < n:
            continue
        tail = dn[-n:]
        start = 0
        while True:
            i = body.find(tail, start)
            if i < 0:
                break
            start = i + 1
            after = body[i + len(tail):i + len(tail) + 200]
            if not re.match(r'\s+[A-Za-z0-9]', after) or not re.search(r'[.!?]', after):
                continue
            # A cut lands mid-sentence, so the body continues in lower case. An
            # upper-case continuation is the next sentence (the description was
            # complete and the body simply says more) - the 22-character tier is
            # only trustworthy with this filter.
            if n <= 22 and not re.match(r'\s+[a-z0-9]', after):
                continue
            if _match_is_heading(raw, tail):
                continue  # the phrase is a section heading, not cut prose
            return 'CUT IN BODY: ...%s || %s' % (d[-36:], after[:42].strip())
    return None


def _match_is_heading(raw, tail):
    """True when every occurrence of `tail` in the raw body sits on a heading line.

    2026-11-12: "Production guide ... coordination strategies" matched its own
    "## Coordination Strategies" heading and read as a truncation. Prose and
    heading text are the same words, so the line marker is the discriminator.
    """
    seen = False
    low = raw.lower()
    start = 0
    while True:
        i = low.find(tail, start)
        if i < 0:
            break
        seen = True
        line_start = raw.rfind('\n', 0, i) + 1
        line = raw[line_start:raw.find('\n', i) if raw.find('\n', i) >= 0 else len(raw)]
        if not line.lstrip().startswith('#'):
            return False
        start = i + 1
    return seen

# 2026-11-01: repeated brand suffix in the <title>. The site template renders
# page.meta.title verbatim, so a title authored as "Supabase - CorpusIQ Docs -
# CorpusIQ Docs" reaches the SERP twice brand-suffixed. Measured cost: the
# worst offender (a catalog page with this exact defect) held 7,483 impressions
# at position 6.5 over 90 days with 3 clicks, a 0.04% CTR.
BRAND_TAIL = re.compile(r'(?:\s*[-|\u2013\u2014]\s*CorpusIQ(?:\s+Docs)?)+\s*$', re.I)
DOUBLE_BRAND = re.compile(r'CorpusIQ\s+Docs\s*[-|]\s*CorpusIQ\s*$', re.I)


def brand_dupe(title):
    """True when the brand suffix is repeated in a title."""
    t = title.strip()
    if t.count('CorpusIQ Docs') > 1:
        return True
    if DOUBLE_BRAND.search(t):
        return True
    if re.search(r'(?:\s*[-|]\s*CorpusIQ\s*){2,}$', t, re.I):
        return True
    return False


def unbrand(title):
    """Collapse repeated brand suffixes into one, or drop them if the base is long."""
    base = title.strip()
    while True:
        stripped = BRAND_TAIL.sub('', base).strip()
        if stripped == base:
            break
        base = stripped
    if not base:
        return None
    # A base that already ends in the brand needs no second suffix.
    if re.search(r'CorpusIQ(\s+Docs)?$', base, re.I):
        return base
    if len(base) > MAX_TITLE - len(' - CorpusIQ Docs'):
        return base
    return base + ' - CorpusIQ Docs'



def pages(root):
    # 2026-11-12: a FILE argument used to scan nothing (os.walk on a file yields
    # no directories), so `validate_page_metadata.py some-page.md` printed
    # "RESULT: PASS" for a page that would have blocked a commit. Scan the file.
    if os.path.isfile(root):
        if root.endswith('.md'):
            yield root
        return
    for dp, dirs, fns in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in fns:
            if f.endswith('.md'):
                yield os.path.join(dp, f)


def frontmatter(text):
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    return m.group(1) if m else None


def value(fm, key):
    m = re.search(r'(?m)^%s:\s*(.*)$' % key, fm)
    if not m:
        return None
    v = m.group(1).strip()
    if re.fullmatch(r'>-?|\|', v):
        return None  # YAML block scalar: the value is on the following lines
    return v.strip('"')


def h1_of(text):
    m = re.search(r'(?m)^#\s+(.+)$', text)
    return m.group(1).strip() if m else None


def dangling(title):
    s = title.strip()
    if not s:
        return True
    if s.endswith('...') or s[-1] in '&|,;:/-+':
        return True
    last = re.split(r'\s+', s)[-1].strip('.,:;').lower()
    if last in DANGLING or not last:
        return True
    # 2026-10-29: a bare count after a function word is a title cut at 60 chars
    # ("...25% Recurring Commission for 3" - the "Years" was lost). A number is
    # not a dangling connective, so the vocabulary set could never see this.
    toks = [t.strip('.,:;') for t in re.split(r'\s+', s) if t.strip()]
    if len(toks) >= 2 and re.fullmatch(r'\d+', toks[-1]) and \
            toks[-2].lower() in ('for', 'of', 'to', 'in', 'with', 'at', 'by',
                                 'within', 'across', 'over', 'up', 'from'):
        return True
    # 2026-10-29: a phrase cut in front of an interrogative ("...Manual Reports
    # - What", "...and Why") ends on a word that can legitimately close a title
    # ("No One Is Talking About" style), so the vocabulary set missed it too.
    # The tell is the separator or conjunction immediately before it.
    core = re.sub(r'\s*\([^()]*\)\s*$', '', s).strip()
    if re.search(r'[-:|]\s*(what|why|how|who|when|which|where)$', core, re.I):
        return True
    if re.search(r'\b(and|or|but)\s+(what|why|how|who|when|which|where)$', core, re.I):
        return True
    return False


def retitle(title, h1):
    """Longest prefix of the H1 that fits MAX_TITLE and does not end dangling."""
    if not h1 or not h1.lower().startswith(title.strip().lower()):
        return None
    words = h1.split()
    best = None
    for i in range(1, len(words) + 1):
        cand = ' '.join(words[:i]).rstrip(' ,;:.-')
        if len(cand) > MAX_TITLE:
            break
        if not dangling(cand) and len(cand) >= 25:
            best = cand
    return best


def main(argv):
    warn = '--warn' in argv
    do_fix = '--fix' in argv
    args = [a for a in argv[1:] if not a.startswith('-')]
    root = os.path.abspath(args[0]) if args else os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))

    dup_footer, bad_title, long_desc, open_desc, fixed = [], [], 0, 0, []
    rebranded = []
    alert = []
    scanned = 0
    for p in pages(root):
        scanned += 1
        rel = os.path.relpath(p, root)
        try:
            text = open(p, encoding='utf-8', errors='replace').read()
        except OSError:
            continue

        lines = [l.strip() for l in text.split('\n') if l.strip()]
        for i in range(1, len(lines)):
            ln = lines[i]
            if (ln == lines[i - 1] and ln.startswith('*') and ln.endswith('*')
                    and len(ln) >= 40 and 'This Hermes repo' not in ln):
                dup_footer.append(rel)
                break

        leaks = alert_leaks(text)
        if leaks:
            alert.append((rel, leaks[:3]))

        fm = frontmatter(text)
        if not fm:
            continue
        title = value(fm, 'title')
        if title and brand_dupe(title):
            new = unbrand(title) if do_fix else None
            if new and new != title:
                t2 = re.sub(r'(?m)^title:.*$', 'title: "%s"' % new.replace('"', "'"),
                            text, count=1)
                open(p, 'w', encoding='utf-8').write(t2)
                rebranded.append((rel, title, new))
            elif new == title:
                pass
            else:
                bad_title.append((rel, 'DUPLICATE BRAND: %s' % title))
        elif title and dangling(title):
            new = retitle(title, h1_of(text)) if do_fix else None
            if new:
                t2 = re.sub(r'(?m)^title:.*$', 'title: "%s"' % new.replace('"', "'"),
                            text, count=1)
                open(p, 'w', encoding='utf-8').write(t2)
                fixed.append((rel, title, new))
            else:
                bad_title.append((rel, title))
        elif title and len(title) > MAX_TITLE:
            bad_title.append((rel, 'LEN %d: %s' % (len(title), title)))
        elif title and DROPPED_PREP.search(title):
            bad_title.append((rel, 'TITLE DROPPED WORD: ...%s' % title[-50:]))

        desc = value(fm, 'description')
        if desc:
            cut = desc_cut(desc, text)
            if cut:
                bad_title.append((rel, 'DESC %s' % cut))
            elif dangling(desc):
                bad_title.append((rel, 'DESC DANGLING: ...%s' % desc[-40:]))
            elif DROPPED_PREP.search(desc):
                bad_title.append((rel, 'DESC DROPPED WORD: %s'
                                  % DROPPED_PREP.search(desc).group(0)))
            elif len(desc) > MAX_DESC:
                long_desc += 1
            elif not re.search(r'[.!?"\')\]]\s*$', desc):
                open_desc += 1

    total = len(dup_footer) + len(bad_title) + len(alert)
    print('page-metadata gate: %s' % os.path.relpath(root))
    print('  pages scanned            : %d' % scanned)
    print('  duplicate footer lines   : %d' % len(dup_footer))
    print('  dangling/invalid titles  : %d' % len(bad_title))
    print('  leaked alert markers     : %d' % len(alert))
    print('  titles repaired from H1  : %d' % len(fixed))
    print('  titles with single brand : %d' % len(rebranded))
    print('  (warn) descriptions >160 : %d' % long_desc)
    print('  (warn) no terminal punct : %d' % open_desc)
    for rel in dup_footer[:20]:
        print('   [dup-footer] %s' % rel)
    for rel, t in bad_title[:20]:
        print('   [title] %s | %s' % (rel, t))
    for rel, lns in alert[:20]:
        print('   [alert] %s lines %s' % (rel, lns))
    for rel, old, new in fixed[:20]:
        print('   [fixed] %s | %s -> %s' % (rel, old, new))
    for rel, old, new in rebranded[:20]:
        print('   [brand] %s | %s -> %s' % (rel, old, new))
    if scanned == 0:
        # A gate that scans nothing and prints PASS is worse than no gate: it
        # certifies a tree it never read.
        print('RESULT: FAIL (no markdown pages found under %s)' % os.path.relpath(root))
        return 1
    if total:
        print('RESULT: %s (%d findings)' % ('warn' if warn else 'FAIL', total))
        return 0 if warn else 1
    print('RESULT: PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
