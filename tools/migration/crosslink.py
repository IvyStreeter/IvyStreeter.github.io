#!/usr/bin/env python3
"""Link notes to related notes by turning existing words into wikilinks.

    python3 -I crosslink.py <content_dir>     (run after convert.py)

No text is added or removed. For each published note, the first mention of
a term from TERMS below (in ordinary prose only) becomes [[target|the same
words]], so the note shows up in the target's backlinks and in the graph.
A link is skipped when the term sits in code, math, a heading, a table, an
existing link, a URL, or inline HTML, when the target is the note itself or
the folder page it belongs to, or when the note already links the target.
Every changed note is checked: removing the new links gives back the
original text exactly.
"""
import os, re, sys

C = sys.argv[1]
DS = "Data Science/"
BS, SI, DL, DM, CS = (DS + "Bayesian Statistics/", DS + "Statistical Inference/",
                      DS + "Deep Learning/", DS + "Data Mining, Discovery, and Exploration/", DS + "CS50/")

# term (regex, matched case-insensitively on word boundaries) -> target note.
# Only distinctive names of a topic that has its own note. Generic words
# ("functions", "types", "limitations", "algorithms", "color") and names
# shared by two notes ("Deep Learning") are deliberately left out, and so is
# "mean squared error": its note is about estimator risk, while the mentions
# are about prediction or reconstruction error. Notes whose body is still a
# placeholder ("this is test", e.g. the CLT and credible-interval notes) are
# not targets, and "VS Code" in CS50 is the course's cloud IDE, not the
# local setup note.
TERMS = [
    (r"Gibbs (?:sampler|sampling)", BS + "Posterior approximation with the Gibbs sampler/Gibbs sampling"),
    (r"MCMC", BS + "Posterior approximation with the Gibbs sampler/Introduction to MCMC diagnostics"),
    (r"semiconjugate prior", BS + "Posterior approximation with the Gibbs sampler/A semiconjugate prior distribution"),
    (r"discrete approximations?", BS + "Posterior approximation with the Gibbs sampler/Discrete approximations"),
    (r"Monte Carlo (?:approximations?|sampling)", BS + "Monte Carlo Approximation/index"),
    (r"normal model", BS + "Normal Model/index"),
    (r"improper priors?", BS + "Normal Model/Improper Priors"),
    (r"support vector machines?|SVMs?", SI + "Support Vector Machines/index"),
    (r"support vector classifiers?", SI + "Support Vector Machines/Support Vector Classifiers"),
    (r"maximal margin classifiers?", SI + "Support Vector Machines/Maximal Margin Classifier"),
    (r"decision trees?", SI + "Tree-Based Methods/The Basics of Decision Trees"),
    (r"bagging|random forests?|boosting", SI + "Tree-Based Methods/Bagging, Random Forest, Boosting"),
    (r"principal components? analysis|PCA", SI + "Unsupervised learning/Principal Components Analysis (PCA)"),
    (r"hierarchical clustering|K-means(?: clustering)?", SI + "Unsupervised learning/Clustering methods"),
    (r"unsupervised learning", SI + "Unsupervised learning/index"),
    (r"double descent", SI + "Deep Learning/Interpolation and Double Descent"),
    (r"gradient descent|back ?propagation", DL + "9-12 Gradient Descent and Back Propagation"),
    (r"Keras", DL + "9-19 Keras"),
    (r"autoencoders?", DL + "Autoencoders, Variational Autoencoders and Manifold Hypothesis"),
    (r"generative adversarial networks?|GANs?", DL + "Generative Adversarial Networks (GANs)"),
    (r"graphs? neural networks?|GNNs?", DL + "Graphs Neural Networks (GNNs)"),
    (r"large language models?|LLMs?", DL + "Large Language Models (LLMs)"),
    (r"transformers?", DL + "Transformers"),
    (r"transfer learning", DL + "Transfer Learning, Fine Tuning, Augmentation"),
    (r"seq2seq", DL + "Sequence Analysis, Seq2Seq Models and Machine Translation"),
    (r"Bonferroni", DM + "9-3 Course introduction and introduction to data mining/Bonferroni's Principle"),
    (r"hash (?:functions?|tables?)", DM + "Important words/What is a hash function, a hash table"),
    (r"integer overflow", CS + "C/Integer Overflow"),
    (r"floating[- ]point imprecision", CS + "C/Floating-Point Imprecision"),
    (r"type casting", CS + "C/Type Casting"),
]
# Convolutional networks have a note in both courses: link within the course.
CNN = r"convolution(?:al)? neural networks?|CNNs?"
CNN_TARGET = {SI: SI + "Deep Learning/Convolution Neural Networks",
              DL: DL + "Convolutional Neural Networks (CNNs)"}

