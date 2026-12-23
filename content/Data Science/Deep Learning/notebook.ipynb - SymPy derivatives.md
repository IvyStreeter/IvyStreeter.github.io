---
title: "notebook.ipynb – SymPy derivatives"
tags:
  - data-science
  - deep-learning
  - code
draft: true
---

Cells from `notebook.ipynb` in the old repo (SymPy derivatives). Not on the published site.

```python
import sympy
```

```python
J, w = sympy.symbols('J,w')
```

```python
J = w**2
J
```

Output:

```text
w**2
```

Output (LaTeX):

```latex
$\displaystyle w^{2}$
```

```python
# Take derivative 
dJ_dw = sympy.diff(J,w)
dJ_dw
```

Output:

```text
2*w
```

Output (LaTeX):

```latex
$\displaystyle 2 w$
```

```python
# Plug in w = 2 in this expression
dJ_dw.subs([(w,2)])
```

Output:

```text
4
```

Output (LaTeX):

```latex
$\displaystyle 4$
```

```python
J = w**3
J
```

Output:

```text
w**3
```

Output (LaTeX):

```latex
$\displaystyle w^{3}$
```

```python
# Take derivative 
dJ_dw = sympy.diff(J,w)
dJ_dw
```

Output:

```text
3*w**2
```

Output (LaTeX):

```latex
$\displaystyle 3 w^{2}$
```

```python
# Plug in w = 2 in this expression
dJ_dw.subs([(w,2)])
```

Output:

```text
12
```

Output (LaTeX):

```latex
$\displaystyle 12$
```

```python
```
