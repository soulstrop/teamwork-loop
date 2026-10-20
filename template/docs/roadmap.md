# Implementation plan

## Where we are

*Two or three sentences, rewritten every time a journey lands. Which release,
how far into it, what is next, and what the last journey found that changes the
rest. A reader arriving cold should be able to start from this paragraph.*

*If there is a deployed environment, name the release it runs. Add anything
about its state that would mislead somebody who assumed it was current.*

What the system is and who uses it is [`../README.md`](../README.md). Why it is
shaped as it is, is an [ADR](adr/README.md). What each unit of work must do is a
[journey](journeys/README.md). **This document is what is left to build.**

## Journey inventory

**Journeys exist in two forms**, and the distinction matters more than it looks:

- **A document** — a full journey specification in
  [`journeys/`](journeys/README.md), linked from the table. Every journey in the
  current release is one of these. So is anything deferred out of a previous
  release. It carries its document forward unchanged, rather than reverting to a
  line.
- **A sketch** — a row and a sentence, held in this table and nowhere else. It
  names a journey identified as necessary, without claiming to know what it says.

**Two reasons a journey is still a sketch**, and they are worth telling apart in
the row:

*Not thought about deeply yet.* Real but not yet examined. Writing it is cheap
whenever somebody wants to.

*Deliberately unwritten, because the release before it will decide what it
says.* To write it now produces fiction that later reads as a decision. This is
the more common case for anything two releases out. It is the reason journey
documents are drafted a release at a time rather than all at once.

**Promoting a sketch is part of the release boundary.** When a release becomes
current, its sketches are written into documents *before* the first of them is
built. A draft of them together surfaces the ordering, the shared rules and the
questions that belong to somebody else.

**Numbers are permanent through all of this.** A journey deferred to a later
release keeps its number and its document. The suffix rule
([`journeys/README.md`](journeys/README.md#numbering)) exists so that no
rearrangement ever renumbers anything.

**Every release ends with the clean-up and the layer pass.** They are units of
work, not journeys, so they take the last two rows of the release without
numbers. The
reasoning is
[`dev-process.md`](dev-process.md#a-release-ends-with-a-clean-up-and-a-layer-pass).

### Release 1 — *(what it makes possible)*

*All documents. State is `done` · `next` · blank.*

| # | Journey | Actor | State |
|---|---|---|---|
| J1 | | | |
| J2 | | | |
| — | **Clean-up** — the list below | — | |
| — | **Layer pass** — the surfaces between layers | — | |

*Link each row to its document as it is written. Left unlinked until then, so the
link checker passes on an empty project.*

#### Clean-up list

*Work too small to deserve a journey and belonging to no other one, routed here
from handoff residue. One line each, naming the journey it came from. Emptied by
the clean-up. Anything that turns out to be journey-sized becomes a row above
instead.*

### Release 2 — *(what it makes possible)*

*A mix. Linked rows have documents. The rest are sketches with a reason.*

| # | Journey | Actor | Form |
|---|---|---|---|
| | | | sketch — *waiting on Release 1's decision about …* |
| | | | sketch — *identified, not yet examined* |

*Notes on ordering go here as prose, not as a column. Say why a journey sits
where it does when the number suggests otherwise, and what it waits on.*

## Definition of done

The `ship` task green, plus whatever the project's dials add — see
[`../CLAUDE.md`](../CLAUDE.md) for the settings and
[ADR 0002](adr/0002-tooling-roles.md) for what the gate covers.

The eight-step loop is in
[`../CLAUDE.md`](../CLAUDE.md#4-the-journey-loop--eight-steps-every-journey) and
the reasoning is [`dev-process.md`](dev-process.md). Neither is repeated here.

## Open items, not blocking

*The most valuable section in this document, and the one that decays fastest
without discipline.*

**Every entry carries three things:** what it is, when and where it was found,
and **the event that would change the answer**. An item without the third is a
note nobody re-reads. Worse, the next simplification pass raises it again from
scratch, without the reason it was declined.

**Deferrals belong here as much as findings.** Step 6 produces fixes applied and
findings skipped, and only the first lands in a commit. A skipped finding
recorded nowhere committed is one that gets re-argued.

*Format:*

> - **A one-line statement of the thing** — *found in J*N*, date. Skipped with a
>   reason.* What it is, in a paragraph. Why it was not done. **What would change
>   the answer:** the concrete event.

## Verification

*What gets tested, at which layer, and why that layer is the one that can answer
it. Grows as the project finds out what its own correctness risks are.*

*The general rule: a test earns its place by naming a failure it would catch that
nothing else would. A layer earns its place by answering a question the layers
either side of it cannot.*

## Structural changes

*Additive, each introduced by the journey that needs it. Delete this section if
nothing here migrates or has a schema.*
