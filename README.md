# teamwork-loop

A document set for building software one journey at a time, with a collaborator
— an agent, or a new human — that starts every session cold.

Copy it into a new repository. It works before a line of the project's own
code exists. It tells whoever opens it where the project is, what is next, and how the work
is done here. As the project grows, the documents grow with it. Each user
journey lands through the same eight-step loop, and decisions land as ADRs.
Loose findings go to a home, so none are lost.

**Who it is for.** Anyone who builds software with an AI collaborator. For
that collaborator, context outside the repository does not exist. The same
mistakes come back every session unless something written down prevents them.

## What is in here

| Directory | What it is |
|---|---|
| `devflow/` | The development flow — guide, glossary (`GLOSSARY.md`), standing priors (`defaults/`), state machine, references (`hk-builtins.md`), and future release drafts (`design/`). Read and cited, **not** copied |
| `template/` | The document set at its initial version. Copied wholesale into a new project |
| `boot/` | **DevFlow Boot** (`teamwork-init`) — TUI, headless scaffolder, and repository verifier |

## Starting a project

By hand:

```bash
cp -r teamwork-loop/template/. /path/to/new-project/
cd /path/to/new-project
git init && git add -A && git commit -m "Document set at its initial version"
```

Or with DevFlow Boot. It asks what kind of project this is and which tools fill
each role. Then it writes the first two ADRs, `README.md` and `CLAUDE.md`, and
deletes the documents the project has not earned:

```bash
cd teamwork-loop/boot && uv run teamwork-init
```

Either way, the next step is to draft the first release's journeys.

## Read next

**[devflow/README.md](devflow/README.md)** — the three layers, the
two rules the set obeys, the planning and implementation session modes, step 0,
and what each file arrives carrying.

**[devflow/GLOSSARY.md](devflow/GLOSSARY.md)** — vocabulary, disambiguations,
and rejected names across `teamwork-loop`, `devflow/`, `template/`, and `boot/`.

**[devflow/state-machine.md](devflow/state-machine.md)** — DevFlow and DevFlow
Boot rendered as hierarchical state machines.

**[ROADMAP.md](ROADMAP.md)** — what is left to build for the framework itself,
including the 2.0 bring-your-own-tracker release.

**[devflow/references/hk-builtins.md](devflow/references/hk-builtins.md)** —
reference guide to `hk`'s builtin linters and formatters, paired with the
toolchain prior in [`devflow/defaults/toolchain.md`](devflow/defaults/toolchain.md).

## Licence

`template/` is public domain (CC0), so a project built from it owes nothing for
its own documents. `boot/` is AGPL-3.0, and `devflow/` and the writing about
DevFlow are CC BY-SA 4.0. Details in [LICENSE.md](LICENSE.md).
