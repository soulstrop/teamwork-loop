# Glossary

The domain language, and what each word means **in which context**. A word often
means one thing in the schema and a narrower thing in the domain. That is usually
deliberate. Where it is not, this says so.

**Why this document exists.** More than one defect is a naming problem dressed as
a bug. Examples are a key that collides with a method name, a code unique at
the wrong scope, a word that quietly got a third meaning. The rule is
[one word must not get a third meaning](design-notes.md#modelling). This is
where you check before spending the second.

**Rejected names are part of the record.** A name considered and turned down is
the cheapest way to stop somebody re-proposing it, and the reason is usually a
constraint that still holds.

| Section | |
|---|---|
| [Words that mean different things in different places](#words-that-mean-different-things-in-different-places) | Check here first |
| [The domain](#the-domain) | This project's own words |
| [Words about the work](#words-about-the-work-not-the-system) | Seeded with DevFlow's |
| [Names considered and rejected](#names-considered-and-rejected) | And why |
| [Deliberately unnamed](#deliberately-unnamed) | Gaps not being filled yet |

---

## Words that mean different things in different places

*The most valuable section and the one that stays empty longest, because a
collision has to be noticed before it can be written down. The win is to find one
while it is still free to avoid. The entry costs a line, and the unpicking costs
a journey.*

## The domain

*This project's words, grouped as the domain groups them rather than as the code
does. Each entry is one sentence saying what the thing is, and — where it
matters — what it is **not**.*

## Words about the work, not the system

These name how the work is done rather than what it does. They are here for the
same reason as everything above. They are precise, they could drift, and some of
them collide with words a codebase already took.

**Journey.** One actor completing one goal end to end. The unit of
implementation, and the thing a numbered document and a numbered E2E both refer
to.

**Journey loop.** The eight steps, once per journey. Step 8 is what feeds back
into the plan.

**Release loop.** The two units that end a release, **the clean-up** and **the
layer pass**. Each is closed by step 8, so what they find reaches the plan for
the releases still to come.

**Clean-up list.** The current release's list, in [`roadmap.md`](roadmap.md), of
work too small to deserve a journey and belonging to no other one. Filled from
handoff residue. Emptied by **the clean-up**, the journey-sized unit after the
release's last journey.

**Layer pass.** The last unit of a release: simplification read by layer rather
than by journey, aimed at the surfaces between layers. Distinct from step 6's
**simplification pass**, which covers only what one journey touched.

*Rejected:* **clean-up journey** and **refactoring journey**, because neither is
a journey — no actor, and no new E2E.

**Inner loop.** The tight build cycle inside one journey — the `check` task and
the journey's own E2E, run continuously.

**Process loop.** The feedback loop that changes how the work is done. Its output
is [`dev-process.md`](dev-process.md), `CLAUDE.md` and the tasks, rather than the
application. Distinct from **residue** in that it is *reflective*: somebody
notices friction and goes looking, where residue arrives unbidden.

*Rejected:* **method loop**, because `dev-process.md` already names the subject
and a second word for it is the divergence this document exists to prevent.
**Outer loop**, because it implies a middle that does not exist.

**Residue.** What is in the handoff that is not already somewhere else — by
definition, something with no home. Worked to zero by **the residue loop** in
[`CLAUDE.md`](../CLAUDE.md#7-the-handoff-and-the-residue-loop).

**Handoff.** The current unit's register of what is not yet done or not yet
routed. **Shrinking it to nothing is the objective of the unit of work**, so it
gets shorter every session. The file is deleted because nothing is left in it,
not to declare the journey over. Revised in place, never
appended to. See [`handoff/README.md`](handoff/README.md).

**Step 0.** Project initialisation. Not a journey: no actor, and nothing an E2E
could assert. Produces the first ADRs and the filled-in `CLAUDE.md`.

**DevFlow.** The journey-by-journey development flow this document set
implements — the rules in [`CLAUDE.md`](../CLAUDE.md), the reasoning in
[`dev-process.md`](dev-process.md), and the supporting lifecycle documents.

**Project kind.** One of the four quality-bar profiles recorded in
[ADR 0001](adr/0001-what-kind-of-project-this-is.md) — `spike`, `learning`,
`on spec`, or `production` — which sets the defaults in the dial table.

**Escalation trigger.** A condition in
[ADR 0001](adr/0001-what-kind-of-project-this-is.md#reconsider-this-if) marking
when a project has quietly become a higher-rigour kind and its dials must be
revisited.

**Standing prior.** A default brought to Step 0 from the framework repository
rather than decided from scratch, cited in an ADR as taken unchanged or departed
from with a reason.

**Five tool roles.** The named jobs in
[ADR 0002](adr/0002-tooling-roles.md): task runner, toolchain manager,
environment manager, dependency manager, and **lint and hook runner** (one
runner driving linters, formatters, and git hooks across development,
pre-commit, and the gate).

**Fast lane.** The `check` task — lint, types, and fast tests run continuously
while working, before invoking **the gate** (`ship`).

**Cold start.** Entering a repository with no prior session memory, relying only
on committed artifacts.

**Planning mode / Implementation mode.** The two session scopes and context
budgets defined in [`README.md`](README.md#two-ways-in): planning works at
meso/macro scale (roadmap, ADRs, sketches), implementation at micro scale (one
journey and its handoff).

**Conditional document.** A document in `docs/` that earns its place only when a
stated condition holds (see [`README.md`](README.md#the-set)), and is otherwise
omitted or deleted.

**Dial.** A part of DevFlow that varies with the kind of project rather than
being a rule. The dials, and what each kind sets them to, are in
[`dev-process.md`](dev-process.md#the-dials-and-what-sets-them).

**The gate.** The `ship` task. The definition of done, and the thing nothing is
allowed past.

**Witness.** A value that explains a verdict rather than asserting it — the date
two windows both claim, rather than "they overlap". Prefer to return one, and derive
the boolean from it.

## Names considered and rejected

| Wanted | Rejected | Why |
|---|---|---|
| | | |

## Deliberately unnamed

*Concepts that do not have a word yet, and should not get one until something
needs it. Naming early means guessing at what a reader wants. Record the gap so
the guess is not made accidentally.*
