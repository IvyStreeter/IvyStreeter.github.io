---
title: "Weird behaviors:"
aliases:
  - weird-behaviors
tags:
  - data-science
  - setup
maturity: seedling
source: index.rmd L479-531
---


mabma would return a weird wrapper when called:

```bash
mamba () {
	__mamba_wrap "$@"
}
```

to fix this I replaced the set up in .zshrc:

```bash
# >>> mamba initialize >>>
export MAMBA_EXE="/Users/ivy/miniforge3/bin/mamba"
export MAMBA_ROOT_PREFIX="/Users/ivy/miniforge3"
export PATH="/Users/ivy/miniforge3/bin:$PATH"

if [ -x "$MAMBA_EXE" ]; then
  __mamba_setup="$("$MAMBA_EXE" shell hook --shell zsh --root-prefix "$MAMBA_ROOT_PREFIX" 2> /dev/null)"
  if [ $? -eq 0 ]; then
    eval "$__mamba_setup"
  else
    echo "⚠️ Warning: Mamba shell hook failed to initialize"
    alias mamba="$MAMBA_EXE"
  fi
else
  echo "⚠️ Warning: Mamba not found at $MAMBA_EXE"
  alias mamba="$MAMBA_EXE"
fi
# <<< mamba initialize <<<

```

```bash
# reloaded 
source ~/.zshrc
exec zsh  # or just restart your terminal

# next checked output
echo $MAMBA_EXE
which mamba
type mamba
mamba --version

```

- \$MAMBA_EXE → /Users/ivy/miniforge3/bin/mamba
- which mamba → /Users/ivy/miniforge3/bin/mamba
- type mamba → mamba is /Users/ivy/miniforge3/bin/mamba (no function)

and the wrapper was removed when i typed mamba
