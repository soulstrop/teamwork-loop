# hk builtins, by language and vibe

This guide covers every builtin step that `hk builtins` lists in hk 2.16.0.
`hk builtins` gives only the step names. The grouping, the vibe ratings and the
descriptions are compiled by hand. The descriptions paraphrase how each tool
describes itself. The vibe ratings are opinion as of late 2026, and each one
compares a tool only with the others in its language group:

- 😎 **Cool kids:** new, fast (often written in Rust) and what new projects reach for.
- 👔 **Suits:** the established default that is safe, widely adopted and what
  enterprise CI already runs.
- 🦖 **Fossils:** superseded or barely maintained, and people move off them when they can.

Each entry gives the tool, its hk builtin names, and its kind: linter, type
checker, formatter, security, test, hygiene or other. Entries marked ⚠ are
unverified: the tool behind the builtin, or its homepage, is a guess.

**Languages:**
[Any file or repository](#any-file-or-repository) ·
[Multi-language web](#multi-language-web) ·
[AsciiDoc](#asciidoc) ·
[Bazel and Starlark](#bazel-and-starlark) ·
[C and C++](#c-and-c) ·
[C# and .NET](#c-and-net) ·
[Clojure](#clojure) ·
[CMake](#cmake) ·
[CSS](#css) ·
[Docker](#docker) ·
[dotenv](#dotenv) ·
[Elixir](#elixir) ·
[Git commit messages](#git-commit-messages) ·
[GitHub Actions](#github-actions) ·
[Go](#go) ·
[HCL](#hcl) ·
[HTML and ERB](#html-and-erb) ·
[Java](#java) ·
[JavaScript and TypeScript](#javascript-and-typescript) ·
[JSON](#json) ·
[Just](#just) ·
[Kotlin](#kotlin) ·
[Kubernetes](#kubernetes) ·
[Lua](#lua) ·
[Markdown](#markdown) ·
[mise and hk](#mise-and-hk) ·
[Nix](#nix) ·
[OpenAPI and AsyncAPI](#openapi-and-asyncapi) ·
[Packer](#packer) ·
[PHP](#php) ·
[Pkl](#pkl) ·
[Protocol Buffers](#protocol-buffers) ·
[Python](#python) ·
[reStructuredText](#restructuredtext) ·
[Ruby](#ruby) ·
[Rust](#rust) ·
[Shell](#shell) ·
[Snakemake](#snakemake) ·
[SQL](#sql) ·
[Swift](#swift) ·
[Terraform and OpenTofu](#terraform-and-opentofu) ·
[Text and prose](#text-and-prose) ·
[TOML](#toml) ·
[Typst](#typst) ·
[XML](#xml) ·
[YAML](#yaml)

## Any file or repository

### 😎 Cool kids

- **[keep-sorted](https://github.com/google/keep-sorted)** · `keep_sorted` · linter
  Keeps the lines between marker comments sorted, in any language.
- **[ls-lint](https://ls-lint.org)** · `ls_lint` · linter
  An extremely fast linter for directory and file names.
- **[lychee](https://lychee.cli.rs)** · `lychee`, `lychee_extended` · linter
  A fast, asynchronous link checker for Markdown, HTML and other text files.
- **contextlint** ⚠ · `contextlint` · linter
  Unverified. The name suggests it lints agent context files.
- **[Betterleaks](https://github.com/betterleaks/betterleaks)** ⚠ · `betterleaks` · security
  A secret scanner for code and git history.
- **[Kingfisher](https://github.com/mongodb/kingfisher)** · `kingfisher` · security
  MongoDB's fast secret scanner, which can check whether a found secret is still live.

### 👔 Suits

- **hk's built-in checks** · `byte_order_marker`, `check_added_large_files`,
  `check_case_conflict`, `check_executables_have_shebangs`,
  `check_merge_conflict`, `check_shebang_scripts_are_executable`,
  `check_symlinks`, `destroyed_symlinks`, `fix_smart_quotes`,
  `forbid_submodules`, `mixed_line_ending`, `newlines`, `no_commit_to_branch`,
  `trailing_whitespace` · hygiene
  hk's own versions of the classic pre-commit hooks, for whitespace, line
  endings, merge markers, oversized files, symlinks, shebangs and protected
  branches. ([hk](https://hk.jdx.dev))
- **hk's private key check** · `detect_private_key` · security
  Blocks commits that contain private key material. ([hk](https://hk.jdx.dev))
- **[EditorConfig Checker](https://editorconfig-checker.github.io)** · `editorconfig_checker` · linter
  Checks that files follow the rules in `.editorconfig`.
- **[Gitleaks](https://gitleaks.io)** · `gitleaks` · security
  Finds secrets such as passwords, API keys and tokens in git repositories and files.
- **[OSV-Scanner](https://google.github.io/osv-scanner)** · `osv_scanner` · security
  Google's scanner that matches project dependencies against the OSV vulnerability database.
- **[TruffleHog](https://github.com/trufflesecurity/trufflehog)** · `trufflehog` · security
  Finds, verifies and analyses leaked credentials.
- **[Renovate](https://docs.renovatebot.com)** · `renovate_deps` · other
  Automated dependency updates for many languages and platforms.

## Multi-language web

### 😎 Cool kids

- **[Biome](https://biomejs.dev)** · `biome` · linter, formatter
  One fast toolchain that formats and lints JavaScript, TypeScript, JSON, CSS and more.
- **[dprint](https://dprint.dev)** · `dprint` · formatter
  A pluggable, configurable code formatting platform written in Rust.

### 👔 Suits

- **[Prettier](https://prettier.io)** · `prettier` · formatter
  An opinionated code formatter for JavaScript, CSS, HTML, Markdown, YAML and more.

## AsciiDoc

### 👔 Suits

- **[Asciidoctor](https://asciidoctor.org)** · `asciidoctor` · linter
  A fast processor that converts AsciiDoc to HTML, DocBook and more. hk uses
  it to report document errors.

## Bazel and Starlark

### 👔 Suits

- **[Buildifier](https://github.com/bazelbuild/buildtools)** · `buildifier_format`, `buildifier_lint` · formatter, linter
  Bazel's tool for formatting and linting BUILD and Starlark files.

## C and C++

### 👔 Suits

- **[ClangFormat](https://clang.llvm.org/docs/ClangFormat.html)** · `clang_format` · formatter
  LLVM's formatter for C, C++, Objective-C and related languages.

### 🦖 Fossils

- **[cpplint](https://github.com/cpplint/cpplint)** · `cpp_lint` · linter
  Checks C++ code against Google's C++ style guide.
- **[Cppcheck](https://cppcheck.sourceforge.io)** · `cppcheck` · linter
  A static analysis tool for C and C++ that looks for undefined behaviour and dangerous patterns.

## C# and .NET

### 😎 Cool kids

- **[CSharpier](https://csharpier.com)** · `csharpier` · formatter
  An opinionated code formatter for C# and XML.

### 👔 Suits

- **[dotnet format](https://github.com/dotnet/format)** · `dotnet_format` · formatter
  Applies `.editorconfig` style and analyser fixes to .NET projects.
- **[Roslynator](https://josefpihrt.github.io/docs/roslynator)** · `roslynator` · linter
  A set of more than 500 analysers, refactorings and fixes for C#.

## Clojure

### 😎 Cool kids

- **[clj-kondo](https://github.com/clj-kondo/clj-kondo)** · `clj_kondo` · linter
  A linter for Clojure code that sparks joy.

### 🦖 Fossils

- **[cljstyle](https://github.com/greglook/cljstyle)** · `cljstyle` · formatter
  A tool for formatting Clojure code.

## CMake

### 🦖 Fossils

- **[cmake-format](https://github.com/cheshirekow/cmake_format)** · `cmake_format` · formatter
  A source code formatter for CMake listfiles.

## CSS

### 👔 Suits

- **[Stylelint](https://stylelint.io)** · `stylelint` · linter
  A mighty CSS linter that helps you avoid errors and enforce conventions.

## Docker

### 😎 Cool kids

- **[DCLint](https://github.com/zavoloklom/docker-compose-linter)** · `dclint` · linter
  A linter and fixer for Docker Compose files.
- **droast** ⚠ · `droast` · linter
  Unverified. A Dockerfile linter.

### 👔 Suits

- **[Hadolint](https://github.com/hadolint/hadolint)** · `hadolint` · linter
  A Dockerfile linter that checks best practices and runs ShellCheck on `RUN` instructions.

## dotenv

### 👔 Suits

- **[dotenv-linter](https://dotenv-linter.github.io)** · `dotenv_linter` · linter
  A lightning-fast linter for `.env` files, written in Rust.

## Elixir

### 👔 Suits

- **[mix compile](https://hexdocs.pm/mix/Mix.Tasks.Compile.html)** · `mix_compile` · type checker
  Compiles the project and reports warnings, including those from the
  compiler's type checks.
- **[mix format](https://hexdocs.pm/mix/Mix.Tasks.Format.html)** · `mix_fmt` · formatter
  Elixir's built-in code formatter.
- **[mix test](https://hexdocs.pm/mix/Mix.Tasks.Test.html)** · `mix_test` · test
  Runs the project's ExUnit tests.

## Git commit messages

### 😎 Cool kids

- **[Cocogitto](https://docs.cocogitto.io)** · `cocogitto_commit_msg` · linter
  A Conventional Commits toolbox for checking messages, bumping versions and
  writing changelogs.
- **[Harper](https://writewithharper.com)** · `harper_commit_message` · linter
  Harper's fast, private grammar checker, run on the commit message.

### 👔 Suits

- **hk's conventional commit check** · `check_conventional_commit` · linter
  Checks that the commit message follows Conventional Commits. ([hk](https://hk.jdx.dev))
- **[CSpell](https://cspell.org)** · `cspell_commit_message` · linter
  A spell checker for code, run on the commit message.

## GitHub Actions

### 😎 Cool kids

- **[zizmor](https://docs.zizmor.sh)** · `zizmor` · security
  A static analysis tool that finds security problems in GitHub Actions.
- **[pinact](https://github.com/suzuki-shunsuke/pinact)** · `pinact`, `pinact_update` · security
  Pins actions and reusable workflows to full commit hashes, and updates the pins.
- **[ghalint](https://github.com/suzuki-shunsuke/ghalint)** · `ghalint_action`, `ghalint_workflow` · linter
  Checks workflows and actions against security policies such as least-privilege permissions.
- **gh_actions_lock** ⚠ · `gh_actions_lock` · security
  Unverified. The name suggests it locks action versions.
- **jactionlint** ⚠ · `jactionlint` · linter
  Unverified.

### 👔 Suits

- **[actionlint](https://github.com/rhysd/actionlint)** · `actionlint` · linter
  A static checker for workflow files that also checks expressions and
  embedded shell scripts.

## Go

### 😎 Cool kids

- **[gofumpt](https://github.com/mvdan/gofumpt)** · `go_fumpt` · formatter
  A stricter gofmt.
- **[golines](https://github.com/segmentio/golines)** · `go_lines` · formatter
  Shortens long lines in Go code.
- **[golangci-lint fmt](https://golangci-lint.run)** · `golangci_lint_fmt` · formatter
  Runs gofmt, gofumpt, goimports and the other Go formatters through golangci-lint.
- **[go fix](https://pkg.go.dev/cmd/fix)** · `go_fix` · other
  Rewrites code to use newer language features and APIs.

### 👔 Suits

- **[gofmt](https://pkg.go.dev/cmd/gofmt)** · `go_fmt` · formatter
  Go's standard formatter.
- **[goimports](https://pkg.go.dev/golang.org/x/tools/cmd/goimports)** · `go_imports` · formatter
  gofmt, plus adding missing imports and removing unused ones.
- **[golangci-lint](https://golangci-lint.run)** · `golangci_lint` · linter
  A fast runner that runs dozens of Go linters in parallel.
- **[go vet](https://pkg.go.dev/cmd/vet)** · `go_vet` · linter
  Reports suspicious constructs, such as `Printf` calls whose arguments don't
  match the format string.
- **[revive](https://revive.run)** · `revive` · linter
  A fast, configurable, extensible linter for Go that replaces golint.
- **[Staticcheck](https://staticcheck.dev)** · `staticcheck` · linter
  An advanced Go linter that finds bugs and performance issues.
- **[gosec](https://github.com/securego/gosec)** · `go_sec` · security
  Inspects Go code for security problems.
- **[govulncheck](https://go.dev/doc/tutorial/govulncheck)** · `go_vuln_check` · security
  Reports known vulnerabilities that the code actually reaches.
- **[go mod tidy](https://go.dev/ref/mod#go-mod-tidy)** · `gomod_tidy` · other
  Makes `go.mod` match the imports in the source code.

### 🦖 Fossils

- **[errcheck](https://github.com/kisielk/errcheck)** · `err_check` · linter
  Finds unchecked errors in Go code. golangci-lint already includes it.

## HCL

### 👔 Suits

- **[hclfmt](https://github.com/hashicorp/hcl)** · `hclfmt` · formatter
  HashiCorp's formatter for HCL files.

## HTML and ERB

### 😎 Cool kids

- **[Herb](https://herb-tools.dev)** · `herb_format`, `herb_lint` · formatter, linter
  A fast, HTML-aware toolchain for parsing, linting and formatting ERB templates.

### 🦖 Fossils

- **ERB syntax check** ⚠ · `erb` · linter
  Checks templates by compiling them with Ruby's `erb`. ([erb](https://github.com/ruby/erb))

## Java

### 👔 Suits

- **[google-java-format](https://github.com/google/google-java-format)** · `google_java_format` · formatter
  Formats Java source code to follow Google's Java style.

## JavaScript and TypeScript

### 😎 Cool kids

- **[Oxc](https://oxc.rs)** · `ox_lint`, `oxfmt` · linter, formatter
  A fast JavaScript toolchain written in Rust. Oxlint advertises itself as
  50–100 times faster than ESLint.
- **[Deno](https://deno.com)** · `deno`, `deno_check` · linter, formatter, type checker
  A runtime with a linter, formatter and TypeScript checker built in.
- **[Bun](https://bun.sh)** · `bun_check` ⚠, `bun_fmt` ⚠, `bun_test` · type checker, formatter, test
  An all-in-one JavaScript runtime with a fast, Jest-compatible test runner.
- **[Vite+](https://viteplus.dev)** ⚠ · `vp_check`, `vp_fmt`, `vp_lint` · type checker, formatter, linter
  A unified toolchain that builds on Vite, Vitest and Oxc.
- **[astro check](https://astro.build)** · `astro` · type checker
  Runs diagnostics and type checks on an Astro project.
- **[Knip](https://knip.dev)** · `knip` · linter
  Finds unused files, dependencies and exports.
- **[Sherif](https://github.com/QuiiBz/sherif)** · `sherif` · linter
  An opinionated, zero-config linter for JavaScript monorepos.

### 👔 Suits

- **[ESLint](https://eslint.org)** · `eslint` · linter
  The pluggable linting utility for JavaScript and TypeScript.
- **[TypeScript](https://www.typescriptlang.org)** · `tsc`, `tsserver` · type checker
  The TypeScript compiler and its language server, used here to check types.
- **[sort-package-json](https://github.com/keithamus/sort-package-json)** · `sort_package_json` · formatter
  Sorts the keys of `package.json` into a conventional order.

### 🦖 Fossils

- **[StandardJS](https://standardjs.com)** · `standard_js` · linter
  A JavaScript style guide, linter and formatter that needs no configuration.
- **[XO](https://github.com/xojs/xo)** · `xo` · linter
  An opinionated ESLint wrapper with strict defaults.

## JSON

### 👔 Suits

- **[jq](https://jqlang.org)** · `jq` · linter
  A lightweight, flexible command-line JSON processor. hk uses it to check that
  files parse.

## Just

### 😎 Cool kids

- **[just --fmt](https://just.systems)** · `just_format` · formatter
  Formats justfiles with the `just` command runner.

## Kotlin

### 👔 Suits

- **[detekt](https://detekt.dev)** · `detekt` · linter
  A static code analyser for Kotlin.
- **[ktlint](https://pinterest.github.io/ktlint)** · `ktlint` · linter, formatter
  An anti-bikeshedding Kotlin linter with a built-in formatter.

## Kubernetes

### 👔 Suits

- **[KubeLinter](https://docs.kubelinter.io)** · `kube_linter` · linter
  Checks Kubernetes YAML and Helm charts against security and production-readiness rules.
- **[kubeconform](https://github.com/yannh/kubeconform)** · `kubeconform` · linter
  A fast validator for Kubernetes manifests.

## Lua

### 😎 Cool kids

- **[StyLua](https://github.com/JohnnyMorganz/StyLua)** · `stylua` · formatter
  An opinionated Lua formatter.
- **[selene](https://kampfkarren.github.io/selene)** · `selene` · linter
  A modern Lua linter written in Rust.

### 🦖 Fossils

- **[Luacheck](https://github.com/lunarmodules/luacheck)** · `luacheck` · linter
  A tool for linting and static analysis of Lua code.

## Markdown

### 😎 Cool kids

- **[rumdl](https://github.com/rvben/rumdl)** · `rumdl`, `rumdl_format` · linter, formatter
  A fast Markdown linter and formatter written in Rust.
- **[Mado](https://github.com/akiomik/mado)** · `mado` · linter
  A fast Markdown linter written in Rust.
- **[mdschema](https://github.com/jackchuka/mdschema)** · `mdschema` · linter
  Checks that Markdown documents follow a schema of required headings and sections.

### 👔 Suits

- **[markdownlint](https://github.com/DavidAnson/markdownlint)** · `markdown_lint` · linter
  A style checker and linter for Markdown and CommonMark files.

## mise and hk

### 😎 Cool kids

- **[hk](https://hk.jdx.dev)** · `hk_test`, `hk_validate` · test, linter
  Runs hk's step tests and validates `hk.pkl`.
- **[mise](https://mise.jdx.dev)** ⚠ · `mise`, `mise_config_dir` · formatter, linter
  The front-end to your dev environment: it manages tools, environment
  variables and tasks. hk uses it to format and check mise configuration.
- **[aqua](https://aquaproj.github.io)** · `aqua_update_checksum` · other
  A declarative CLI version manager. This builtin updates its checksum file.

## Nix

### 😎 Cool kids

- **[deadnix](https://github.com/astro/deadnix)** · `deadnix` · linter
  Finds and removes unused code in Nix files.
- **[nil](https://github.com/oxalica/nil)** · `nil` · linter
  A Nix language server, used here for its diagnostics.
- **[nixf-diagnose](https://github.com/inclyc/nixf-diagnose)** · `nixf_diagnose` · linter
  A standalone diagnostics tool for Nix, built on nixf.

### 👔 Suits

- **[nixfmt](https://github.com/NixOS/nixfmt)** · `nixpkgs_format` · formatter
  The official formatter for Nix code.
- **[nix fmt](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-fmt)** · `nix_fmt` · formatter
  Runs the formatter that the flake declares.

### 🦖 Fossils

- **[Alejandra](https://github.com/kamadorueda/alejandra)** · `alejandra` · formatter
  An uncompromising Nix formatter. nixfmt is now the official choice.

## OpenAPI and AsyncAPI

### 😎 Cool kids

- **[vacuum](https://quobix.com/vacuum)** · `vacuum` · linter
  An ultra-fast OpenAPI linter, written in Go and compatible with Spectral rulesets.

### 👔 Suits

- **[Spectral](https://stoplight.io/open-source/spectral)** · `spectral` · linter
  A flexible JSON and YAML linter with built-in rulesets for OpenAPI and AsyncAPI.

## Packer

### 👔 Suits

- **[packer fmt](https://developer.hashicorp.com/packer)** · `packer_fmt` · formatter
  Formats Packer templates to the canonical HCL style.

## PHP

### 👔 Suits

- **[PHPStan](https://phpstan.org)** · `phpstan` · type checker
  Finds bugs in PHP code without running it.
- **[PHP-CS-Fixer](https://cs.symfony.com)** · `php_cs` · formatter
  Fixes PHP code to follow coding standards such as PSR-12.

## Pkl

### 😎 Cool kids

- **[Pkl](https://pkl-lang.org)** · `pkl`, `pkl_format` · linter, formatter
  Apple's configuration-as-code language with validation built in. hk
  evaluates and formats `.pkl` files.

## Protocol Buffers

### 😎 Cool kids

- **[Buf](https://buf.build)** · `buf_format`, `buf_lint` · formatter, linter
  Modern Protobuf tooling for formatting, linting and breaking-change detection.

### 🦖 Fossils

- **[protolint](https://github.com/yoheimuta/protolint)** · `protolint` · linter
  A pluggable linter and fixer that enforces Protocol Buffer style.

## Python

### 😎 Cool kids

- **[Ruff](https://docs.astral.sh/ruff)** · `ruff`, `ruff_format` · linter, formatter
  An extremely fast Python linter and formatter, written in Rust.
- **[ty](https://docs.astral.sh/ty)** · `ty` · type checker
  Astral's extremely fast Python type checker and language server.
- **[Pyrefly](https://pyrefly.org)** · `pyrefly` · type checker
  Meta's fast Python type checker and language server, written in Rust.
- **[Zuban](https://zubanls.com)** · `zuban` · type checker
  A high-performance Python type checker and language server that is compatible with mypy.

### 👔 Suits

- **[mypy](https://mypy-lang.org)** · `mypy` · type checker
  The original static type checker for Python.
- **[Pyright](https://microsoft.github.io/pyright)** · `pyright` · type checker
  Microsoft's fast static type checker for Python.
- **[Black](https://black.readthedocs.io)** · `black` · formatter
  The uncompromising Python code formatter.
- **[Pylint](https://pylint.readthedocs.io)** · `pylint` · linter
  A static code analyser that checks for errors, enforces a coding standard
  and suggests refactors.
- **hk's Python checks** · `python_check_ast`, `python_debug_statements` · linter
  Checks that Python files parse and contain no leftover debugger calls. ([hk](https://hk.jdx.dev))
- **[Bandit](https://bandit.readthedocs.io)** · `bandit` · security
  Finds common security issues in Python code.

### 🦖 Fossils

- **[Flake8](https://flake8.pycqa.org)** · `flake8` · linter
  Checks Python code against PEP 8 style and for programming errors. Ruff
  covers the same ground.
- **[isort](https://pycqa.github.io/isort)** · `isort` · formatter
  Sorts Python imports. Ruff covers this too.

## reStructuredText

### 👔 Suits

- **[rstcheck](https://github.com/rstcheck/rstcheck)** · `rstcheck` · linter
  Checks the syntax of reStructuredText files and the code blocks in them.

## Ruby

### 😎 Cool kids

- **[Standard Ruby](https://github.com/standardrb/standard)** · `standard_rb` · linter, formatter
  A Ruby style guide, linter and formatter that needs no configuration, built on RuboCop.

### 👔 Suits

- **[RuboCop](https://rubocop.org)** · `rubocop`, `rubocop_server` · linter, formatter
  A Ruby static code analyser and formatter that follows the community Ruby
  style guide. `rubocop_server` runs it in server mode for faster runs.
- **[Sorbet](https://sorbet.org)** · `sorbet` · type checker
  Stripe's fast, powerful type checker for Ruby.
- **[Brakeman](https://brakemanscanner.org)** · `brakeman` · security
  A static analysis security scanner for Ruby on Rails.
- **[bundler-audit](https://github.com/rubysec/bundler-audit)** · `bundle_audit` · security
  Patch-level verification for Bundler: it checks `Gemfile.lock` for vulnerable gems.

### 🦖 Fossils

- **[fasterer](https://github.com/DamirSvrtan/fasterer)** · `fasterer` · linter
  Suggests faster Ruby idioms.
- **[Reek](https://github.com/troessner/reek)** · `reek` · linter
  A code smell detector for Ruby.

## Rust

### 😎 Cool kids

- **[cargo-deny](https://embarkstudios.github.io/cargo-deny)** · `cargo_deny` · security
  A cargo plugin that lints dependencies for licences, advisories, bans and sources.

### 👔 Suits

- **[cargo check](https://doc.rust-lang.org/cargo)** · `cargo_check` · type checker
  Checks a package and its dependencies for errors without building a binary.
- **[Clippy](https://doc.rust-lang.org/clippy)** · `cargo_clippy` · linter
  A collection of lints that catch common mistakes and improve Rust code.
- **[rustfmt](https://github.com/rust-lang/rustfmt)** · `cargo_fmt`, `rustfmt` · formatter
  Formats Rust code to the official style.
- **[cargo test](https://doc.rust-lang.org/cargo)** · `cargo_test` · test
  Runs a package's unit, integration and documentation tests.

## Shell

### 😎 Cool kids

- **[shfmt](https://github.com/mvdan/sh)** · `shfmt` · formatter
  A shell parser and formatter that supports POSIX shell, Bash and mksh.
- **[Shellharden](https://github.com/anordal/shellharden)** · `shellharden` · linter
  Highlights unsafe shell code and rewrites it to be safer, with a focus on quoting.

### 👔 Suits

- **[ShellCheck](https://www.shellcheck.net)** · `shellcheck` · linter
  A static analysis tool that finds bugs in shell scripts.

## Snakemake

### 👔 Suits

- **[Snakemake](https://snakemake.github.io)** · `snakemake` · linter
  A workflow management system. `snakemake --lint` checks workflows for
  common mistakes.
- **[snakefmt](https://github.com/snakemake/snakefmt)** · `snakefmt` · formatter
  The uncompromising Snakemake code formatter.

## SQL

### 👔 Suits

- **[SQLFluff](https://sqlfluff.com)** · `sql_fluff` · linter
  A modular SQL linter and auto-formatter that supports many dialects and templated code.

## Swift

### 👔 Suits

- **[SwiftLint](https://realm.github.io/SwiftLint)** · `swiftlint` · linter
  Enforces Swift style and conventions.
- **[xcodebuild](https://developer.apple.com/xcode)** · `xcodebuild` · type checker
  Apple's command-line build tool for Xcode projects, used here to compile and
  check the code.

## Terraform and OpenTofu

### 😎 Cool kids

- **[OpenTofu](https://opentofu.org)** · `tofu`, `tofu_validate` · formatter, linter
  The open-source fork of Terraform under the Linux Foundation. These steps run
  `tofu fmt` and `tofu validate`.

### 👔 Suits

- **[Terraform](https://developer.hashicorp.com/terraform)** · `terraform`, `terraform_validate` · formatter, linter
  HashiCorp's infrastructure-as-code tool. These steps run `terraform fmt` and
  `terraform validate`.
- **[Terragrunt](https://terragrunt.gruntwork.io)** · `terragrunt_hcl_fmt`, `terragrunt_hcl_validate` · formatter, linter
  An orchestrator for Terraform and OpenTofu. These steps format and validate
  its HCL files.
- **[TFLint](https://github.com/terraform-linters/tflint)** · `tf_lint` · linter
  A pluggable Terraform linter that catches provider-specific errors.
- **[terraform-docs](https://terraform-docs.io)** · `terraform_docs` · other
  Generates documentation from Terraform modules.

## Text and prose

### 😎 Cool kids

- **[Harper](https://writewithharper.com)** · `harper` · linter
  A fast, private grammar checker that runs offline.
- **[typos](https://github.com/crate-ci/typos)** · `typos` · linter
  A source code spell checker with few false positives, fast enough to run on
  every commit.

### 👔 Suits

- **[Vale](https://vale.sh)** · `vale` · linter
  A prose linter that enforces a style guide, built for documentation teams.
- **[CSpell](https://cspell.org)** · `cspell` · linter
  A spell checker for code.
- **[textlint](https://textlint.github.io)** · `textlint` · linter
  A pluggable linting tool for text and Markdown.

## TOML

### 😎 Cool kids

- **[Tombi](https://tombi-toml.github.io/tombi)** · `tombi`, `tombi_format` · linter, formatter
  A TOML toolkit with a formatter, linter and language server.

### 🦖 Fossils

- **[Taplo](https://taplo.tamasfe.dev)** · `taplo`, `taplo_format` · linter, formatter
  A TOML toolkit with a formatter, validator and language server.

## Typst

### 😎 Cool kids

- **[Tinymist](https://github.com/Myriad-Dreamin/tinymist)** · `tinymist` · linter
  An integrated language service for Typst, used here for its diagnostics.
- **[typstyle](https://github.com/Enter-tainer/typstyle)** · `typstyle` · formatter
  A beautiful and reliable Typst code formatter.

## XML

### 👔 Suits

- **[xmllint](https://gitlab.gnome.org/GNOME/libxml2)** · `xmllint` · linter
  libxml2's command-line XML parser and validator.

## YAML

### 😎 Cool kids

- **[ryl](https://github.com/owenlamont/ryl)** · `ryl`, `ryl_format`, `ryl_markdown` ⚠, `ryl_markdown_format` ⚠ · linter, formatter
  A fast YAML linter written in Rust and compatible with yamllint. The
  `_markdown` steps appear to run it on the YAML in Markdown files.

### 👔 Suits

- **[yamllint](https://yamllint.readthedocs.io)** · `yamllint` · linter
  A linter for YAML that checks syntax, key repetition, indentation and line length.
- **[yamlfmt](https://github.com/google/yamlfmt)** · `yamlfmt` · formatter
  Google's extensible command-line YAML formatter.
- **[ansible-lint](https://ansible.readthedocs.io/projects/lint)** · `ansible_lint` · linter
  Checks Ansible playbooks, roles and collections for practices and behaviour
  that could be improved.
- **[yq](https://mikefarah.gitbook.io/yq)** · `yq` · linter
  A portable command-line processor for YAML, JSON and XML. hk uses it to check
  that files parse.
