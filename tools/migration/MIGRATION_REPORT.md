# Bookdown → Obsidian/Quartz migration (2026-12-22)

## Frozen original
- `/Users/ivy/DigitalGarden_ARCHIVE_2026-12-22/`: exact copy of the old repo, including `.git` and the untracked `index.rmd`. It is read-only.
- `/Users/ivy/DigitalGarden_ARCHIVE_2026-12-22.tar.gz`: the same copy as one compressed file.
- `/Users/ivy/DigitalGarden_ARCHIVE_2026-12-22.sha256`: a SHA-256 checksum for every file.

## What was converted
The source was `index.rmd` (8,365 lines). It was never in git, because `.gitignore` held `*.Rmd` and macOS git ignores case. It became 147 notes in `content/`:
- 49 are published.
- 98 are `draft: true`: empty headings, everything that was commented out of the old site, `_Unsorted` (old build settings and one unused image), the cTest code and the notebook.

How the content was handled:
- **Note split:** one note per `###` topic. `#` and `##` headings with children became folders, each with an `index.md`.
- **Math:** `\( \)` became `$ $`, and `\[ \]` became `$$` on its own line. Math renders with MathJax, the same engine the old site used.
- **Code chunks:** `` ```{r …} `` became `` ```r ``. The chunk options (`eval=FALSE` and so on) were dropped and remain in the archive.
- **Code output:** the output of evaluated chunks appeared only in the built HTML. It was copied into "Output:" blocks. This covers SetUp session info, Deep Learning (1 chunk), Data Mining (8 chunks) and the CS50 C compile log.
- **Images:** moved to `content/attachments/` without changes.

## Deliberate fixes (no wording changed)
1. L8306–8307: one heading was split across two lines; they were joined.
2. L6316: a display equation had `\]` but no `\[`, so it rendered as garbage on the old site. Added the `\[`.
3. L7713: an empty `###` heading was named "9/3 Course introduction and introduction to data mining", which was its title on the published site before commit 52ee518.
4. L8346–8360 (an untitled Java/data-structures list) and L8363–8364 (two `## Metropolis…` headings) stay exactly where they are in index.rmd. The list stays at the end of "Reproducible bioinformatics pipeline development", and the two headings are notes in `Bioinformatics/`. All are drafts, because they sit inside the hidden range (fix 6).
4b. L5612 and L5633 (Bayesian Statistics → Monte Carlo Approximation): both sentences end in ":" with nothing after them. The R code, its output and the two plots that followed them are restored at exactly those spots. They come from the old site's git history (commit c8bb3f4), where this section was still a hidden draft. The code is knitr's formatR-tidied version, because the .rmd of that time was never committed. The text matches the history byte for byte. The plot images are the repo's current files, which are byte-identical to the archive. They differ slightly in pixels from the c8bb3f4 versions because Monte Carlo sampling was run again.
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
- In Data Mining, the old site showed code reformatted by formatR (`tidy=TRUE`). The vault keeps your original code.
- In CS50, the old site lost the `"\n"` text and showed `“”`. The vault keeps `"\n"`.
- Some lists indented 4 spaces render as code blocks, for example in SVM → One-Versus-One. They rendered the same way on the old site.

## Open question for you
- **Chow 2019 figure captions are off by one.** The source has no "Figure 3" caption, so `Fig3.jpg` sits under "Figure 4…", `Fig5.jpg` under "Figure 6…" and `Fig6.jpg` under "Figure 7…". The images show the paper's Figures 3, 5 and 6. `Fig7.jpg`, the real Figure 7 (CXCL9/CXCL10 in patients), is never embedded. It's listed in `_Unsorted/Unused images`. The captions were left as written.

## Not migrated, on purpose
- Assignment and solution pages and plots that were deleted in git commit 52ee518 (homework). They remain in the archive's git history.
- The compiled cTest binaries. The sources are in `Data Science/CS50/cTest practice programs`.

## Verification
- `tools/migration/verify.py` confirms that all 8,365 source lines are present, all 34 image embeds resolve, and every published HTML text block is accounted for (see above).
- A local Quartz build gave 0 broken links and 0 MathJax errors.
- Astra (GPT-6.3 Astra) found the comment, math, whitespace and notebook problems listed in fixes 6–11. Neon (Gemini 4 Neon) independently confirmed those and also found the `$$` indentation problem (fix 12). All are fixed. Both models were then asked to check the fixed vault again. See the conversation for their reports.
