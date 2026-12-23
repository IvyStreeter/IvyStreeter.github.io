#!/usr/bin/env python3
"""Convert the bookdown index.rmd into a Quartz-ready Obsidian vault.

Usage: python3 -I convert.py <repo_dir> <out_content_dir>
Every source line is accounted for; a report of all non-mechanical fixes is
written to <out>/../MIGRATION_REPORT.md by the caller (see FIXES list).
"""
import json, os, re, shutil, sys
from bs4 import BeautifulSoup

REPO, OUT = sys.argv[1], sys.argv[2]
SRC = os.path.join(REPO, "index.rmd")
raw = open(SRC, encoding="utf-8").read().split("\n")
FIXES = []

# ---------------------------------------------------------------- pre-fixes
# Each entry: original 1-based line -> (new_lines). Asserted so we never patch
# the wrong line if index.rmd changes.
def expect(n, startswith):
    assert raw[n - 1].startswith(startswith), (n, raw[n - 1][:80])

patch = {}  # line number -> list of replacement lines

expect(8306, "## Optimization, families of curves")
expect(8307, "4.2-4.4 [5th/6th/7th/8th editions]")
patch[8306] = [raw[8305] + " " + raw[8306]]
patch[8307] = []
FIXES.append("L8306-8307: heading 'Optimization, families of curves…' was split across two lines; joined into one heading (no words changed).")

expect(6316, r"\propto (\tilde{\sigma}^2)^{(\nu_0 + n)/2 - 1}")
patch[6316] = [r"\[", raw[6315]]
FIXES.append(r"L6316-6317: display equation had a closing '\]' but no opening '\['; added the opening delimiter.")

assert raw[7712].strip() == "###", repr(raw[7712])
patch[7713] = ["### 9/3 Course introduction and introduction to data mining"]
FIXES.append("L7713: empty '###' heading in Data Mining. Named it '9/3 Course introduction and introduction to data mining', the exact heading this section had on the published site before commit 52ee518 (found in git history).")

# The untitled Java/data-structures list (end of Bioinformatics) and the two
# '## Metropolis…' headings stay exactly where they are in index.rmd (user's
# choice); they are inside the L8143-8365 comment, so they become drafts.

# Monte Carlo Approximation: two sentences end in ':' with nothing after them.
# The R code and plots that followed them were removed from index.rmd but are
# preserved, at exactly these two places, in the old site's git history
# (commit c8bb3f4, weird-behaviors.html, inside a then-hidden draft section).
# Restore them in place. The code is knitr's formatR-tidied rendering (the .rmd
# of that time was never committed).
import subprocess
_old = subprocess.run(["git", "-C", REPO, "show", "c8bb3f4:weird-behaviors.html"],
                      capture_output=True, text=True, check=True).stdout
def _between(a, b):
    i = _old.index(a) + len(a)
    j = _old.index(b, i)
    blk = _old[i:j].strip("\n")
    blk = re.sub(r'<img src="index_files/figure-html/([^"]+)" width="960" />',
                 r"![[attachments/figure-html/\1]]", blk)
    blk = blk.replace("``` r", "```r")
    assert "<" not in blk.replace("<-", ""), blk[:200]
    return blk.split("\n")
_a1 = "In R, the Monte Carlo algorithm involves only a few commands:"
_a2 = "where 1 if condition is true, 0 otherwise. This can be calculated as:\\"
_blk1 = _between(_a1 + "\n\n", "\n\nIf you have two parameters")
_blk2 = _between(_a2 + "\n\n", "\n\nThis peak suggests")
_n1 = [i + 1 for i, l in enumerate(raw) if l.rstrip().endswith(_a1)]
_n2 = [i + 1 for i, l in enumerate(raw) if l.rstrip() == _a2]
assert len(_n1) == 1 and len(_n2) == 1, (_n1, _n2)
assert "monte-carlo-example-log-odds-1.png" in "\n".join(_blk1)
assert "monte-carlo-approximation-sampling-1.png" in "\n".join(_blk2)
patch[_n1[0]] = [raw[_n1[0] - 1], ""] + _blk1  # source already has a blank line next
patch[_n2[0]] = [raw[_n2[0] - 1], ""] + _blk2 + [""]
FIXES.append(f"L{_n1[0]} and L{_n2[0]} (Bayesian Statistics → Monte Carlo Approximation): both sentences ended in ':' with nothing after them. Restored the R code, its output and the two plots (monte-carlo-example-log-odds-1.png, monte-carlo-approximation-sampling-1.png) that followed them at exactly these spots in the old site's git history (commit c8bb3f4).")

