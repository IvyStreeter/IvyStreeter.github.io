# Bookdown → Obsidian/Quartz migration (2026-12-22)

## Frozen original
- `/Users/ivy/DigitalGarden_ARCHIVE_2026-12-22/`: exact copy of the old repo, including `.git` and the untracked `index.rmd`. It is read-only.
- `/Users/ivy/DigitalGarden_ARCHIVE_2026-12-22.tar.gz`: the same copy as one compressed file.
- `/Users/ivy/DigitalGarden_ARCHIVE_2026-12-22.sha256`: a SHA-256 checksum for every file.

## What was converted
The source was `index.rmd` (8,365 lines). It was never in git, because `.gitignore` held `*.Rmd` and macOS git ignores case. It became 263 notes in `content/`:
- 117 are published.
- 146 are `draft: true`: empty headings, everything that was commented out of the old site, `_Unsorted/Old bookdown build settings`, the cTest code and the notebook.

How the content was handled:
- **Note split:** one note per `####` subtopic (changed from `###` at your request, 2026-12-22). Any `#`, `##` or `###` heading that has subheadings one level down became a folder. The folder's `index.md` holds that heading's own text and a contents list. Deeper headings stay inside their note, moved up so the note starts at `##`. One subtopic is named the same as its parent ("Support Vector Machines"), so its file is `Support Vector Machines (subsection).md`. Its title is unchanged, but Quartz would otherwise treat the file as the folder's own page.
- **Math:** `\( \)` became `$ $`, and `\[ \]` became `$$` on its own line. Math renders with MathJax, the same engine the old site used.
- **Code chunks:** `` ```{r …} `` became `` ```r ``. The chunk options (`eval=FALSE` and so on) were dropped and remain in the archive.
- **Code output:** the output of evaluated chunks appeared only in the built HTML. It was copied into "Output:" blocks. This covers SetUp session info, Deep Learning (1 chunk), Data Mining (8 chunks) and the CS50 C compile log.
- **Images:** moved to `content/attachments/` without changes.

## Old addresses, cross-links and layout (added 2026-12-22)
- **Old URLs:** each old bookdown page (for example `/ivys-digital-garden.html`, which ivystreeter.com links to) is listed under `aliases:` on the note its heading became, and Quartz writes a redirect page for it. `/journal-club.html` and `/data-science.html` are listed as aliases too, but Quartz skips generating their redirects because those addresses belong to folder pages. Their redirects are in `redirects/`, and the deploy workflow copies them into the site. `/immunology.html`, `/protein-engineering.html` and `/sequencing.html` need no redirect, because the same addresses still work. The Properties panel hides `aliases`.
- **Cross-links:** `tools/migration/crosslink.py` runs after `convert.py`. It turns the first prose mention of a topic that has its own note (for example "random forests", "MCMC", "Gibbs sampling", "hash function") into a link to that note, using the same words. This produced 41 links in 28 published notes. No text was added or removed: the script checks that removing the links gives back the original note. It skips code, math, headings, tables and existing links. It also skips generic words ("Functions", "Types"), "Deep Learning" (two notes have that title), and notes that are still placeholders ("this is test"). After review by Astra and Neon, links whose target note covers a narrower or different topic were removed (mean squared error, conjugate priors, VS Code).
- **Maturity icons (2026-12-23):** every published note that is not a folder page has a `maturity:` property. Its starting value comes from `tools/migration/maturity.py`: `seedling` 🌱 under 150 words of prose, not counting code, math, URLs or link targets (48 notes), otherwise `budding` 🌿 (48 notes). `evergreen` 🌳 is never set automatically. Change the value in Obsidian whenever you like. At deploy time, `tools/garden/maturity_css.py` reads the property and puts the icon before the page title and the explorer entry. The deploy fails, with the note's name, if a value isn't seedling, budding or evergreen. The Properties panel shows the word.
- **Chow 2019 figure numbers (2026-12-23, approved by you):** in the prose, "(Figure 7)" for the epigenetic-modulator result is now Figure 6, and "(Figure 3)" for CD103+ DC-derived CXCL9 is now Figure 5, to match the captions. `verify.py` checks the new wording. All source lines are still found, with the approved substitutions applied. The old site's HTML still has the old numbers, so these two paragraphs are why `verify.py` now reports 15 HTML-only blocks instead of 13.
- **Layout:** `quartz/styles/custom.scss` shows explorer entries at no more than two lines, spaced apart. The page you are on, and an entry under the pointer or keyboard focus, shows its full title. It also balances long page titles and shortens long breadcrumbs.

