---
title: "Basics and Fundamentals"
tags:
  - data-science
  - c-for-complete-beginners
draft: true
source: index.rmd L8145-8276
---



## Introduction to C++
Cons:

- Considered challengin to learn
- Easy to instroduce but has terrible bugs (has no fallback to protect you from your own poor coding)
- Often time-consuming, compiling is complicated on different platforms and computers. Whereas Java and Python do not have this issue.
- Not truly platform-independent

Pros:
- Fast
- Low-level / hardware access
- Can get a lot of processing done in a short time
- Good for high-end games, AI, device drivers
- Pushes you to understand your computer
- Bade of honor





## Setting up environment

What you need

Compilers:

- GNU G++/ GCC (linux/mac)
- MinGW (windows)
- Visual C++ Compiler

IDE: 
- Eclipse CDT
- Visual C++ 
- Codeblocks (Windows)
- Emacs, Vim etc

Could not run C++ file

```bash
brew install llvm
```

Output:

```text
## ==> Auto-updating Homebrew...
## Adjust how often this is run with `$HOMEBREW_AUTO_UPDATE_SECS` or disable with
## `$HOMEBREW_NO_AUTO_UPDATE=1`. Hide these hints with `$HOMEBREW_NO_ENV_HINTS=1` (see `man brew`).
## ==> Downloading https://ghcr.io/v2/homebrew/core/portable-ruby/blobs/sha256:43ff285a82f48c84a06d0676a3800815a19d290d32e44182ddd7a6e95478e18e
## #=#=#                                                                          ##O#-#                                                                         ##O=#  #                                                                       #                                                                          1.9%###                                                                        4.4%###############                                                           21.6%###############################################                           66.3%####################################################                      72.4%######################################################################    98.1%######################################################################## 100.0%
## ==> Pouring portable-ruby-4.0.9.arm64_big_sur.bottle.tar.gz
## ==> Auto-updated Homebrew!
## Updated 2 taps (homebrew/core and homebrew/cask).
## ==> New Formulae
## advai-cli: CLI for managing skills and external CLIs
## agent-manager: Run Claude Code, Codex, OpenCode and other AI coding agents in tmux
## all-smi: GPU monitoring tool for NVIDIA/Jetson/Apple Silicon/Tenstorrent
## amy: Nostr client from the Amethyst project
## android-file-transfer-linux: Command-line MTP client for Android and other MTP devices
## annotsv: Annotation and ranking of structural variations
## apkid: Android application identifier for compilers, packers, and obfuscators
## apm: Dependency manager for AI agent configuration
## arcane-cli: Command-line client for the Arcane Docker management platform
## ascelerate: Command-line tool for the App Store Connect API
## atomgit-cli: Command-line interface for AtomGit
## awww: Answer to your Wayland Wallpaper Woes
## b4n: Terminal user interface (TUI) for Kubernetes API written in Rust
## baml: Programming language for agents
## bashka: Static verification of installation bash scripts
## bashly: Bash command-line framework and CLI generator
## baysor: Bayesian segmentation of imaging-based spatial transcriptomics data
## bbrew: TUI for managing Homebrew, Flatpak, and Mac App Store packages
## bend: Language that blocks AI mistakes via proof
## beszel: Lightweight server monitoring with historical data, Docker stats, and alerts
## betterglobekey: Reworked Globe key for faster input source switching
## bismark: Bisulfite read mapper and methylation caller
## bitbucket-cli: CLI for Bitbucket Cloud and Data Center
## bittensor: SDK and command-line tool for the Bittensor network
## bluetuith: Cross-platform TUI bluetooth manager
## bomctl: Format-agnostic SBOM tooling for the stages between SBOM generation and analysis
## bqlog: Cross-language logging library
## bracken: Bayesian estimation of species abundance from Kraken output
## budget-tracker: Feature rich TUI budget tracker app
## buildkite: Work with Buildkite from the command-line
## calcure: Modern TUI calendar and task manager
## cargo-mutants: Inject bugs and see if your tests catch them
## ccmux: Run all your AI coding agents in tmux
## cellpose: Generalist algorithm for cell and nucleus segmentation
## checksec: Security feature auditing for ELF binaries and Linux kernels
## chisel-ubuntu: Carve and cut Debian packages into slices
## chopper: Filter and trim long-read sequencing data by quality and length
## cliphist: Wayland clipboard manager with support for multimedia
## confluence-markdown-exporter: Export Atlassian Confluence pages as Markdown files
## ctcache: Cache for clang-tidy static analysis results
## cuttlefish: Build compacted de Bruijn graphs from references or reads
## cyclonedx-npm: Creates CycloneDX Software Bill of Materials (SBOM) from npm projects
## cymbal: Language-agnostic code navigation CLI powered by tree-sitter
## ddns-updater: Lightweight universal DDNS Updater program
## deepline: CLI for Deepline data enrichment and durable plays
## deja: Predictive ghost-text autosuggestions for zsh
## deja-vu: Local searchable memory over the session histories of coding agents
## delly: Structural variant discovery by paired-end and split-read analysis
## dep-scan: Security and risk audit tool for project dependencies and container images
## diffle: Keyboard-first diff viewer with LSP support and GitHub integration
## dnsglobe: Global DNS propagation checker TUI
## dnswire: Library for encoding/decoding different DNS encapsulations
## doltlite: SQLite fork with Git-style version control via prolly trees
## droast: Opinionated Dockerfile linter
## dskditto: Ultra-fast duplicate file finder TUI/GUI
## elasticmq: In-memory message queue with an Amazon SQS-compatible interface
## entire-cli: Capture AI agent sessions in your Git workflow
## erpc: Fault-tolerant RPC proxy with re-org-aware permanent caching
## esbmc: Efficient SMT-based context-bounded model checker for C, C++, and Python
## esbonio: Language server for working with Sphinx projects
## evnx: Comprehensive CLI tool for managing .env files
## faker: Python-based fake data generator
## fanficfare: Download fanfiction and original stories as e-books
## fastani: Fast whole-genome similarity (ANI) estimation
## fastplong: Ultra-fast preprocessing and quality control for long-read sequencing data
## ffmpeg@8: Play, record, convert, and stream select audio and video codecs
## filmcraft-cli: Headless FilmCraft CLI and MCP server to edit, render and export video projects
## filtlong: Quality filtering of long noisy DNA sequencing reads
## flite: Small fast and portable speech synthesis system
## fluxcd: Open and extensible continuous delivery solution for Kubernetes
## flyline: Supercharged Bash plugin replacement for readline
## forgejo-runner: Official Actions runner for Forgejo instances
## fusesoc: Package manager and build abstraction tool for HDL code
## fx-agent: Tiny, open, embeddable, native coding agent
## gcx: CLI for managing Grafana Cloud resources
## gffcompare: Compare, merge and annotate GFF/GTF transcript files
## git-pkgs-brief: Tool that detects and reports a project's toolchain, configuration, and more
## git-pkgs-forge: Go library and CLI for working with git forges
## git-pkgs-proxy: Lightweight caching proxy for package registries
## gita: Manage multiple git repos with sanity
## gitea-cli: Official command-line tool for Gitea
## gitea-importer: CLI to migrate repositories from GitHub, GitLab and Gitea into Gitea
## glci: Run GitLab CI/CD pipelines locally
## go-arch-lint: Architecture linter for Go projects
## go@1.26: Open source programming language to build simple/reliable/efficient software
## godns: Dynamic DNS client with multiple providers support
## gof5: F5 BIG-IP VPN client
## goimapnotify: Execute scripts on IMAP mailbox changes using IDLE
## goleft: Tools for coverage and QC of BAM/CRAM files, including indexcov
## gpk: TUI and CLI that unifies every package manager on the system
## gss-ntlmssp: NTLM authentication plugin for GSSAPI
## hidapitester: Command-line tool to exercise USB HID devices via HIDAPI
## hister: Self-hosted search engine for your browsing history
## honker: SQLite message queue extension
## httpx2: HTTP client library for Python
## humanbound: Adversarial security testing engine, SDK, and CLI for AI agents
## icu4c@79: C/C++ and Java libraries for Unicode and globalization
## inshellisense: IDE style command-line auto complete
## jarl: Just another R linter
## jcode: AI coding agent harness for the terminal
## kata: Local-first, federated issue tracker for humans and coding agents
## ketch: Web search and scraping for agents
## kiesel: JavaScript engine written in Zig
## kontext: Identity, credentials, and governance for AI agents
## kotofetch: Small, configurable CLI that displays Japanese quotes in the terminal
## kpt: Toolchain for composing, customizing, and deploying Kubernetes packages
## kubectl-radar: Missing open-source Kubernetes UI with a built-in MCP server for AI agents
## lazy-tmux: Save all your tmux sessions and lazy restore them
## lazyrsync: Terminal UI for rsync, written in Rust
## leaves: Text-mode disk usage visualization utility
## lfk: Terminal user interface for navigating and managing Kubernetes clusters
## libjaylink: Provide interoperability with JLINK hardware
## libklvanc: VANC Processing Framework
## libkrunfw: Dynamic library bundling the guest payload consumed by libkrun
## libmysofa: Reader for AES SOFA files to get better HRTFs
## librefang: Self-hostable operating system for autonomous AI agents
## libyang: YANG data modeling language library
## libyojimbo: Secure client/server network protocol library for multiplayer games
## licensee: Detect under what license a project is distributed
## lief-patchelf: Robust, modern reimplementation of patchelf based on the LIEF
## linecast: Weather, tides, the sun, the moon, and maps, drawn for the terminal
## livebook-cli: Code notebooks for Elixir developers
## lld@22: LLVM Project Linker
## lldb: Next generation, high-performance debugger
## llvm@22: Next-gen compiler infrastructure
## localsend-cli: Terminal client for sending files between nearby devices
## lovable-oj: Experimental next generation frontend tooling
## lunarr: Self-hosted media streaming server and Plex alternative for movies and TV
## mailtrap-local: Local email sandbox with SMTP server, web UI, and JSON API
## maki: Efficient AI coding agent extendable by neovim-like Lua plugins
## mariadb@12.3: Drop-in replacement for MySQL
## mcpc: Universal command-line client for the Model Context Protocol (MCP)
## mcpsnoop: Transparent proxy and TUI for debugging MCP traffic
## memex: Index and search local agent conversation history
## mktxp: Prometheus Exporter for Mikrotik RouterOS devices
## modal: Client library and CLI for Modal
## modflow6: USGS modular hydrologic model
## morphe: Desktop app and CLI for patching Android apps with Morphe
## mosdepth: Fast BAM/CRAM depth calculation for WGS, exome, or targeted sequencing
## msdf-atlas-gen: Generator of multi-channel signed distance field atlases from fonts
## mysql-client@9.7: Open source relational database management system
## mysql@9.7: Open source relational database management system
## nanoq: Minimal but speedy quality control and summaries of nanopore reads
## nats: Utility for NATS Server and JetStream administration
## near: Human-friendly console utility for interacting with NEAR Protocol
## netcode: Secure client/server protocol for multiplayer games built on top of UDP
## network-doctor: Network troubleshooting TUI
## ng-log: C++ library for application-level logging
## noodle: Terminal REST client with file-based collections
## ntfs2btrfs: In-place conversion of NTFS filesystem to Btrfs
## nub: Fast TypeScript runtime and package manager that augments Node
## nullhub: Management console for the Null ecosystem
## obscura: Headless browser for AI agents and web scraping
## octl: Modern CLI for Outscale
## oh-my-reddit: Beautiful Reddit threads, live in your terminal
## open-code-review: AI-powered code review tool with deterministic pipelines and an LLM agent
## opencrabs: Autonomous, self-improving AI agent in a single Rust binary
## opencv@4: Open source computer vision library
## openfasttrace: Requirement tracing suite
## openkermit: Scriptable network and serial communication for UNIX and VMS
## openlore: Persistent architectural memory and structural cognition for AI coding agents
## openshell: Safe, private runtime for autonomous AI agents
## openssh-sk-provider: Standalone FIDO2 SecurityKeyProvider (sk-libfido2) for the system OpenSSH
## openssl@3.6: Cryptography and SSL/TLS Toolkit
## osctrl-mcp: Fast and efficient osquery management
## ovh-ttyrec: Enhanced (but compatible) version of the classic ttyrec
## oxvg: Fastest SVG toolchain for optimisation, minification, linting, and actions
## packslip: Signed release manifest for vendor binaries
## pdfcraft-cli: Headless PdfCraft CLI and MCP server to create, edit, inspect and fill PDFs
## pear: Peer-to-peer application runtime
## peekaboo: macOS screen capture, accessibility inspection and UI automation
## percona-server@8.4: Drop-in MySQL replacement
## perlnavigator: Perl language server
## pg_activity: Top-like interactive monitoring tool for PostgreSQL server activity
## photocraft-cli: Headless PhotoCraft engine to convert, inspect and batch-edit images
## pixivbiu: Pixiv client. Easy to search, browse, and download artworks
## pixtuoid: Terminal pixel-art office for AI coding agents
## planetiler: Flexible tool to build planet-scale vector tilesets from OpenStreetMap data fast
## plink-ng: Whole-genome association analysis toolset (PLINK 2.0)
## plink1: Whole-genome association analysis toolset
## pnpm@11: Fast, disk space efficient package manager
## podcast-dl: CLI for downloading and archiving podcasts
## portop: Terminal UI showing which processes are using TCP and UDP ports
## pypy3.12: Implementation of Python 3 in Python
## pythia: Monte Carlo event generator
## python-gdbm@3.15: Python interface to gdbm
## python-tk@3.15: Python interface to Tcl/Tk
## python@3.15: Interpreted, interactive, object-oriented programming language
## qdl: Flash firmware on Qualcomm-based devices via USB Emergency Download (EDL) mode
## qobine-tui: Tui player for Qobuz
## qobine-web: Server and web based player for Qobuz
## rammap: Extensible and performant aligner and read mapper
## rapid-mlx: Fast local AI engine for Apple Silicon with an OpenAI-compatible API
## rawtoaces: Utility for converting camera RAW image files to ACES
## readwise-cli: Command-line interface for Readwise and Reader
## regenie: Whole genome regression modelling of large genome-wide association studies
## reliable: Simple packet acknowledgement system for UDP-based protocols
## roborev: Background code review with AI agents
## robot-framework-robocop: Static code analysis tool (linter) and code formatter for Robot Framework
## robotcode: Ultimate Robot Framework Toolset
## rocq-micromega-plugin: Micromega decision procedures plugin for the Rocq prover
## rtp2httpd: Multicast RTP/RTSP-to-HTTP converter with web player and status dashboard
## rubocop: Ruby static code analyzer and formatter, based on the community Ruby style guide
## rumbledb: JSONiq and XQuery query engine on Apache Spark
## rust-wasm: Rust standard library and sysroot for WebAssembly targets
## rustqc: Fast genomics quality control tools for sequencing data
## sabiql: Fast, safe-by-design, driverless, Vim-first DB TUI with ER diagrams
## sac: Seismic Analysis Code, Community Edition
## salmon: Transcript-level quantification from RNA-seq reads
## scrutineer: Security through scrutiny
## sdl3_sound: Abstract soundfile decoder
## sdrmm: Modular, client-server software-defined radio
## seqwish: Alignment to variation graph inducer
## serialize: Single-header bitpacking serializer for C++ aimed at game networking
## shpool: Persistent shell session manager
## skillspector: Security scanner for AI agent skills
## slivar: Filter and annotate genetic variants with expressions, for trios and cohorts
## smbclient-ng: Fast and user friendly way to interact with SMB shares
## smithery-cli: Install and list Model Context Protocol servers from Smithery
## sniffles: Structural variant caller for long-read sequencing data
## snx-rs: Open-source client for Check Point VPN tunnels
## soar: Fast, modern package manager for Static Binaries, Portable Formats and more
## sofka: Kubernetes TUI, reimagined in Rust
## solod: Strict subset of Go with transpiler that translates to regular C
## somalier: Relatedness, QC and ancestry checks from BAM/CRAM/VCF
## speedtest-go: CLI and Go API to Test Internet Speed using speedtest.net
## spidermonkey@140: JavaScript-C Engine
## svlang: SystemVerilog compiler and language services
## systemd-lsp: Language server for systemd unit files
## tailcat: Netcat-like tool over Tailscale's data plane, without its control plane
## taoup: Tao of Unix Programming with Ruby-powered ANSI-colored fortunes
## tcltls: OpenSSL extension to Tcl
## tele: Telegram client for the terminal: a keyboard-first TUI and a CLI
## termaid: Render Mermaid diagrams in the terminal
## tfswitch: Command-line tool to switch between Terraform versions
## tgrep: Trigram-indexed grep for fast regex search in large codebases
## tinycbor: Concise Binary Object Representation (CBOR) Library
## tinyframe: Minimalistic library for reading and writing the Frame Streams protocol
## titus: High-performance secrets scanner
## tmux-fingers: Copy pasting in terminal with vimium/vimperator like hints
## tpcgen-cli: Fast TPC-H and TPC-DS data generator
## tracy-genomics: Basecalling, alignment, assembly and deconvolution of Sanger chromatograms
## trealla-prolog: Compact and efficient ISO Prolog interpreter written in plain old C
## treehouse: Manage worktrees without managing worktrees
## trim-galore: Quality and adapter trimming for FastQ sequencing reads
## tsuzuri: Block-based Markdown notebook for the terminal
## tuicr: Code review TUI with vim keybindings
## tunnelite: Secure tunneling to local applications
## typdiff: Diff tool that generates Typst documents highlighting differences between inputs
## tytanic: Test runner for Typst projects
## uavs3d: AVS3 decoder which supports AVS3-P2 baseline profile
## unixcw: Morse code tutor and command-line tools
## upki: Implements platform-independent browser-grade certificate infrastructure
## usbtree: Live USB device tree in your terminal
## utiluti: macOS command-line tool to work with default apps
## vapoursynth-vszip: VapourSynth Zig Image Process
## vcfexpress: Filter and format VCF/BCF files with Lua expressions
## vi-sql: Terminal UI for SQL databases
## virglrenderer: VirGL virtual OpenGL renderer
## virtiofsd: Vhost-user virtio-fs device backend written in Rust
## vortix: Terminal UI for WireGuard and OpenVPN with live telemetry and leak guarding
## wavemon: Ncurses-based monitoring application for wireless network devices on Linux
## webfont: Generator of fonts from SVG icons, with TTF encoding and WOFF/WOFF2 decoding
## wgsl-analyzer: Language server implementation for WGSL and WESL
## wild: Very fast linker for Linux
## workmux: Git worktrees + tmux windows for zero-friction parallel dev
## worldmonitor: Command-line client for the World Monitor global intelligence API
## worm-scraper: Scrape Worm, Ward, and Glow-worm web serials into EPUB ebooks
## woxi: Interpreter for a subset of the Wolfram Language
## xevd: Very fast Essential Video Decoder, MPEG-5 EVC (Essential Video Coding)
## xeve: Very fast Essential Video Encoder, MPEG-5 EVC (Essential Video Coding)
## xfr: Modern network bandwidth testing with TUI
## xgrammar: Structured generation and reasoning engine for LLMs
## xmedcon: Medical image conversion toolkit
## xwpe: Borland-style IDE clone with LSP/DAP support (terminal UI)
## zero: Terminal coding agent you own
## zig@0.16: Programming language designed for robustness, optimality, and clarity
## zsh-patina: Blazingly fast Zsh syntax highlighter
## zvec-grep: Agent-friendly hybrid workspace search across code and non-code content
## ==> New Casks
## activitywatch@experimental: Time tracker
## adrafinil: Keep your computer awake while AI coding agents are working
## afterglow: Classic After Dark screen savers emulator
## agentide: IDE for agent-based development
## agentiloop-agent: Autonomous agent
## airbuild: AI agents that build iOS apps and handle App Store review
## airstats: Menu bar system monitor
## airsync: Continuity tools for use with Android devices
## amethyst-nostr: Nostr client
## amp-app: Coding agent and development environment
## anarlog: AI notepad for meetings
## android-cli: Command-line interface for Android app development with AI agents
## android-performance-analyzer: Toolchain for profiling apps and games
## aphera: Raw photo editing software
## arcbox: Runtime for containers, Linux virtual machines, and AI agent sandboxes
## argo-books: Accounting software for small businesses
## arm-performix: Performance analysis toolkit for Arm server and cloud environments
## artcraft: Video crafting engine
## artcraft-launcher: Installer and updater for the Craft App Suite
## atlas-app: Source control for coding agents
## audacity@3: Multi-track audio editor and recorder
## auto-tune-central: Software download manager for Antares products
## azure-cli: Microsoft Azure CLI 2.0
## bb: IDE for running and orchestrating coding agents
## betteraudio: Per-app volume, EQ and audio device control
## bettercmdtab@beta: Replacement for the built-in Cmd+Tab app switcher
## bettermacwidgets: Live-animated widgets that sit on the desktop
## bifrost: Samsung firmware downloader
## billy: Invoice manager
## biscotti: Private meeting transcription
## bitmuse: Bit-perfect music player for local hi-res libraries
## block-buzz: Workspace for humans and AI agents
## bramble: Password manager
## buholaunchpad: Launchpad alternative
## buildin: Collaborative workspace for notes, documents and wikis
## cadcraft: Computer-aided design and drafting tool
## caldera-amp: Headless player for Plex music servers
## calyx: Terminal for running and supervising coding agents
## canario: Terminal emulator
## capso: Screenshot and screen recording tool
## capsomnia: Utility that keeps your computer awake with the lid closed
## caskhub: Native GUI for Homebrew casks
## cate: Infinite zoomable canvas with editor, terminal, and browser panels
## changes: Git GUI
## channel-works: AI Business OS for customer support, analytics, collaboration, and marketing
## chatgpt-classic: OpenAI's previous ChatGPT desktop app
## clamshell: Keep the computer awake with the lid closed and the built-in display dark
## clarc: Desktop client for Claude Code
## claude-status-bar: Menu bar status indicator for Claude Code
## claudoscope: Menu bar dashboard for Claude Code sessions
## clawd-on-desk: Desktop pet that reacts to AI coding agents
## cleanmymac-cli: Command-line interface for CleanMyMac
## cleeen: Disk cleaner
## cline-app: AI coding agent
## cmtrace-open: Log viewer for ConfigMgr, Intune, and Windows diagnostic logs
## codexia: GUI and toolkit for Codex CLI and Claude Code
## colamd: Markdown editor
## crest: Notch utility with widgets
## crest-browser: Open-source web browser
## crisp: Menu bar display manager: DDC brightness, HiDPI, presets, virtual displays
## cuadriver: Background desktop automation driver for AI agents
## cyd: Archive and delete your data on social media platforms
## davit: GUI for Apple's container CLI
## db-pro: Query, explore, and manage your databases with built-in AI
## deckcraft: Presentation editor
## deepseek-harness: Plugin-based AI agent desktop application
## degr: Temperature and clock screensaver
## designcraft: Page layout and publishing tool
## deutschlandgpt: Desktop client for the DeutschlandGPT AI assistant
## deviceshelf: Scanner for devices, open ports and security risks on the local network
## diri: Terminal workspace for running coding agents in parallel
## diskboard: Disk benchmark and S.M.A.R.T. health monitor
## distill-web-monitor: Monitor webpages for changes
## diversion: Cloud-native version control CLI and agent
## diversion-app: Desktop app for Diversion version control
## dnclient-server: Peer-to-peer VPN client daemon for managed nebula networks
## dockdoor-pro: Dock replacement with widgets, profiles and window previews
## doubaoime: Chinese input method with voice input and intelligent suggestions
## droppy: Drag and drop file shelf
## ds4-control: Menu bar pane for DeepSeek V4 via DwarfStar
## easydmg: One click DMG installs
## easymac-cleaner: Cleaning, privacy, and system optimisation utility
## effectcraft: Motion graphics and visual effects compositor
## esphome-device-builder: Desktop app to create, edit and install your ESPHome device configurations
## figcraft: Interface design and prototyping tool
## filmcraft: Video editor
## fl-studio: Digital audio production application
## flick: Radial command wheel triggered by holding a key and flicking the mouse
## fluxer: Chat for friends, groups, and communities with text, voice, and video
## font-agrave-pro
## font-annotationmono-nerd-font
## font-aptos
## font-asap-sharp
## font-caacupe-one
## font-clarity-city
## font-firjar
## font-google-sans
## font-google-sans-flex
## font-googlesanscode-nerd-font
## font-ioskeley-mono-term-nerd-font
## font-isometra
## font-jetendard
## font-kripa
## font-lexica-ultralegible
## font-libre-caslon-condensed
## font-libron
## font-luciole
## font-mengshen-handwritten
## font-nebula-sans
## font-nevermind
## font-nexon-bazzi
## font-nexon-football-gothic
## font-nexon-kart-gothic
## font-nexon-lv1-gothic
## font-nexon-lv2-gothic
## font-nexon-maplestory
## font-nordwand-mono
## font-paper-mono
## font-pennstander
## font-pyeojin-gothic
## font-redaction
## font-redaction-10
## font-redaction-100
## font-redaction-20
## font-redaction-35
## font-redaction-50
## font-redaction-70
## font-scoutie-sans
## font-suite
## font-tiny5-duo
## font-valley-sans
## font-xmind
## forel: Rule-based file automation
## gamehub: Compatibility layer for running Windows and Steam games
## gamemaker@beta: Complete development tool for making 2D games
## gamemaker@lts: Complete development tool for making 2D games
## genoffice: Open-source AI office suite
## ghost-downloader: Cross-platform multithreaded download manager
## ghostex: Workspace for running and reviewing multiple CLI coding agents
## gitdifferent: Git client built around a three-way merge tool
## glean: Workplace search and AI assistant
## gloomberb: Finance terminal
## gridcraft: Spreadsheet editor
## grok-bot: AI teammates that work across your apps and tools
## hagimimonitordirect: Menu bar monitor for system performance and hardware
## headroom: Reduce token usage for Claude Code and Codex
## hermes-desktop: Open-source desktop AI agent
## highball: Tool to run Windows games
## hol-guard: Local-first runtime firewall for AI coding agents
## holst: Online whiteboard for team collaboration
## homebrew-app: Homebrew's official GUI
## hoptodesk: Remote desktop and remote support tool with end-to-end encryption
## hotkeyclash: Keyboard shortcut conflict detector
## ideashell: AI partner for notes, voice, and to-dos
## ideashell-cn: AI partner for notes, voice, and to-dos (China edition)
## incy: Proxy client
## itermcompanion: Pairs iTerm2 with the iTerm2 Companion iPhone app
## itsypad: Tiny, fast scratchpad and clipboard manager
## jlcone: Desktop client for JLCPCB quoting, ordering and order tracking
## jpki: Digital signature and authentication client for the My Number Card (JPKI)
## juicy: Menu bar battery monitor with custom charge alerts and health tracking
## keeperdb: Database management tool for Postgres, MySQL, SQLite, MSSQL, Oracle, Redshift
## kero: Terminal app optimised for agents
## keyboop: Keyboard layout switcher with local voice dictation
## keychron-assistant: Companion app for Keychron Launcher's Quick Start feature
## keyecho: Mechanical keyboard sounds for every keystroke
## keyty: Keyboard and mouse input visualizer
## kirocrew: Persistent AI development workspace with multi-agent support
## kkterm: Local-first administration workspace for terminals, SSH, and SFTP
## koe: Zero-GUI voice input tool
## koreader: Document viewer for e-ink devices
## langdock: Platform for AI Adoption
## leigod: Game network accelerator
## lemonade-server: Local LLM server with GPU and NPU acceleration
## libation: Audible audiobook manager and liberator
## lightcraft: Photo library manager and raw image developer
## linguax: Menu-bar utility for third-party mice with smooth scrolling and mapping
## littlebird: AI assistant that captures meetings and work context
## lm-studio-bionic: AI agent for working with open models
## local-studio: Local workstation for running and managing language models
## lody: Share coding agent sessions across desktop and mobile
## logseq-og: Privacy-first, open-source platform for knowledge sharing and management
## look: Keyboard-first local launcher
## lumide: Agent-native code editor
## luna-display: Use your iPad as a wireless second display
## luna-secondary: Turn a computer or tablet into a second display
## mac-performance-monitor: Menu bar performance monitor with recorded history and analytics
## mac-sai: System cleaner, optimiser, and malware scanner
## macdirstat: Disk space analyser
## macshot-offline: Screenshot and screen recording tool without upload integrations
## magpie: Model gateway for AI coding agents
## mangodisk: Disk cleaner and storage analyser
## manus-cue: Personal AI agents with their own identities
## markdown-preview: Markdown previewer with bundled Quick Look extension
## markpad: Markdown viewer and editor
## markviewer: Minimal markdown editor
## mcplinker: Manage and sync MCP server configurations across AI clients
## mdhero: Markdown viewer and editor
## meetingrecorder: Recorder for meetings capturing mic and system audio
## mend: Application security scanning CLI
## mindroom: Self-hostable AI stack for multi-user, multi-agent workflows on Matrix
## minmaxcal: Minimal menu bar calendar, maximal full-screen notifications
## monet: Multi-engine mission control for coding agents
## mongrel: Database workbench with terminals, containers, Kubernetes, and API client
## moonfin: Media streaming client for Jellyfin and Emby
## motrix@beta: Open-source download manager
## muesli: Local-first dictation and meeting transcription
## muse-code: Interactive terminal coding agent
## napari: Multi-dimensional image viewer for Python
## nativ: Run AI models locally
## nebius: Command-line interface for Nebius
## neodisk: Read-only disk space visualiser
## neon-vision-editor: Native code and text editor
## network-weather: Network diagnostics tool
## nextdns-app: Encrypted DNS client with ad and tracker blocking
## nextpad++: Unofficial native port of Notepad++
## nodeterm: Node-based terminal manager for terminals and coding agents on a canvas
## notomo: Markdown shortcuts, quick actions and AI for Apple Notes
## nuphyio: Keyboard configurator for NuPhy devices
## nvidia-pair: Local inference router for a group of compatible computers
## ollama-binary: Get up and running with large language models locally
## omniwm: Tiling window manager
## omniwm@canary: Tiling window manager
## onit-sidekick: AI chat panel
## open-science: AI research workbench with scientific agents and notebooks
## openclip: Instant actions for selected text
## opendisk: Disk space analyser
## opendisplay: Second-display utility for iPhone and iPad over USB and Wi-Fi
## opendisplay-receiver: Receiver that turns a computer into a second display for OpenDisplay
## openplc-editor: IDE for creating programs for the OpenPLC Runtime
## openwhispr: Privacy-first voice-to-text dictation with AI agents
## orbit: Multiple Google accounts in isolated sessions in one window
## otty: Terminal emulator built for code agents
## owlocr: On-device OCR for screenshots, images, and PDFs
## pastebot@2: Workflow application to improve productivity
## pdfcraft: PDF editor
## peel: App uninstaller and disk space cleaner
## pen: Agentic design canvas
## perplexity: AI-powered answer engine with Personal Computer agent
## petal: Multi-window screen sharing where each shared window becomes a native window
## petdex: Desktop pet that reflects coding agent activity
## phosphene: Custom video wallpapers for the desktop and lock screen
## photocraft: Image editor
## phtv: Vietnamese input method
## picmal: Converts and compresses images, video, audio and PDFs locally
## picsart-ai-playground: Workspace for AI image, video and audio creation
## pixcake: AI photo editing software for commercial photography
## plane: Project management tool for tasks, sprints and docs
## portkiller: Monitor listening ports and kill their processes
## prisma-access-browser: Secure enterprise browser with built-in threat and data protection
## privacynotes: End-to-end encrypted notes, tasks, files, journal, passwords and bookmark sync
## proxybridge: Proxy client with per-application traffic routing rules
## prusaslicer@preview: G-code generator for 3D printers (RepRap, Makerbot, Ultimaker etc.)
## psysonic: Desktop client for Navidrome and other Subsonic-compatible servers
## pulse: System activity monitor for CPU, memory, GPU, disk and network
## purge: Clears caches and junk files by moving them to the Trash
## qoder: Agentic coding platform
## quarkclouddrive: Cloud storage and file management platform
## raycast-glaze: Create desktop apps by chatting with AI
## receipts-space: Organise receipts, invoices and other documents
## recordly: Creator-focused screen recorder with auto-zoom, cursor effects, and more
## redot: Multi-platform 2D and 3D game engine
## relay: Menu bar app for building LLM prompts from files, clipboard and voice notes
## reolink: Client for viewing and managing security cameras and NVRs
## rew: Record, visualise and measure audio
## riverscript: AI platform for recording and transcribing system audio from any app
## robbietilton-compositor: Photoshop alternative
## roslynpad: C# editor and runner based on Roslyn
## ruffle: Flash Player emulator
## ruswitcher: Keyboard layout switcher
## sacnview: Tool for monitoring and sending the Streaming ACN lighting control protocol
## saega: Dictation and meeting transcription for Swedish and Norwegian
## sandisk: Managing SanDisk external drives
## sdrmm-app: Modular, client-server software-defined radio
## sentry-cli: Command-line utility to interact with Sentry
## sessionwatcher: Menu bar monitor for AI coding assistant usage and limits
## sidex: Code editor based on VS Code and Tauri
## siliconscope: System monitor for Apple Silicon with ANE, Media Engine and bandwidth tracking
## sina-finance: Stock market data and financial news platform
## sjmcl: Minecraft launcher built with the community
## skills-manager: Manage, sync, and organise AI agent skills across coding tools
## smallstepagent: Device identity and certificate management daemon
## snapline: Screenshot, screen recording and GIF tool
## sogouinput: Input method supporting full and double spelling
## solidcraft: Parametric 3D CAD modeller
## solidtime: Open-source time tracker
## sonarqube-cli: Code quality and security for terminal workflows, scripts, and AI agents
## sononym: AI-powered sample browser for exploring audio samples
## sound-studio: Audio recorder and editor
## soundcraft: Digital audio workstation
## space-rabbit: Removes animations when switching between Spaces
## spacejump: Menu bar utility to name and switch desktop Spaces
## spencer: Window and workspace layout manager across Spaces and displays
## sprites: Command-line interface for Fly.io Sprites
## ssl-360: Plugin mixer and control software for SSL 360-enabled hardware
## ssl-download-manager: Software manager for SSL plug-ins
## stashcat: Secure messenger for organisations
## status-trio: Menu bar and Dock monitor for Wi-Fi, battery, and volume
## stockbit: Indonesian stock trading and analysis platform
## subtitle-edit: Subtitle editor
## superhuman-docs: Desktop client for team documents
## swiftcord: Native Discord client
## switchbar: Browser and email client picker
## switchy: Switch Magic Keyboard, Trackpad and Mouse between Macs
## sxitch: Tree-based app switcher
## tabularis: Lightweight database management tool
## tabularis@nightly: Lightweight database management tool
## taperlabs-shadow: AI meeting notetaker
## tapmap: Visualise network connections on an interactive world map
## task-manager-tmog: System monitor that identifies resource-heavy processes
## tauritavern: SillyTavern-compatible native client
## tcp-viewer: Packet capture and inspection tool
## telari: Markdown reader built for typography
## telegram@beta: Messaging app with a focus on speed and security
## tencent-yingyongbao: Tencent application store
## terminal-browser: Terminal-based web browser
## textream: Teleprompter that highlights scripts in real time as you speak
## textus: WYSIWYG Markdown editor with built-in AI writing tools
## thoughtdag: Visual workspace for editable LLM context graphs
## threat-dragon: Threat modeling tool
## tickernotch: Tickers, news, weather and social counters beside the notch or in the menu bar
## tight-studio: Screen recorder and video editor
## tine: Outliner for Markdown and Org notes
## tnas-pc: Desktop client for TerraMaster TNAS network storage devices
## token-monitor: Monitor token usage, costs, and limits across AI coding tools
## tone3000: Amp modeling plug-in for Neural Amp Modeler captures and impulse responses
## toolhive-studio: Desktop application to install, manage, and run MCP servers
## tracexy: Inspect network sessions, protocols, processes, and packet evidence
## triggerflo: Focus timer and Kanban board for tracking tasks
## tungsten-edge: Window-oriented taskbar that replaces the Dock
## tutti: Workspace for connecting and coordinating AI agents
## unity-cli: Command-line interface for Unity
## unity-hub@beta: Management tool for Unity
## unsloth: Desktop application for Unsloth Studio
## vectorcraft: Vector editor
## vercel: Command-line interface for Vercel
## vernier-graphical-analysis: Instrument data analysis tool
## vernier-instrumental-analysis: Instrument data acquisition tool
## vicinae: Application launcher and command palette
## volumehud: Bring back the pre-Tahoe volume and brightness HUDs
## vorssaint: Menu bar toolkit with keep-awake, system monitor and volume mixer
## waku: Native desktop app for coding agents
## warp-agent-cli: Agentic development environment for command-line workflows
## wblock: Ad blocker for Safari
## wheelwizard: Mod manager for Mario Kart Wii and Retro Rewind
## willow-voice: AI-powered voice dictation and writing assistant
## wordcraft: Word processor
## work-louder-input: Keyboard configurator for Work Louder devices
## workbuddy-ai: AI agent for everyday office work
## workbuddy-cn: AI agent for everyday office work
## wsl-manager: Manage native Linux VMs and remote WSL distros
## yap-app: On-device voice dictation
## zcode: AI-assisted development environment
## zeal: Offline documentation browser
## zed-delta: Multiplayer environment for coding with agents
## zentty: Terminal for agent-driven development
## zush: AI-powered file renamer and organiser
## 
## You have 117 outdated formulae and 3 outdated casks installed.
## 
## llvm  is already installed but outdated (so it will be upgraded).
## ==> Downloading bottle manifests
## ✔︎ Bottle Manifest llvm (23.1.4)
## ==> Would upgrade 1 formula:
## llvm 21.1.1 -> 23.1.4
## ==> Would upgrade 2 dependencies for llvm:
## xz  5.8.3  -> 5.8.4
## z3  4.15.3 -> 5.3.3
## ==> Fetching downloads for: llvm
## ✔︎ Bottle Manifest xz (5.8.4)
## ✔︎ Bottle Manifest z3 (5.3.3)
## ✔︎ Bottle xz (5.8.4)
## ✔︎ Bottle z3 (5.3.3)
## ✔︎ Bottle llvm (23.1.4)
## ==> Installing dependencies for llvm: xz and z3
## ==> Upgrading llvm dependency: xz (5.8.3 -> 5.8.4)
## ==> Pouring xz--5.8.4.arm64_tahoe.bottle.tar.gz
## 🍺  /opt/homebrew/Cellar/xz/5.8.4: 96 files, 2.7MB
## ==> Upgrading llvm dependency: z3 (4.15.3 -> 5.3.3)
## ==> Pouring z3--5.3.3.arm64_tahoe.bottle.tar.gz
## 🍺  /opt/homebrew/Cellar/z3/5.3.3: 143 files, 44.9MB
## ==> Installing llvm
## ==> Pouring llvm--23.1.4.arm64_tahoe.bottle.tar.gz
## 🍺  /opt/homebrew/Cellar/llvm/23.1.4: 9,338 files, 1.9GB
## ==> Cleanup
## Removing: /opt/homebrew/Cellar/llvm/21.1.1... (9,310 files, 1.8GB)
## Disable this behaviour by setting `HOMEBREW_NO_INSTALL_CLEANUP=1`.
## Hide these hints with `HOMEBREW_NO_ENV_HINTS=1` (see `man brew`).
## ==> `brew cleanup` has not been run in the last 30 days, running now...
## Disable this behaviour by setting `HOMEBREW_NO_INSTALL_CLEANUP=1`.
## Hide these hints with `HOMEBREW_NO_ENV_HINTS=1` (see `man brew`).
## Removing: /opt/homebrew/Cellar/xz/5.8.3... (96 files, 2.7MB)
## Removing: /Users/ivy/Library/Caches/Homebrew/xz--5.8.3... (770.8KB)
## Removing: /Users/ivy/Library/Caches/Homebrew/xz_bottle_manifest--5.8.3... (11.8KB)
## Removing: /opt/homebrew/Cellar/z3/4.15.3... (120 files, 33.5MB)
## Removing: /Users/ivy/Library/Caches/Homebrew/portable-ruby-4.0.5_1.arm64_big_sur.bottle.tar.gz... (12.7MB)
## Removing: /Users/ivy/Library/Caches/Homebrew/bootsnap/4d4f04dd5cb2b3d1cc2088fdde2e7ea415ab6a872c50a809c9bfa164253517b3... (1,041 files, 9.3MB)
## Removing: /Users/ivy/Library/Logs/Homebrew/openssl@3... (64B)
## Removing: /Users/ivy/Library/Logs/Homebrew/ca-certificates... (64B)
## Removing: /Users/ivy/Library/Logs/Homebrew/node... (64B)
## ==> Caveats
## ==> llvm
## CLANG_CONFIG_FILE_SYSTEM_DIR: /opt/homebrew/etc/clang
## CLANG_CONFIG_FILE_USER_DIR:   ~/.config/clang
## 
## LLD and LLDB are now provided in separate formulae:
##   brew install lld
##   brew install lldb
## 
## Z3 solver support will be removed in LLVM 24 as it is unsupported upstream,
## see https://github.com/llvm/llvm-project/pull/205370
## 
## Using `clang`, `clang++`, etc., requires a CLT installation at `/Library/Developer/CommandLineTools`.
## If you don't want to install the CLT, you can write appropriate configuration files pointing to your
## SDK at ~/.config/clang.
## 
## To use the bundled libunwind please use the following LDFLAGS:
##   LDFLAGS="-L/opt/homebrew/opt/llvm/lib/unwind -lunwind"
## 
## To use the bundled libc++ please use the following LDFLAGS:
##   LDFLAGS="-L/opt/homebrew/opt/llvm/lib/c++ -L/opt/homebrew/opt/llvm/lib/unwind -lunwind"
## Features newer than system libc++ will require the following define to enable
## (support for this may be removed in a future major LLVM release):
##   CPPFLAGS="-D_LIBCPP_DISABLE_AVAILABILITY"
## 
## NOTE: You probably want to use the libunwind and libc++ provided by macOS unless you know what you're doing.
## 
## llvm is keg-only, which means it was not symlinked into /opt/homebrew,
## because macOS already provides this software and installing another version in
## parallel can cause all kinds of trouble.
## 
## If you need to have llvm first in your PATH, run:
##   printf '%s\n' export\ PATH\=/opt/homebrew/opt/llvm/bin:\$PATH >> ~/.zshrc
## 
## For compilers to find llvm you may need to set:
##   export LDFLAGS=-L/opt/homebrew/opt/llvm/lib
##   export CPPFLAGS=-I/opt/homebrew/opt/llvm/include
## 
## For cmake to find llvm you may need to set:
##   export CMAKE_PREFIX_PATH=/opt/homebrew/opt/llvm
```