# Chow 2019 (Journal Club): the captions were one figure off. There was no
# "Figure 3" caption, so each image from Fig3.jpg on sat under the next
# figure's caption, and Fig7.jpg was never embedded. Checked by viewing the
# images. At the user's request each caption now gets its own image, and the
# missing Figure 3 caption is added using the paper's own legend title
# (PMC6527362, author manuscript), without its final period to match the rest.
expect(316, "**Figure 4 Host-Derived CXCL9")
for _n, _old, _new in [(317, "Fig3", "Fig4"), (320, "Fig4", "Fig5"), (323, "Fig5", "Fig6"), (326, "Fig6", "Fig7")]:
    assert raw[_n - 1] == f"![ ](images/Chow2019/{_old}.jpg)", (_n, raw[_n - 1])
    patch[_n] = [f"![ ](images/Chow2019/{_new}.jpg)"]
patch[316] = ["**Figure 3 CXCR3 expressed on CD8+ T-cells is required for anti-PD-1-mediated CD8+ T cell activation**",
              "![ ](images/Chow2019/Fig3.jpg)", "", raw[315]]
FIXES.append("L316-326 (Journal Club, Chow 2019): captions were shifted by one (no 'Figure 3' caption; Fig7.jpg never embedded). Each caption now has its own image, and the missing Figure 3 caption was added with the paper's legend title from PMC6527362.")

# Chow 2019 prose: two figure numbers don't match the captions (approved by
# the user, 2026-12-23). The epigenetic-modulator result is Figure 6, and
# CD103+ DC-derived CXCL9 is Figure 5.
for _n, _old, _new in [(330, "to PD-1 immunotherapy (Figure 7).", "to PD-1 immunotherapy (Figure 6)."),
                       (334, "through chemokine CXCR3 (Figure 3)", "through chemokine CXCR3 (Figure 5)")]:
    assert raw[_n - 1].count(_old) == 1, (_n, raw[_n - 1][-200:])
    patch[_n] = [raw[_n - 1].replace(_old, _new)]
FIXES.append("L330 and L334 (Journal Club, Chow 2019 prose): 'epigenetically modulated … (Figure 7)' changed to Figure 6, and 'CD103+ Dendritic cells … through chemokine CXCR3 (Figure 3)' changed to Figure 5, to match the figure captions. Approved by the user.")

# L8143 '<!--' .. L8365 '-->' wraps everything from C++ to the end: it was never
# shown on the old site. Drop the delimiters; every note from there is a draft.
assert raw[8142].strip() == "<!--" and raw[8364].strip() == "-->", (raw[8142], raw[8364])
COMMENT_START, COMMENT_END = 8143, 8365
patch[8143] = []
patch[8365] = []
FIXES.append("L8143-8365: everything from 'C++ For Complete Beginners' to the end of index.rmd was inside one HTML comment (<!-- ... -->), so it never appeared on the old site. Removed the two comment delimiters and marked every note from that range draft: true (kept, not published).")

lines = []  # (orig_line_no, text)
for i, l in enumerate(raw, 1):
    if i in patch:
        for x in patch[i]:
            lines.append((i, x))
    else:
        lines.append((i, l))

# ---------------------------------------------------------------- parse tree
# Skip YAML front matter + setup chunk (build machinery, kept in archive).
first_h = next(k for k, (n, l) in enumerate(lines) if l.startswith("# "))
PREAMBLE = lines[:first_h]
lines = lines[first_h:]

class Sec:
    def __init__(s, level, title, line):
        s.level, s.title, s.line = level, title, line
        s.body, s.children, s.parent = [], [], None
root = Sec(0, "ROOT", 0)
stack = [root]
in_code = False
HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
for n, l in lines:
    if l.lstrip().startswith("```"):
        in_code = not in_code
    m = None if in_code else HEAD.match(l)
    if m:
        lvl = len(m.group(1))
        title = re.sub(r"\s*\{(\.unnumbered|-)\}\s*$", "", m.group(2)).strip()
        s = Sec(lvl, title, n)
        while stack[-1].level >= lvl:
            stack.pop()
        s.parent = stack[-1]
        stack[-1].children.append(s)
        stack.append(s)
    else:
        stack[-1].body.append((n, l))
assert not in_code

