# History

**Generated. Do not edit.** Rebuilt from `git log` by the `history` task.

Anything typed into this file is overwritten on the next run. That is the
correct direction. The log is authoritative, and this is a render of it.

## Why a generated document is allowed here

The rule of the set is that **history is `git log`**. No committed document
records what used to be true. A maintained history drifts from the thing it
describes, and nothing reports the divergence.

A *generated* narrative is exempt for exactly that reason. It cannot drift,
because it is not maintained. It is a rendering of the source of truth in a form
somebody can read end to end, which the log is not.

The same exemption covers any other generated output the project adds — a
document bundle, an export, an extracted list of lessons.

## What the task should produce

*Adjust to what the project actually wants. This shape proved useful:*

- **Releases and journeys, in order**, each with what it made possible rather
  than a list of commits. A reader wants the narrative, not the log they already
  have.
- **The `Lesson:` trailers**, extracted. Captured at the moment of insight by
  whoever hit the thing, and worth reading together. A lesson that appears twice
  in different words is a rule that was never written. That is the signal the
  [process loop](dev-process.md#8-the-process-loop) runs on.
- **Dates and shas**, so any entry can be taken back to the diff.

Two things to get right in the task itself:

**A trailer only parses in the last paragraph of the message**, and only on lines
that are `Key: value` or a whitespace-indented continuation of one. A `Lesson:`
after a blank line is not a trailer. Nor is one whose wrapped second line starts
at column 0, from that line on. Both fail silently, and the extraction simply
does not list them. Whatever writes commits should be checked against this once.

**Never rewrite history to add a trailer.** The trailer is a capture aid. The
record is the ADR, the design note or the plan. A missed one is a lesson to route
by hand, not a reason to rewrite a commit that may already be deployed.

---

*(Generated content starts below. Nothing above this line survives a rebuild —
move it into the task's own header if it should.)*