Download Rcpp (to run C++ in R)

```r
install.packages("Rcpp")
```




## Hello World program




Day 2: Variables, data types (int, float, char, bool), and basic I/O (cin, cout)



Day 3: Operators (arithmetic, relational, logical) and expressions
Day 4: Control flow: if, if-else, nested if
Day 5: Loops: for, while, do-while
Day 6: Functions: declaration, definition, calling, return types
Day 7: Practice simple programs combining above concepts

Week 2: Object-Oriented Programming (OOP)
Day 1: Classes and objects, defining a class with data members and member functions
Day 2: Constructors and destructors
Day 3: Encapsulation: access specifiers (public, private, protected)
Day 4: Inheritance basics and types of inheritance
Day 5: Polymorphism: function overloading and overriding
Day 6: Virtual functions and abstract classes
Day 7: Practice OOP programs

Week 3: Advanced Features
Day 1: Pointers: declaration, dereferencing, pointer arithmetic
Day 2: References and their differences from pointers
Day 3: Dynamic memory allocation: new and delete
Day 4: Arrays and multidimensional arrays
Day 5: C-strings and string handling
Day 6: Introduction to vectors (dynamic arrays)
Day 7: Practice memory management and data structure problems

Week 4: Standard Template Library (STL)
Day 1: Introduction to STL and containers overview
Day 2: Vector and list containers
Day 3: Map and set containers
Day 4: Iterators: types and usage
Day 5: STL algorithms: sort, find, count, etc.
Day 6: Practice STL with coding problems
Day 7: Review and integrate STL in small programs

Week 5: File I/O and Exception Handling
Day 1: File input and output streams (ifstream, ofstream)
Day 2: Reading and writing files with examples
Day 3: Exception handling basics: try, catch, throw
Day 4: Standard exceptions and creating custom exceptions
Day 5: Practice error handling in programs
Day 6: Combine file I/O and exception handling
Day 7: Mini project involving file operations and error handling

Week 6: Templates and Advanced Concepts
Day 1: Function templates and usage
Day 2: Class templates
Day 3: Lambda expressions basics
Day 4: Smart pointers: unique_ptr, shared_ptr, weak_ptr
Day 5: Move semantics and rvalue references
Day 6: Understand and practice RAII (Resource Acquisition Is Initialization)
Day 7: Practice advanced C++ features in small programs

Week 7: Projects and Optimization
Day 1: Choose a small project idea (e.g., a simple game, calculator, or file manager)
Day 2: Design the project structure and classes
Day 3: Implement core functionality
Day 4: Add error handling and user input validation
Day 5: Debug and profile code for performance
Day 6: Optimize code and memory usage
Day 7: Final testing and documentation