# ---------------------------------------------------------------- rendered R output from HTML
def html_chunk_groups(html_file, lang="r"):
    soup = BeautifulSoup(open(os.path.join(REPO, html_file), encoding="utf-8"), "html.parser")
    main = soup.select_one("section.normal") or soup
    groups, cur, last = [], None, None
    for el in main.find_all(["div", "pre"]):
        is_code = el.name == "div" and "sourceCode" in (el.get("class") or []) and el.find("pre", class_=lang)
        is_out = el.name == "pre" and not el.get("class") and el.parent.name != "div" or (
            el.name == "pre" and not el.get("class") and "sourceCode" not in (el.parent.get("class") or []))
        if not (is_code or is_out):
            continue
        if el.name == "pre" and el.find_parent("div", class_="sourceCode"):
            continue
        prev = el.find_previous_sibling()
        contiguous = cur is not None and prev is last
        if not contiguous:
            cur = []
            groups.append(cur)
        cur.append(("code" if is_code else "out", el.get_text()))
        last = el
    return groups

EXEC_CHUNKS = {}  # orig line of ```{r} -> list of output strings
def exec_chunk_lines(lo, hi, lang):
    return [n for n, l in lines if lo <= n <= hi and re.match(r"^```\{" + lang + r"\}\s*$", l)]
for html, lo, hi, lang in [("setup.html", 366, 531, "r"), ("deep-learning-1.html", 7621, 7702, "r"),
                     ("data-mining-discovery-and-exploration.html", 7703, 8143, "r")]:
    chunks = exec_chunk_lines(lo, hi, lang)
    groups = [g for g in html_chunk_groups(html, lang) if any(k == "code" for k, _ in g)]
    # keep only groups belonging to evaluated chunks: those that have output
    # or are r code; eval=FALSE chunks render as code with no output too, so
    # match by count of r-code groups vs total r chunks in range.
    all_r = [n for n, l in lines if lo <= n <= hi and re.match(r"^```\{" + lang + r"[\s,}]", l)]
    assert len(groups) == len(all_r), (html, len(groups), len(all_r))
    for n, g in zip(all_r, groups):
        outs = [t.rstrip("\n") for k, t in g if k == "out"]
        if n in chunks:
            EXEC_CHUNKS[n] = outs
        else:
            assert not outs, (html, n)

# The single evaluated C chunk (L6819) in CS50: knitr's compile log follows it on
# cs50.html. Plain ``` blocks also render as bare <pre>, so match it explicitly.
_c = [n for n, l in lines if re.match(r"^```\{c\}\s*$", l)]
assert _c == [6819], _c
_soup = BeautifulSoup(open(os.path.join(REPO, "cs50.html"), encoding="utf-8"), "html.parser")
_logs = [p for p in _soup.select("section.normal pre") if not p.get("class") and "clang" in p.get_text()]
assert len(_logs) == 1
EXEC_CHUNKS[6819] = [_logs[0].get_text().rstrip("\n")]

# The evaluated ```{bash} chunk 'brew install llvm' (L8184) inside the HTML
# comment: knitr still ran it, and its log sits (hidden) in the Data Mining page.
_b = [n for n, l in lines if re.match(r"^```\{bash\}\s*$", l)]
assert _b == [8184], _b
# The page holds it as raw markdown inside the same HTML comment.
_t = open(os.path.join(REPO, "data-mining-discovery-and-exploration.html"), encoding="utf-8").read()
_m = re.findall(r"``` bash\nbrew install llvm\n```\n\n```\n(.*?)\n```", _t, re.S)
assert len(_m) == 1
_outs = [_m[0]]
EXEC_CHUNKS[8184] = _outs

# Lines that the old site rendered as indented code blocks: keep them literally
# (no math conversion), as the old site did.
PRE_LINES = set()
import glob as _glob
for _h in _glob.glob(os.path.join(REPO, "*.html")):
    for _p in BeautifulSoup(open(_h, encoding="utf-8"), "html.parser").select("section.normal pre"):
        if not _p.get("class") and not _p.find_parent("div", class_="sourceCode"):
            for _x in _p.get_text().split("\n"):
                if "\\(" in _x or "\\[" in _x:
                    PRE_LINES.add(_x.strip())

# ---------------------------------------------------------------- prose transforms
def fix_inline(l):
    l = l.replace(r"\(\$j\)", r"\(\$j\)")  # keep literal; handled below
    def rep(m):
        inner = m.group(1).strip()
        return "$" + inner + "$"
    return re.sub(r"\\\((.*?)\\\)", rep, l)

