---
title: "How to setup VSCode"
aliases:
  - how-to-setup-vscode
tags:
  - data-science
  - setup
maturity: seedling
source: index.rmd L375-478
---


About my system. This is what I'm using and how I set up my system. The average user I believe will need 24 GB of memory and a CPU greater than an intel i7 with 8+ cores for GPU and CPU. Storage is more of a preference as cloud storage is always available for purchase. For machine learning, it is recommended to have NVIDIA GPU. If you don't have one, Google Colab is an alternative platform to these limits. 

- MacBook Pro
- 48 GB
- 14-core CPU
- 20-core GPU

I run R in VSCode

Check for home updates and update if needed. 

Install Homebrew

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Update Homebrew
```bash
brew update
brew doctor
```

updated command line tools
```bash
sudo rm -rf /Library/Developer/CommandLineTools
sudo xcode-select --install
```

Install mamba from the miniforge relseases and downloaded the latest arm64.sh
```bash
cd ~/Downloads
chmod +x Miniforge3-24.11.3-2-MacOSX-arm64
./Miniforge3-24.11.3-2-MacOSX-arm64
conda install mamba -n base -c conda-forge
mamba shell init -s zsh -p ~/miniforge3

export MAMBA_ROOT_PREFIX="$HOME/miniforge3"
export PATH="$HOME/miniforge3/bin:$PATH"
source ~/.zshrc


which mamba
mamba --version

```

Python
```bash
mamba install python=3.11
python --version
```

Git
```bash
brew install git
git --version
```


VSCode
```bash
brew install --cask visual-studio-code
rm -rf /Applications/Visual\ Studio\ Code.app
```

R and RStudio
```bash
brew install --cask r
R --version

brew install --cask rstudio
brew install --cask visual-studio-code
```

pipx
```bash
mamba install pipx -c conda-forge

pipx ensurepath
source ~/.zshrc

pipx --version
pipx install radian
export PATH="$HOME/.local/bin:$PATH"
source ~/.zshrc

```

verify if it works
```bash
which radian
file $(which radian)
```

install R extensions on VSCode and these packages 

```r
install.packages(c("languageserver", "httpgd", "tidyverse", "data.table", "jsonlite", "rmarkdown"))

```
