#!/usr/bin/env python3
"""Show each note's maturity as an icon:  python3 -I maturity_css.py <content_dir> <built_site>

Runs after the Quartz build (see .github/workflows/deploy.yml). Reads the
`maturity:` property of every note (seedling, budding or evergreen), finds
the note's page through the site's static/contentIndex.json, and appends
CSS to the site's stylesheet that puts the icon before the page title and
before the note's name in the explorer.
"""
import json, os, re, sys

C, SITE = sys.argv[1], sys.argv[2]
ICONS = {"seedling": "🌱", "budding": "🌿", "evergreen": "🌳"}

def q(s):  # CSS string
    s = s.replace("\\", "\\\\").replace('"', '\\"')
    return '"' + s.replace("\n", "\\a ").replace("\r", "\\d ").replace("\f", "\\c ") + '"'

def maturity(path):
    """The note's maturity value, None if it has none, or a description of a bad one."""
    text = open(path, encoding="utf-8").read()
    m = re.match(r"\ufeff?---\r?\n(.*?\r?\n)?---(?:\r?\n|\Z)", text, re.S)
    if not m: return None  # no frontmatter
    lines = (m.group(1) or "").splitlines()
    found = None
    for i, line in enumerate(lines):  # YAML keeps the last of duplicate keys
        k = re.match(r"maturity\s*:(.*)$", line)
        if not k: continue
        value = re.sub(r"\s+#.*$", "", k.group(1)).strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1].strip()
        if not value:
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            found = "a list" if nxt.lstrip().startswith("- ") else "an empty value (delete the property instead)"
        else:
            found = value.lower()
    return found

index = json.load(open(os.path.join(SITE, "static", "contentIndex.json"), encoding="utf-8"))
rules, bad = [], []
for slug, entry in sorted(index.items()):
    fp = entry.get("filePath")
    if not fp or not fp.endswith(".md"): continue
    path = os.path.join(C, fp)
    if not os.path.exists(path): continue
    stage = maturity(path)
    if stage is None: continue
    if stage not in ICONS:
        bad.append(f"{fp}: maturity is {stage!r}; use seedling, budding or evergreen")
        continue
    rules.append(f'body[data-slug={q(slug)}] .article-title::before,\n'
                 f'.explorer a.nav-file-title[data-path={q(fp)}] .nav-file-title-content::before'
                 # second declaration gives screen readers the word; browsers
                 # that don't support alt text keep the first
                 f' {{ content: "{ICONS[stage]}\\00a0"; content: "{ICONS[stage]}\\00a0" / "{stage}: "; }}')
if bad:
    sys.exit("Unknown maturity values:\n" + "\n".join(bad))

# Quartz's shared stylesheet is index-<hash>.css; every page must load it
sheets = [f for f in os.listdir(SITE) if re.fullmatch(r"index-[0-9a-f]+\.css", f)]
assert len(sheets) == 1, f"expected one index-*.css in the site root, found {sheets}"
pages = 0
for d, _, fs in os.walk(SITE):
    for f in fs:
        if not f.endswith(".html"): continue
        h = open(os.path.join(d, f), encoding="utf-8").read()
        if "data-slug=" not in h: continue  # redirect pages
        assert sheets[0] in h, f"{os.path.join(d, f)} doesn't load {sheets[0]}"
        pages += 1
assert pages > 0 and pages >= len(rules), f"{len(rules)} icons but only {pages} pages with data-slug"
MARK = "\n/* maturity icons (tools/garden/maturity_css.py) */\n"
sheet = os.path.join(SITE, sheets[0])
css_text = open(sheet, encoding="utf-8").read().split(MARK)[0]  # safe to run twice
open(sheet, "w", encoding="utf-8").write(css_text + MARK + "\n".join(rules) + "\n")
print(f"{len(rules)} maturity icons added to {sheets[0]} (loaded by all {pages} pages)")