## Deliberate fixes (no wording changed)
1. L8306–8307: one heading was split across two lines; they were joined.
2. L6316: a display equation had `\]` but no `\[`, so it rendered as garbage on the old site. Added the `\[`.
3. L7713: an empty `###` heading was named "9/3 Course introduction and introduction to data mining", which was its title on the published site before commit 52ee518.
4. L8346–8360 (an untitled Java/data-structures list) and L8363–8364 (two `## Metropolis…` headings) stay exactly where they are in index.rmd. The list stays at the end of "Reproducible bioinformatics pipeline development", and the two headings are notes in `Bioinformatics/`. All are drafts, because they sit inside the hidden range (fix 6).
4b. L5612 and L5633 (Bayesian Statistics → Monte Carlo Approximation): both sentences end in ":" with nothing after them. The R code, its output and the two plots that followed them are restored at exactly those spots. They come from the old site's git history (commit c8bb3f4), where this section was still a hidden draft. The code is knitr's formatR-tidied version, because the .rmd of that time was never committed. The text matches the history byte for byte. The plot images are the repo's current files, which are byte-identical to the archive. They differ slightly in pixels from the c8bb3f4 versions because Monte Carlo sampling was run again.
4c. L316–326 (Journal Club, Chow 2019): the captions were shifted by one. There was no "Figure 3" caption, so `Fig3.jpg` sat under "Figure 4…" and so on, and `Fig7.jpg` was never embedded. I confirmed this by looking at each image. At your request each caption now has its own image (`FigN.jpg` under "Figure N"). The missing Figure 3 caption uses the paper's legend title from the PubMed Central author manuscript (PMC6527362): "CXCR3 expressed on CD8+ T-cells is required for anti-PD-1-mediated CD8+ T cell activation".
5. The YAML front matter, the setup chunk, `_bookdown.yml` and `preamble.tex` were moved to `_Unsorted/Old bookdown build settings`.
6. L8143–8365: everything from "C++ For Complete Beginners" to the end of the file was inside one HTML comment (`<!-- … -->`), so it never showed on the old site. The comment markers were removed and every note from that range is `draft: true`. This covers C++, PreCalc, Calculus, Bioinformatics and the last Data Mining stubs. The hidden `brew install llvm` log is kept as the output of that chunk.
7. A `$…$` nested inside a `\[ \]` display equation (Normal Model L5827–5843) was unwrapped, so no literal `$` shows.
8. The pandoc raw ```` ```{=latex} ```` block (Gibbs sampler L6368) became a `$$` display block, which is how MathJax showed it on the old site.
9. Lines the old site showed as indented code (SVM L3294, L3297) keep their `\( \)` exactly as written.
10. Literal `$` signs (`$50,000`, `$MAMBA_EXE`) were escaped so they don't render as math. `\($j\)` became `$\$j$`.
12. Every closing `$$` has the same indentation as its opening `$$`, as Neon found was needed. Otherwise Quartz's math parser could miss the end of an equation and swallow the text after it.
13. Attachments are copied as normal writable files, not read-only like the archive.
11. Code whitespace is exact. All 68 code blocks in index.rmd match byte for byte. The cTest files match byte for byte, including trailing blank lines. The one exception: six files with no final newline gain one, because a Markdown code fence needs one before its closing ```. The notebook's 6 LaTeX outputs are included, and its empty last cell is an empty code block.

## Known and accepted differences from the old HTML
- In each folder's generated contents list, published subtopics come first in source order. Unpublished empty headings follow in a `%% … %%` block that only Obsidian shows, so a few empty headings appear after their published siblings there.
- In Data Mining, the old site showed code reformatted by formatR (`tidy=TRUE`). The vault keeps your original code.
- In CS50, the old site lost the `"\n"` text and showed `“”`. The vault keeps `"\n"`.
- Some lists indented 4 spaces render as code blocks, for example in SVM → One-Versus-One. They rendered the same way on the old site.

## Not migrated, on purpose
- Assignment and solution pages and plots that were deleted in git commit 52ee518 (homework). They remain in the archive's git history.
- The compiled cTest binaries. The sources are in `Data Science/CS50/cTest practice programs`.

## Verification
- `tools/migration/verify.py` confirms that all 8,365 source lines are present, all 34 image embeds resolve, and every published HTML text block is accounted for (see above).
- A local Quartz build gave 0 broken links and 0 MathJax errors.
- Astra (GPT-6.3 Astra) found the comment, math, whitespace and notebook problems listed in fixes 6–11. Neon (Gemini 4 Neon) independently confirmed those and also found the `$$` indentation problem (fix 12). All are fixed. Both models were then asked to check the fixed vault again. See the conversation for their reports.