def read(p):
    t = open(p, encoding="utf-8").read()
    m = re.match(r"---\n.*?\n---\n", t, re.S)
    return t[:m.end()], t[m.end():]

notes = {}
for d, _, fs in os.walk(C):
    if ".obsidian" in d: continue
    for f in fs:
        if f.endswith(".md"):
            rel = os.path.relpath(os.path.join(d, f), C)[:-3]
            fm, body = read(os.path.join(C, rel + ".md"))
            notes[rel] = (fm, body, "\ndraft: true\n" in fm)
for _, tgt in TERMS:
    assert tgt in notes and not notes[tgt][2], tgt
for tgt in CNN_TARGET.values():
    assert tgt in notes and not notes[tgt][2], tgt

# spans of a line that must not be touched
PROTECT = re.compile(r"!?\[\[.*?\]\]|\[[^\]]*\]\([^)]*\)|`[^`]*`|\$\$.*?\$\$|(?<!\\)\$(?:\\\$|[^$])*?(?<!\\)\$"
                     r"|\\\(.*?\\\)|<[^>]+>|https?://\S+|\*\*\*|%%.*?%%")

def prose_lines(body):
    """Yield (index, line) for lines that are ordinary prose."""
    lines = body.split("\n")
    fence = None; math = False; comment = False
    for i, l in enumerate(lines):
        s = l.strip()
        if fence:
            if s.startswith(fence): fence = None
            continue
        m = re.match(r"(`{3,}|~{3,})", s)
        if m: fence = m.group(1); continue
        if s == "$$":  # convert.py writes display math between lone $$ fences
            math = not math; continue
        if math or "$$" in s: continue
        if s.startswith("%%"):
            if not (len(s) > 2 and s.endswith("%%")): comment = not comment
            continue
        if comment: continue
        if not s or s.startswith(("#", "|", "<", ">", "!")) or l.startswith(("    ", "\t")): continue
        yield i, l

def link_once(line, pat, target):
    """Wrap the first unprotected match of pat in line; return new line or None."""
    guarded = [(m.start(), m.end()) for m in PROTECT.finditer(line)]
    for m in re.finditer(r"(?<![\w/-])(?:" + pat + r")(?![\w-])", line, re.I):
        if any(a < m.end() and m.start() < b for a, b in guarded): continue
        return line[:m.start()] + f"[[{target}|{m.group(0)}]]" + line[m.end():]
    return None

added = []
for rel, (fm, body, draft) in sorted(notes.items()):
    if draft: continue
    parent = rel.rsplit("/", 1)[0] + "/index" if "/" in rel else "index"
    if rel.endswith("/index"):
        parent = rel.rsplit("/", 2)[0] + "/index" if rel.count("/") > 1 else "index"
    terms = list(TERMS)
    for course, tgt in CNN_TARGET.items():
        if rel.startswith(course): terms.append((CNN, tgt))
    lines = body.split("\n")
    done = set()
    for pat, tgt in terms:
        if tgt in done or tgt == rel or tgt == parent or f"[[{tgt}|" in body or f"[[{tgt}]]" in body:
            continue
        for i, l in prose_lines("\n".join(lines)):
            new = link_once(l, pat, tgt)
            if new is not None:
                lines[i] = new; done.add(tgt)
                added.append((rel, tgt, re.search(r"\[\[" + re.escape(tgt) + r"\|([^\]]*)\]\]", new).group(1)))
                break
    new_body = "\n".join(lines)
    if new_body != body:
        # check: removing the new links gives back the original text
        stripped = new_body
        for t in done:
            stripped = re.sub(r"\[\[" + re.escape(t) + r"\|([^\]]*)\]\]", r"\1", stripped)
        assert stripped == body, rel
        open(os.path.join(C, rel + ".md"), "w", encoding="utf-8").write(fm + new_body)

for rel, tgt, txt in added:
    print(f"{rel}  --[{txt}]-->  {tgt}")
print(f"{len(added)} links added in {len({a[0] for a in added})} notes")