def transform_body(body):
    out, in_code, cur_lang_chunk = [], False, None
    in_display = False
    raw_latex = False
    disp_ind = ""
    i = 0
    while i < len(body):
        n, l = body[i]
        s = l.lstrip()
        if s.startswith("```"):
            ind = l[: len(l) - len(s)]
            if not in_code:
                m = re.match(r"^```\{(\w+)[^}]*\}\s*$", s)
                if s.startswith("```{=latex}"):
                    # pandoc raw LaTeX block; MathJax showed it as display math
                    out.append(ind + "$$")
                    raw_latex = True
                elif m:
                    out.append(ind + "```" + m.group(1))
                    cur_lang_chunk = n if n in EXEC_CHUNKS else None
                else:
                    out.append(l)
                    cur_lang_chunk = None
                in_code = True
            else:
                out.append(ind + "$$" if raw_latex else l)
                raw_latex = False
                in_code = False
                if cur_lang_chunk is not None and EXEC_CHUNKS[cur_lang_chunk]:
                    out.append("")
                    out.append("Output:")
                    out.append("")
                    out.append(ind + "```text")
                    for o in EXEC_CHUNKS[cur_lang_chunk]:
                        out.extend(o.split("\n"))
                    out.append(ind + "```")
                cur_lang_chunk = None
            i += 1
            continue
        if in_code:
            out.append(l); i += 1; continue
        if l.startswith("    ") and l.strip() in PRE_LINES:
            out.append(l); i += 1; continue   # indented code on the old site
        # literal dollars in prose: $50,000 and $MAMBA_EXE
        l = re.sub(r"(?<![\\$(])\$(?=\d|[A-Z_]{3,})", r"\\$", l)
        l = l.replace("\\($j\\)", "$\\$j$")
        # images
        l = re.sub(r"!\[\s*\]\(images/([^)]+)\)", r"![[attachments/\1]]", l)
        def seg(p):  # inline math outside display; strip nested \( \) inside display
            return p.replace("\\(", "").replace("\\)", "") if in_display else fix_inline(p)
        # display math: put $$ on their own lines
        if r"\[" in l or r"\]" in l:
            ind = re.match(r"^\s*", l).group(0)
            parts = re.split(r"(\\\[|\\\])", l)
            buf = ""
            for p in parts:
                if p in (r"\[", r"\]"):
                    if buf.strip():
                        out.append(buf.rstrip())
                    if p == r"\[":
                        disp_ind = ind
                    # closing $$ takes the opening fence's indent: remark-math
                    # won't close a fence indented 4+ spaces more than its block
                    out.append(disp_ind + "$$")
                    in_display = (p == r"\[")
                    buf = ind if p == r"\[" else ""
                else:
                    buf += seg(p)
            rest = buf.strip()
            if rest and rest != "\\":
                out.append(ind + rest if not buf.startswith(ind) else buf.rstrip())
            i += 1
            continue
        out.append(seg(l))
        i += 1
    assert not in_display
    return out

# ---------------------------------------------------------------- write notes
def fname(t):
    t = t.replace("/", "-").replace(":", "").replace("?", "").replace("#", "")
    t = re.sub(r'[\\*"<>|\[\]^]', "", t)
    t = re.sub(r"\s+", " ", t).strip().rstrip(".").strip()
    return t

def has_content(sec):
    if any(l.strip() for _, l in sec.body):
        return True
    return any(has_content(c) for c in sec.children)

