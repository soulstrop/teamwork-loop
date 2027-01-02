# CLAUDE.md

This repository is the teamwork-loop framework itself, not a project built with
it. **Rules only** — DevFlow is [`devflow/README.md`](devflow/README.md),
what is left to build is [`ROADMAP.md`](ROADMAP.md).

## Layout

| Path | What it is | Licence |
|---|---|---|
| `devflow/` | The development flow: guide, `GLOSSARY.md`, `defaults/` (standing priors, never copied), `state-machine.md`, `references/` (`hk-builtins.md`), and `design/` (future release drafts) | CC BY-SA |
| `template/` | Copied wholesale into each new project. Its `CLAUDE.md` is that project's, not this repository's | CC0 |
| `boot/` | **DevFlow Boot** (`teamwork-init`), the TUI, headless scaffolder, and verifier for `template/` | AGPL |

The licence by path is in [`LICENSE.md`](LICENSE.md). Contributions come under
[`CLA.md`](CLA.md).

## Rules

- **One fact, one home.** Link to the home rather than restating it. In
  `template/`, rules live in `CLAUDE.md` and their reasoning in
  `docs/dev-process.md`.
- **Template documents name tasks, not commands.** The project picks the tools.
- **Text `teamwork-init` fills is anchored** in
  `boot/src/teamwork_init/anchors.toml`. Change the anchor in the same commit as
  the template text it matches. The dial table in `template/docs/dev-process.md`
  is parsed by DevFlow Boot, so keep its shape.
- **After any change, run `check` in `boot/`** — lint, the tests, and `verify`,
  which also resolves every link and heading anchor in the checkout. After a
  rename, `check` lists the links to fix. Run `ship` before you tag a release.
  CI runs it on every push. The pre-commit hook runs `check` once a clone sets
  `git config core.hooksPath .githooks`.
- **Write agent-facing files for any agent.** `template/CLAUDE.md` and the
  template skills are read by agents other than Claude Code, so keep rules a
  harness may already enforce, such as `template/CLAUDE.md` §9. Rules over
  reasoning, one trigger per case in a skill description, and the target
  behaviour stated rather than the forbidden one.
- **Roadmap item numbers are permanent.** A late item takes the next number.
- **Documents say what is true now.** History is `git log`.
- **Commit subjects carry an area prefix** — `template:`, `skills:`, `tool:`,
  `process:`, `docs:`, `license:`.
