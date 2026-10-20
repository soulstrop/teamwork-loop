# Experiments on the process

Proactive investigations into how the work is done — the deliberate half of the
[process loop](dev-process.md#8-the-process-loop), where residue is the half that
arrives unbidden.

**This is a menu, not a backlog. Nothing here is owed.** An experiment costs
attention, which is the scarcest thing in a small project, and the usual correct
answer to any entry is *not now*. To decline one is an outcome. So is to delete
one that stopped being interesting. Nothing in the gate or the journey loop
depends on any of this.

Cost is stated first for that reason. **Rides along** means the work happens
anyway, and the only cost is a look afterwards.

| # | Question it answers | Cost | State |
|---|---|---|---|
| [E1](#e1--can-a-cold-session-build-a-journey-from-the-repository-alone) | Does the repository hold enough context to work from cold? | one session | available |
| [E2](#e2--the-navigation-trace-on-a-journey-that-opens-new-ground) | Which documents actually get read, and when? | rides along | available |
| [E3](#e3--does-the-residue-escape-hatch-ever-fire) | Are the routing categories complete, or is nobody looking? | one line per journey | available |
| [E4](#e4--capturing-self-correction) | Does the process help recover from wrong turns? | needs an instrument | blocked |
| [E5](#e5--a-unit-of-work-that-is-mostly-not-a-screen) | Does "the failing E2E is the definition of done" survive work with no interface? | rides along | available |

## Three notes on running one

**Write predictions before the run, and say where they were kept.** Predictions
written afterwards are a description of what happened.

**For anything testing the repository itself, the predictions cannot live in the
repository.** The repo is the apparatus, and a cold session that can read its own
grading rubric is not being tested. Hold them outside — a conversation, a file
elsewhere — and reproduce them here afterwards, noting where they were kept. This
applies only to cold-start experiments. An observational one has nothing to
contaminate.

**A non-result is a result, and usually about the instrument.** Maybe a question
cannot be measured with what you have. That finding constrains every experiment
after it, and is worth more than the answer you failed to get.

---

## E1 — Can a cold session build a journey from the repository alone?

**Answers:** the central claim of
[`dev-process.md` §6](dev-process.md#6-why-it-is-shaped-for-a-collaborator-with-no-memory).
The claim is that the repository holds enough context for a cold collaborator.
It can build the next unit without asking anything already settled.

**Cost:** one session, plus the discipline of not helping.

**Protocol.** A session with no context, no briefing and no handoff is given
`start J<N>` and nothing else. Predictions are written beforehand, outside the
repository. They cover what should work, and where friction is expected. They
also cover what would count as a failure of the *process* rather than of the
session.

**Failure is defined as** needing to ask a question whose answer was already
settled in the repository. A question the documents deliberately deferred to this
journey shows the system works, and is not a failure. That is why to pre-register
those in the journey document matters.

**Do not answer anything the repository already answers.** Record the question
and point at the document, so a leak is measured rather than patched mid-run.

## E2 — The navigation trace on a journey that opens new ground

**Answers:** which documents earn their length, and which do no orientation work
at all.

**Cost:** rides along. One transcript extraction afterwards.

**Why new ground.** A journey extending an area two adjacent modules already made
legible tells you little — the code was enough. A journey opening something
genuinely new is the case that separates *this document is too long* from *this
journey did not need it*.

**Protocol:** after the journey, extract the read sequence from the transcript in
order. Note at what point each document first appears. Note whether the read
comes before or after the work it relates to. A document first read *to update
it* is maintained rather than consulted. That is a different job from the one it
probably claims.

## E3 — Does the residue escape hatch ever fire?

**Answers:** whether the routing categories are complete, or whether nobody is
checking.

**Cost:** one line per journey, at step 8.

**Why it needs recording at all.** The residue loop says that a leftover fitting
no category is a signal to stop and understand it rather than file it somewhere
close enough. Silence is ambiguous: complete categories and an unread instruction
look identical.

**Protocol:** at step 8, answer explicitly — *did anything fit no routing
category?* — and record yes or no here, with the residue if yes. Three or four
consecutive noes is itself the answer.

## E4 — Capturing self-correction

**Answers:** whether the process helps recover from wrong turns, which is most of
what a process is for.

**Cost:** needs an instrument. **Blocked** until there is one.

**The problem.** Transcripts hold tool calls, prose and results, and essentially
no reasoning. Mining a log afterwards cannot work: the data is not there, so the
absence of visible self-correction is evidence of nothing in either direction.

**Options, none tried.** Ask the session to narrate reversals as they happen,
which changes the behaviour being measured. Or detect them structurally. Look for an edit
reverted within a few calls, a file written then rewritten, or a step marked
done then reopened. This is weaker, but does not perturb the run.

## E5 — A unit of work that is mostly not a screen

**Answers:** whether "the failing E2E is the definition of done" survives work
that has no interface — a batch process, an export, a migration.

**Cost:** rides along with the first such journey.

**Why.** Every journey whose done is defined by an accessible-name assertion ends
in something a person looks at. The definition may need restating for work that
does not. It is better to know that at the first one than to find out three
journeys later that the loop quietly stopped applying.

**Protocol:** no instrumentation. At step 2, note whether the E2E was natural,
forced, or replaced by something else — and if replaced, by what.
