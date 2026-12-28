#!/usr/bin/env python3
"""Give each published note a starting maturity:  python3 -I maturity.py <content_dir>

Runs after crosslink.py. Adds `maturity: seedling` (under 150 words of prose,
not counting code, math, URLs or link targets) or `maturity: budding` to the frontmatter of
every published note that is not a folder page. `evergreen` is never set
here: that is the author's call. Edit the value in Obsidian at any time;
tools/garden/maturity_css.py turns it into an icon when the site is built.
Only the frontmatter changes; note bodies are untouched.
"""
import os, re, sys, collections

C = sys.argv[1]
LIMIT = 150
count = collections.Counter()
for d, _, fs in os.walk(C):
    if ".obsidian" in d: continue
    for f in fs:
        if not f.endswith(".md") or f == "index.md": continue
        p = os.path.join(d, f)
        t = open(p, encoding="utf-8").read()
        m = re.match(r"---\n(.*?\n)---\n", t, re.S)
        fm = m.group(1)
        if "\ndraft: true\n" in "\n" + fm or re.search(r"^maturity:", fm, re.M): continue
        body = t[m.end():]
        prose = re.sub(r"```.*?```|\$\$.*?\$\$|%%.*?%%", "", body, flags=re.S)
        prose = re.sub(r"!\[\[[^\]]*\]\]", "", prose)                    # embeds
        prose = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", prose)  # wikilinks -> their text
        prose = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", prose)           # markdown links -> their text
        prose = re.sub(r"`[^`]*`|(?<!\\)\$(?:\\\$|[^$])*?(?<!\\)\$|https?://\S+", "", prose)  # inline code, inline math, URLs
        words = len(re.findall(r"[A-Za-z]{2,}", prose))
        stage = "seedling" if words < LIMIT else "budding"
        new_fm = re.sub(r"^(source:)", f"maturity: {stage}\n\\1", fm, count=1, flags=re.M) if "\nsource:" in "\n" + fm else fm + f"maturity: {stage}\n"
        assert new_fm.count("maturity:") == 1
        open(p, "w", encoding="utf-8").write("---\n" + new_fm + "---\n" + body)
        count[stage] += 1
print(dict(count))