def slug_tag(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def flatten(sec, shift):
    """Body of sec plus all descendants, headings shifted up by `shift`."""
    res = list(transform_body(sec.body))
    for c in sec.children:
        res.append("")
        res.append("#" * max(2, c.level - shift) + " " + c.title)
        res.extend(flatten(c, shift))
    return res

def last_line(sec):
    ns = [n for n, _ in sec.body] + [sec.line]
    for c in sec.children:
        ns.append(last_line(c))
    return max(ns)

# Old bookdown page names (each was named after its heading's id) -> the note
# that heading became. Quartz's alias-redirects plugin turns each alias into
# a redirect page, so links such as ivystreeter.com's link to
# /ivys-digital-garden.html keep working. Immunology, Protein Engineering and
# Sequencing keep their old address, so they need none.
OLD_PAGES = {42: "ivys-digital-garden", 57: "journal-club",
    63: "ninj1-mediates-plasma-membrane-rupture-during-lytic-cell-death",
    140: "adoptive-cellular-therapy-with-t-cells-expressing-the-dendritic-cell-growth-factor-flt3l-drives-epitope-spreading-and-antitumor-immunity",
    198: "structural-cells-are-key-regulators-of-organ-specific-immune-responses",
    247: "genome-wide-crisprcas9-screening-reveals-ubiquitous-t-cell-cancer-targeting-via-the-monomorphic-mhc-class-i-related-protein-mr1",
    300: "intratumoral-activity-of-the-cxcr3-chemokine-system-is-required-for-the-efficacy-of-anti-pd-1-therapy",
    361: "data-science", 366: "setup", 375: "how-to-setup-vscode", 479: "weird-behaviors",
    532: "statistical-inference", 5545: "bayesian-statistics", 6669: "cs50",
    7621: "deep-learning-1", 7703: "data-mining-discovery-and-exploration"}
for _n, _slug in OLD_PAGES.items():
    assert raw[_n - 1].startswith("#"), (_n, raw[_n - 1])
    assert os.path.exists(os.path.join(REPO, _slug + ".html")), _slug
USED_ALIASES = set()

def frontmatter(title, tags, draft, sec):
    fm = ["---", "title: " + json.dumps(title, ensure_ascii=False)]
    if sec is not None and sec.line in OLD_PAGES:
        fm += ["aliases:", "  - " + OLD_PAGES[sec.line]]
        USED_ALIASES.add(sec.line)
    if tags:
        fm.append("tags:")
        fm += ["  - " + t for t in tags]
    if draft:
        fm.append("draft: true")
    if sec is not None:
        end = last_line(sec)
        if end == 8306:
            end = 8307  # joined two-line heading
        fm.append(f"source: index.rmd L{sec.line}-{end}")
    fm.append("---")
    return fm

def tidy(text_lines):
    txt = "\n".join(text_lines)
    txt = txt.strip("\n")
    return txt + "\n"

WRITTEN = []
def write(path, text_lines):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    assert not os.path.exists(p), p
    open(p, "w", encoding="utf-8").write(tidy(text_lines))
    WRITTEN.append(path)

def link(path_noext, title):
    return f"[[{path_noext}|{title}]]"

def contents_block(entries):
    pub = [e for e in entries if not e[2]]
    dra = [e for e in entries if e[2]]
    res = []
    if pub:
        res += ["", "## Contents", ""] + [f"- {link(p, t)}" for p, t, _ in pub]
    if dra:
        res += ["", "%% Unpublished stubs (draft: true) — visible in Obsidian only:", ""]
        res += [f"- {link(p, t)}" for p, t, _ in dra]
        res += ["%%"]
    return res

def emit(sec, folder, tags):
    """Write sec (level 1/2 with children -> folder/index.md, else leaf)."""
    draft = not has_content(sec) or sec.line >= COMMENT_START
    t = fname(sec.title)
    split_children = sec.level == 1 or any(c.level == sec.level + 1 for c in sec.children) and sec.level in (2, 3)
    mytags = tags + [slug_tag(sec.title)] if (sec.children and split_children) else list(tags)
    if sec.children and split_children:
        d = os.path.join(folder, t)
        entries = []
        for c in sec.children:
            p = emit(c, d, mytags)
            entries.append((p, c.title, not has_content(c) or c.line >= COMMENT_START))
        body = transform_body(sec.body)
        write(os.path.join(d, "index.md"), frontmatter(sec.title, mytags, draft, sec) + [""] + body + contents_block(entries))
        return os.path.join(d, "index")
    shift = sec.level - 1
    body = flatten(sec, shift)
    if t.lower() == os.path.basename(folder).lower():
        # Quartz treats folder/folder.md as the folder's own page; keep the
        # exact title in frontmatter but give the file a distinct name
        t += " (subsection)"
    rel = os.path.join(folder, t + ".md")
    write(rel, frontmatter(sec.title, mytags, draft, sec) + [""] + body)
    return rel[:-3]

top = root.children
home = top[0]
assert home.title == "Ivy's Digital Garden" and not home.children
subjects = []
for s in top[1:]:
    p = emit(s, "", [])
    subjects.append((p, s.title, not has_content(s) or s.line >= COMMENT_START))
yaml_title = re.search(r"^title:\s*'(.*)'", "\n".join(l for _, l in PREAMBLE), re.M).group(1)
write("index.md", frontmatter(home.title, [], False, home) + ["", f"*{yaml_title}*", ""] + transform_body(home.body) + contents_block(subjects))

assert USED_ALIASES == set(OLD_PAGES), set(OLD_PAGES) - USED_ALIASES

# Quartz skips an alias that is a folder page's own address (journal-club is
# journal-club/), so /journal-club.html and /data-science.html get their
# redirects from redirects/ in the repo, copied in by the deploy workflow.

# old build settings (bookdown YAML + setup chunk + _bookdown.yml + preamble.tex), verbatim
meta = ["", "Build settings of the old bookdown site, kept verbatim for reference. Not used by Quartz.", "",
        "## index.rmd front matter and setup chunk (L1-" + str(PREAMBLE[-1][0]) + ")", "", "````text"] + [l for _, l in PREAMBLE] + ["````", ""]
for f in ["_bookdown.yml", "preamble.tex"]:
    meta += ["## " + f, "", "````text"] + open(os.path.join(REPO, f), encoding="utf-8").read().rstrip("\n").split("\n") + ["````", ""]
write("_Unsorted/Old bookdown build settings.md", frontmatter("Old bookdown build settings", ["unsorted"], True, None) + meta)

# cTest + notebook
ct = os.path.join(REPO, "cTest")
blocks = ["", "C practice programs from the `cTest/` folder of the old repo (sources only; compiled binaries not copied). These were not on the published site.", ""]
for f in sorted(os.listdir(ct)):
    if f.endswith(".c") or f == "Makefile":
        blocks += [f"## {f}", "", "```" + ("c" if f.endswith(".c") else "makefile")]
        _src = open(os.path.join(ct, f), encoding="utf-8").read()
        # keep trailing blank lines exactly; only the file's final newline
        # merges with the line break before the closing fence
        blocks += (_src[:-1] if _src.endswith("\n") else _src).split("\n")
        blocks += ["```", ""]
write("Data Science/CS50/cTest practice programs.md", frontmatter("cTest practice programs", ["data-science", "cs50", "code"], True, None) + blocks)

nb = json.load(open(os.path.join(REPO, "notebook.ipynb")))
nbl = ["", "Cells from `notebook.ipynb` in the old repo (SymPy derivatives). Not on the published site.", ""]
for c in nb["cells"]:
    src = "".join(c["source"]).rstrip("\n")
    nbl += ["```python"] + (src.split("\n") if src else []) + ["```"]
    for o in c.get("outputs", []):
        d = o.get("data", {}).get("text/plain") or o.get("text")
        if d:
            nbl += ["", "Output:", "", "```text"] + "".join(d).rstrip("\n").split("\n") + ["```"]
        lx = o.get("data", {}).get("text/latex")
        if lx:
            nbl += ["", "Output (LaTeX):", "", "```latex"] + "".join(lx).rstrip("\n").split("\n") + ["```"]
    nbl.append("")
write("Data Science/Deep Learning/notebook.ipynb - SymPy derivatives.md", frontmatter("notebook.ipynb – SymPy derivatives", ["data-science", "deep-learning", "code"], True, None) + nbl)

# attachments
att = os.path.join(OUT, "attachments")
for d in sorted(os.listdir(os.path.join(REPO, "images"))):
    sp = os.path.join(REPO, "images", d)
    if os.path.isdir(sp):
        shutil.copytree(sp, os.path.join(att, d), ignore=shutil.ignore_patterns(".DS_Store"), copy_function=shutil.copyfile)
shutil.copytree(os.path.join(REPO, "index_files", "figure-html"), os.path.join(att, "figure-html"), ignore=shutil.ignore_patterns(".DS_Store"), copy_function=shutil.copyfile)

# archive is read-only; vault copies must be editable
for _d, _ds, _fs in os.walk(att):
    os.chmod(_d, 0o755)
    for _f in _fs:
        os.chmod(os.path.join(_d, _f), 0o644)

json.dump({"fixes": FIXES, "written": WRITTEN, "exec_chunks": {str(k): len(v) for k, v in EXEC_CHUNKS.items()}},
          open(os.path.join(os.path.dirname(OUT.rstrip("/")), ".migration_meta.json"), "w"), indent=1)
print(len(WRITTEN), "notes written")
for f in FIXES:
    print("FIX:", f)
print("exec chunks with output:", {k: len(v) for k, v in EXEC_CHUNKS.items()})
