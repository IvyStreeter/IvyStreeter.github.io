#!/usr/bin/env python3
"""Independent completeness check: python3 -I verify.py <repo> <content_dir>"""
import os, re, sys, glob
from bs4 import BeautifulSoup
REPO, C = sys.argv[1], sys.argv[2]
def norm(t): return re.sub(r"[^0-9a-z]+", "", t.lower())
vault = ""
mds = sorted(glob.glob(os.path.join(C, "**/*.md"), recursive=True))
for f in mds:
    # crosslink.py wraps existing words in [[target|words]]: compare the words
    vault += norm(re.sub(r"(?<!!)\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", open(f, encoding="utf-8").read()))
miss = []
# wording changes the user approved (see convert.py): check the new wording
EDITS = {330: [("(Figure 7).", "(Figure 6).")], 334: [("CXCR3 (Figure 3)", "CXCR3 (Figure 5)")]}
src = open(os.path.join(REPO, "index.rmd"), encoding="utf-8").read().split("\n")
for _n, _e in EDITS.items():
    for _a, _ in _e: assert src[_n - 1].count(_a) == 1, (_n, _a)
yaml_end = [i for i, l in enumerate(src) if l.strip() == "---"][1]
for i, l in enumerate(src, 1):
    if i <= yaml_end + 1: continue
    for a, b in EDITS.get(i, []): l = l.replace(a, b)
    t = re.sub(r"^```\{(\w+)[^}]*\}", r"\1", l.strip())
    t = re.sub(r"\{(\.unnumbered|-)\}", "", t)
    t = re.sub(r"!\[\s*\]\(images/", "attachments/", t)
    n = norm(t)
    if n and n not in vault: miss.append((i, l[:120]))
print(f"[rmd] {len(src)} lines checked, {len(miss)} not found in vault")
for m in miss: print("   MISSING L%d: %s" % m)
# published html pages
hmiss = 0
for h in sorted(glob.glob(os.path.join(REPO, "*.html"))):
    if h.endswith("404.html"): continue
    soup = BeautifulSoup(open(h, encoding="utf-8"), "html.parser")
    sec = soup.select_one("section.normal")
    if not sec: continue
    for x in sec.select(".header-section-number, .anchor-section"): x.decompose()
    for el in sec.find_all(["p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "pre", "td"]):
        txt = norm(el.get_text())
        if len(txt) < 4: continue
        if txt not in vault:
            # try smaller pieces (line by line) to localise
            parts = [norm(x) for x in el.get_text().split("\n") if len(norm(x)) > 3]
            bad = [x for x in parts if x not in vault]
            if bad:
                hmiss += 1
                print(f"   HTML-ONLY {os.path.basename(h)} <{el.name}>: {el.get_text()[:140]!r}")
print(f"[html] published-page text blocks not in vault: {hmiss}")
# attachments
emb = set()
for f in mds:
    emb |= set(re.findall(r"!\[\[(attachments/[^\]|]+)", open(f, encoding="utf-8").read()))
missing_att = [e for e in emb if not os.path.exists(os.path.join(C, e))]
imgs = [os.path.relpath(p, os.path.join(REPO, "images")) for p in glob.glob(os.path.join(REPO, "images/*/*")) if not p.endswith(".DS_Store")]
unref = [i for i in imgs if "attachments/" + i not in emb]
print(f"[images] embeds={len(emb)} broken={missing_att} repo-images-not-embedded={unref}")
# headings
src_h = [l for l in src if re.match(r"^#{1,6} ", l)]
print(f"[notes] {len(mds)} markdown files")
