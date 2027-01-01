# DevFlow Glossary

Vocabulary for **teamwork-loop** and its three pillars — `devflow/`, `template/`,
and `boot/` (**DevFlow Boot**). For the terms copied into every generated
project (journey, handoff, residue, dial, gate, etc.), see
[`../template/docs/glossary.md`](../template/docs/glossary.md#words-about-the-work-not-the-system)
rather than repeating them here.

**Rejected names are part of the record.** Recording a turned-down name stops
somebody from re-proposing it without noticing the collision or ambiguity that
ruled it out.

| Section | |
|---|---|
| [Words that mean different things in different places](#words-that-mean-different-things-in-different-places) | Check here first |
| [The framework and its three pillars](#the-framework-and-its-three-pillars) | Repo-level structure |
| [Framework-side terms](#framework-side-terms) | Maintenance, scaffolding, and verification |
| [Names considered and rejected](#names-considered-and-rejected) | And why |
| [Deliberately unnamed](#deliberately-unnamed) | Gaps not being filled yet |

---

## Words that mean different things in different places

| Word / file | In `teamwork-loop` (this repository) | Elsewhere / in a generated project |
|---|---|---|
| `CLAUDE.md` | Rules for working on **this** framework repository | Rules and the eight-step loop copied into a generated project ([`../template/CLAUDE.md`](../template/CLAUDE.md)) |
| `README.md` | Repository landing page ([`../README.md`](../README.md)), or `devflow/` guide ([`README.md`](README.md)) | The generated project's standalone landing page ([`../template/README.md`](../template/README.md)) |
| `roadmap` | [`../ROADMAP.md`](../ROADMAP.md) — what is left to build for `teamwork-loop` itself | `template/docs/roadmap.md` — a generated project's journey inventory and releases |
| `skills` | Local maintainer skills under `.claude/skills/` | Copied project skills (`handoff`, `step-8`) under `template/.claude/skills/` |
| `workflow` | GitHub Actions files in `.github/workflows/` | **Not** DevFlow — reserved for CI workflows to avoid collision |
| `method` | Object-oriented language methods (e.g., Python bound methods) | **Not** DevFlow — reserved for programming language terminology |

## The framework and its three pillars

**teamwork-loop.** The repository and overall project name. *"Team"* refers to
the partnership between a developer and a coding agent collaborating through a
shared repository and artifact set.

**DevFlow (`devflow/`).** The development flow pillar: the conceptual guide
([`README.md`](README.md)), standing priors (`defaults/`), state machine
([`state-machine.md`](state-machine.md)), reference catalogs (`references/`), and
future release drafts (`design/`). Read and cited at Step 0, never copied into
a project. Licensed CC BY-SA 4.0.

**Template (`template/`).** The copyable starter document set for a new project.
Kept byte-identical to what `cp -r template/.` produces so manual setup and
DevFlow Boot lead to the same result. Licensed CC0 1.0.

**DevFlow Boot (`boot/` / `teamwork-init`).** The bootstrapper pillar: the
Textual TUI (`app.py`), headless scaffolding engine (`plan.py`), and repository
integrity verifier (`verify.py`). Packaged and invoked as `teamwork-init`.
Licensed AGPL-3.0-only.

**Standing prior (`devflow/defaults/`).** A default decision brought to Step 0
(toolchain, storage ladder, language, design system) so projects record
acceptance or reasoned departure rather than re-deriving from scratch.

**Reference catalog (`devflow/references/`).** Permanent external-tool reference
material maintained alongside `devflow/` — e.g.,
[`references/hk-builtins.md`](references/hk-builtins.md) for `hk`'s builtin
linters and formatters.

**Design draft (`devflow/design/`).** Inputs and proposals for a future release
(such as [`design/2.0/routing-and-sweep-spec.md`](design/2.0/routing-and-sweep-spec.md))
— ideas, not specifications for the current release.

## Framework-side terms

**Anchor.** An exact placeholder string in `template/` paired with a renderer in
`boot/src/teamwork_init/anchors.toml` and `anchors.py`. `verify` asserts every
anchor occurs exactly once in its target template file.

**House prior (`HOUSE_PRIOR`).** The machine-readable prefill values in
`boot/src/teamwork_init/model.py` derived from `devflow/defaults/toolchain.md`.
`verify` asserts each value still appears in its source row.

**Conditional document.** A template document under `template/docs/` that is
kept only when the project earns it (e.g., `deployment.md`, `security.md`,
`backups.md`). DevFlow Boot prunes unselected ones and unlinks surviving
references without removing the surrounding boundary statement.

**Process version.** The semantic version on the `**Process:**` line of
[`../template/CLAUDE.md`](../template/CLAUDE.md), tagged `vX.Y.Z` on `main`.
Independent of DevFlow Boot's package version in `boot/pyproject.toml`.

**Five tool roles.** Task runner (`mise`), toolchain manager (`mise`),
environment manager (`mise`), dependency manager (`uv` for Python), and lint
and hook runner (`hk`). See [`defaults/toolchain.md`](defaults/toolchain.md).

**Escalation trigger.** A condition listed in `ADR 0001` that signals a project
has quietly moved to a higher-rigour kind (e.g., gaining data that cannot be
regenerated or a credential worth stealing), requiring dials to be reset.

**Verifier (`verify.py`).** The non-interactive integrity check invoked via
`uv run teamwork-init verify`. Checks anchors, `HOUSE_PRIOR` alignment, parsed
tables (`dev-process.md`, `docs/README.md`, `defaults/storage.md`), process
version, and every relative link and heading anchor across the repository.

## Names considered and rejected

| Wanted | Rejected | Why |
|---|---|---|
| Development flow pillar (`devflow/`) | `workflow` | Collides with GitHub Actions workflows in `.github/workflows/` |
| Development flow pillar (`devflow/`) | `method` | Overdetermined by OOP language terminology (e.g., Python methods) |
| Bootstrapper pillar (`boot/` / **DevFlow Boot**) | `tool` | Too generic; gives no clue whether it scaffolds, lints, or runs tasks |
| Bootstrapper pillar (`boot/` / **DevFlow Boot**) | `wizard` | Implies only an interactive form and obscures the headless scaffolder (`plan.py`) and integrity verifier (`verify.py`) |
| Process loop | `method loop` | Diverges from `dev-process.md` naming; kept in [`../template/docs/glossary.md`](../template/docs/glossary.md#words-about-the-work-not-the-system) |
| Process loop | `outer loop` | Implies a middle loop that does not exist |
| Clean-up / Layer pass | `clean-up journey`, `refactoring journey` | Neither is a journey — no actor and no new E2E |

## Deliberately unnamed

*Concepts that do not have a word yet, and should not get one until something
needs it. Record the gap here so a guess is not made accidentally.*
