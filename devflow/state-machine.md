# DevFlow State Machine

This document renders the implicit hierarchical state machine described across the
framework documentation and implemented in the repository tooling. It is a
reference model derived from what exists on `main`:

- **DevFlow & lifecycle:** [`README.md`](README.md),
  [`GLOSSARY.md`](GLOSSARY.md),
  [`../template/CLAUDE.md`](../template/CLAUDE.md),
  [`../template/docs/dev-process.md`](../template/docs/dev-process.md),
  [`../template/docs/roadmap.md`](../template/docs/roadmap.md)
- **Sub-artifact lifecycles & skills:**
  [`../template/docs/journeys/README.md`](../template/docs/journeys/README.md),
  [`../template/docs/handoff/README.md`](../template/docs/handoff/README.md),
  [`../template/docs/adr/README.md`](../template/docs/adr/README.md),
  [`../template/docs/inbox/README.md`](../template/docs/inbox/README.md),
  [`../template/.claude/skills/handoff/SKILL.md`](../template/.claude/skills/handoff/SKILL.md),
  [`../template/.claude/skills/step-8/SKILL.md`](../template/.claude/skills/step-8/SKILL.md)
- **Tooling & gates:**
  [`../boot/src/teamwork_init/app.py`](../boot/src/teamwork_init/app.py),
  [`../boot/src/teamwork_init/plan.py`](../boot/src/teamwork_init/plan.py),
  [`../boot/src/teamwork_init/cli.py`](../boot/src/teamwork_init/cli.py),
  [`../boot/src/teamwork_init/verify.py`](../boot/src/teamwork_init/verify.py),
  [`../boot/mise.toml`](../boot/mise.toml),
  [`../mise.toml`](../mise.toml),
  [`../.githooks/pre-commit`](../.githooks/pre-commit), and
  `.github/workflows/` (`ship.yml`, `security.yml`, `cla.yml`, `cla-trigger.yml`)

## Feedback loops and session modes

Four nested loops run at widening scope, with two distinct session modes
([`../template/docs/README.md`](../template/docs/README.md#two-ways-in)):

| Loop | Scope | Triggered by | Session mode |
|---|---|---|---|
| **Inner loop** | Code (domain → storage → service → interface) | A red test | Implementation (micro) |
| **Journey loop** | Plan and architecture, at Step 8 | A journey finishing | Implementation → fold into plan |
| **Release loop** | Next release plan, after Clean-up and Layer pass | Last journey of a release landing | Planning & release-end units |
| **Process loop** | `CLAUDE.md`, `dev-process.md`, tasks, `experiments.md` | Friction twice, or uncategorised residue | Process (no fixed cadence) |

---

## 1. Macro Development Lifecycle

The top-level devflow moves from Step 0 initialisation through release
boundaries, per-journey eight-step execution, and release-end consolidation.
Two cross-cutting transitions — the **Process loop** and **Kind promotion** —
can fire from anywhere in the lifecycle.

```mermaid
stateDiagram-v2
    [*] --> Step0

    state "Step 0 — Initialisation" as Step0 {
        state "Scaffold template (teamwork-init or cp -r)" as Step0_Scaffold
        state "Draft R1 journeys, roadmap, README, bar" as Step0_Plan
        [*] --> Step0_Scaffold
        Step0_Scaffold --> Step0_Plan : ADR 0001, ADR 0002, CLAUDE.md written
    }

    Step0 --> ReleaseBoundary : Release 1 journeys drafted

    state "Release Boundary (Planning mode)" as ReleaseBoundary
    ReleaseBoundary --> JourneyLoop : next journey selected

    state "Journey Loop (Implementation mode)" as JourneyLoop {
        state "Cold Start Orientation" as ColdStart
        state "1. Write journey doc" as Step1_JourneyDoc
        state "2. Write failing E2E & commit red" as Step2_RedE2E
        state "3. Inner TDD (domain -> storage -> service -> UI)" as Step3_InnerTDD
        state "4. Accessibility assertions in E2E" as Step4_A11y
        state "5. Gate (ship), commit, deploy" as Step5_GateCommitDeploy
        state "6. Simplification pass & redeploy" as Step6_SimplifyRedeploy
        state "7. Update architecture & write ADRs" as Step7_ArchAndADRs
        state "8. Fold into plan & close handoff" as Step8_FoldIntoPlan
        state "Paused (handoff committed)" as Paused_Handoff

        [*] --> ColdStart
        ColdStart --> Step1_JourneyDoc : no handoff present
        ColdStart --> Paused_Handoff : handoff exists — resume active step
        Paused_Handoff --> Step3_InnerTDD : resume mid-journey

        Step1_JourneyDoc --> Step2_RedE2E : actor, steps, edge cases written
        Step2_RedE2E --> Step2_RedE2E : guard fail — N errors, 0 tests
        Step2_RedE2E --> Step3_InnerTDD : red E2E committed in own commit
        Step3_InnerTDD --> Step3_InnerTDD : red test — run check (hk)
        Step3_InnerTDD --> Step4_A11y : E2E green (functional)
        Step4_A11y --> Step5_GateCommitDeploy : role/name assertions green (or dial off)
        Step5_GateCommitDeploy --> Step6_SimplifyRedeploy : ship green, committed, deployed
        Step6_SimplifyRedeploy --> Step7_ArchAndADRs : ship green, committed, redeployed
        Step7_ArchAndADRs --> Step8_FoldIntoPlan : arch current, ADRs recorded
        Step8_FoldIntoPlan --> [*] : handoff deleted, ship green, committed

        Step3_InnerTDD --> Paused_Handoff : session paused (handoff skill)
        Step4_A11y --> Paused_Handoff : session paused (handoff skill)
        Step6_SimplifyRedeploy --> Paused_Handoff : session paused (handoff skill)
    }

    JourneyLoop --> JourneyLoop : more journeys in release
    JourneyLoop --> ReleaseEnd : last journey in release landed (dial on)
    JourneyLoop --> ReleaseBoundary : last journey landed (spike — skip release end)

    state "Release End (non-journey units)" as ReleaseEnd {
        state "Clean-up unit (roadmap clean-up list)" as CleanupUnit
        state "Clean-up Step 8" as Cleanup_Step8
        state "Layer pass (seams by layer)" as LayerPass
        state "Layer pass Step 8" as LayerPass_Step8

        [*] --> CleanupUnit
        CleanupUnit --> Cleanup_Step8 : list emptied, existing E2Es green
        Cleanup_Step8 --> LayerPass : plan rewritten, committed
        LayerPass --> LayerPass_Step8 : seams simplified, existing E2Es green
        LayerPass_Step8 --> [*] : release complete
    }

    ReleaseEnd --> ReleaseBoundary : next release exists
    ReleaseEnd --> [*] : no further release planned

    state "Process Loop (cross-cutting)" as ProcessLoop
    JourneyLoop --> ProcessLoop : friction twice or uncategorised residue
    ReleaseEnd --> ProcessLoop : release-scale process finding
    ProcessLoop --> JourneyLoop : CLAUDE.md, dev-process, or tasks updated

    state "Kind Promotion (ADR 0001 escalation)" as KindPromotion
    ReleaseBoundary --> KindPromotion : escalation trigger fires
    JourneyLoop --> KindPromotion : escalation trigger fires
    KindPromotion --> ReleaseBoundary : ADR 0001 reopened, dials reset, debt queued
```

### Macro state descriptions

| State | Session mode | Entry condition | Key artifacts | Guards & exit triggers | Dial modulation |
|---|---|---|---|---|---|
| **`Step0_Scaffold`** | Init | Fresh repo or empty target dir | `CLAUDE.md`, `README.md`, `ADR 0001`, `ADR 0002`, optional storage/design ADRs | See [Section 2](#2-step-0-tooling-state-machine-devflow-boot) for DevFlow Boot & pipeline guards | Sets `ADR 0001` kind and initial dials |
| **`Step0_Plan`** | Planning | Template rendered into repo | `docs/journeys/J*.md`, `docs/roadmap.md`, `README.md`, `**The bar:**` | All Release 1 journey docs drafted before building any | Always required (not automated by DevFlow Boot) |
| **`ReleaseBoundary`** | Planning | Start of Release 2+, or after Release End | `docs/roadmap.md`, `docs/journeys/`, `docs/inbox/` | Promote sketches to journey docs; sweep `docs/inbox/`; check `ADR 0001` escalation triggers | `Documents beyond roadmap + journeys` |
| **`ColdStart`** | Implementation | `start J<N>` or resuming session | Reads in order: `roadmap.md` → `handoff/` → journey doc → previous journey E2E → source | Branches to `Paused_Handoff` if a handoff file exists; otherwise starts `Step1_JourneyDoc` | Context budget excludes other journeys, inbox, experiments |
| **`Step1_JourneyDoc`** | Implementation | No handoff; new journey | `docs/journeys/JN-name.md` (from `TEMPLATE.md`) | Actor, precondition, steps, outcome, edge cases defined; cites rules rather than restating | Always on |
| **`Step2_RedE2E`** | Implementation | Journey doc complete | Failing E2E test file, red commit | **Guard:** `N errors, 0 tests` is a failure, not red. Must be committed red in its own commit | `E2E first, committed red` (`one, maybe` for spike; `yes` otherwise) |
| **`Step3_InnerTDD`** | Implementation | Red E2E committed | Domain, storage, service, interface code; `check` task (`hk` linters/formatters + fast tests) | Crosses every layer for one journey; builds shared modules minimally | `Real dependencies in tests` |
| **`Step4_A11y`** | Implementation | Functional E2E green | Role/accessible-name assertions inside the same E2E | No CSS or internal-structure selectors | `Accessibility asserted in the E2E` (`no` for spike/learning; `yes` for on spec/production) |
| **`Step5_GateCommitDeploy`** | Implementation | E2E + a11y green | `ship` gate output, commit, deployed running system | Commit **before** deploy; out-of-band artifacts (reports, docs bundles) exempt | `Deploy inside the loop` (`no` / `no` / `per release` / `every journey`) |
| **`Step6_SimplifyRedeploy`** | Implementation | Step 5 committed & deployed | Cleanup commit, redeploy; skipped findings noted for Step 8 | Fixes applied land in commit; skipped findings carry *what would change the answer* | `Simplification pass` (`skip` for spike; `yes` otherwise) |
| **`Step7_ArchAndADRs`** | Implementation | Step 6 complete | `docs/architecture.md`, new ADRs in `docs/adr/` | Significant decisions record Problem, Options, Decision, *Reconsider this if* | `ADRs written` (`only what you would re-argue` for spike; `yes` otherwise) |
| **`Step8_FoldIntoPlan`** | Implementation → Plan | Step 7 complete | Rewritten `roadmap.md`, remaining journeys, `architecture.md`, `experiments.md` (E3), deleted handoff | Must answer 4 questions (`step-8` skill), route via §6, rewrite (not append), empty & delete handoff, run `ship`, commit | `Step 8` (`light` for spike; `yes` otherwise — **never off**) |
| **`Paused_Handoff`** | Implementation | Pause mid-journey | Committed file in `docs/handoff/` | Rewritten in place (not appended); DoD table reflects actual test run; ends with single *Next* sentence | Committed, not ignored |
| **`CleanupUnit` + `Cleanup_Step8`** | Release end | Last journey landed | Emptied clean-up list in `docs/roadmap.md` | No new E2E; existing E2Es stay green; journey-sized item promoted to a journey row instead | `Clean-up and layer pass at release end` (`skip` for spike; `yes` otherwise) |
| **`LayerPass` + `LayerPass_Step8`** | Release end | Clean-up Step 8 committed | Simplified layer seams across domain/storage/service/interface | No new E2E; existing E2Es stay green, unchanged; ends with Step 8 at release scale | `Clean-up and layer pass at release end` (`skip` for spike; `yes` otherwise) |
| **`ProcessLoop`** | Process | Friction happened twice, or uncategorised residue | `CLAUDE.md`, `docs/dev-process.md`, task definitions, `docs/experiments.md`, `Lesson:` trailers | Uncategorised residue stops the loop and is raised with the user before deletion | Always available |
| **`KindPromotion`** | Planning | An `ADR 0001` escalation trigger fires | Reopened `ADR 0001`, updated `CLAUDE.md` dials, debt added to `roadmap.md` open items | Old shortcuts must be listed explicitly with why they were taken and what they cost now | Transitions project to a higher-rigour column |

---

## 2. Step 0 Tooling State Machine (DevFlow Boot)

[`../boot/src/teamwork_init/app.py`](../boot/src/teamwork_init/app.py) and
[`../boot/src/teamwork_init/plan.py`](../boot/src/teamwork_init/plan.py)
implement `Step0_Scaffold` as a deterministic DevFlow Boot TUI (`WizardApp`) over one
headless function (`create`). Pressing `Escape` saves quietly (`quiet=True`) and
moves back one step; `Ctrl+Q` exits the app.

```mermaid
stateDiagram-v2
    [*] --> NameStep

    state "1. NameStep" as NameStep
    state "2. KindStep" as KindStep
    state "3. ToolingStep" as ToolingStep
    state "4. StorageStep" as StorageStep
    state "5. DesignStep" as DesignStep
    state "6. DocsStep" as DocsStep
    state "7. ConfirmStep" as ConfirmStep
    state "DoneScreen" as DoneScreen

    NameStep --> NameStep : Invalid — blank name, blank dest, or check_destination refusal
    NameStep --> KindStep : valid name & empty non-framework dest
    KindStep --> NameStep : Escape / Back
    KindStep --> ToolingStep : Next (sets Kind & optional bar)
    ToolingStep --> KindStep : Escape / Back
    ToolingStep --> ToolingStep : Invalid — blank task_runner
    ToolingStep --> StorageStep : Next (5 roles, language, secrets, reason)
    StorageStep --> ToolingStep : Escape / Back
    StorageStep --> DesignStep : Next (rung or UNDECIDED, exit condition)
    DesignStep --> StorageStep : Escape / Back
    DesignStep --> DocsStep : Next (default_conditional_docs if unset)
    DocsStep --> DesignStep : Escape / Back
    DocsStep --> ConfirmStep : Next (selected conditional docs)
    ConfirmStep --> DocsStep : Escape / Back
    ConfirmStep --> ConfirmStep : InitError during create()
    ConfirmStep --> CreatePipeline : Create (ctrl+n or button)

    state "plan.create() Pipeline" as CreatePipeline {
        state "copytree template/" as CopyTemplate
        state "anchors.apply() from anchors.toml" as ApplyAnchors
        state "prune() conditional docs & links" as PruneConditionalDocs
        state "write_extra_adrs() & index" as WriteExtraADRs
        state "git init, add -A, commit" as GitInitCommit

        [*] --> CopyTemplate
        CopyTemplate --> ApplyAnchors
        ApplyAnchors --> PruneConditionalDocs
        PruneConditionalDocs --> WriteExtraADRs
        WriteExtraADRs --> GitInitCommit : answers.git_init == true
        WriteExtraADRs --> [*] : answers.git_init == false
        GitInitCommit --> [*] : _REPOSITORY_ENV stripped
    }

    CreatePipeline --> DoneScreen : Result returned
    DoneScreen --> [*] : Done / q
```

### DevFlow Boot steps, guards, and pipeline details

| Step / Phase | Inputs & defaults | Live behaviour & guards | Output produced |
|---|---|---|---|
| **1. `NameStep`** | `name`, `description` (optional), `destination` | `destination` follows `cwd / slugify(name)` until edited directly (`destination_touched` latch, re-checked on `on_mount`). Refuses blank `name`, blank `destination`, framework root, path inside framework, non-directory, or non-empty directory (`check_destination`). | Title & intro for `README.md`; target directory |
| **2. `KindStep`** | `kind` (`SPIKE`, `LEARNING`, `ON_SPEC`, `PRODUCTION`), `bar` (optional) | Live preview renders the matching dial column from `template/docs/dev-process.md` via `catalogue.dial_column()`. | `CLAUDE.md` `**Kind:**`/`**The bar:**`, `ADR 0001` set to `decided` |
| **3. `ToolingStep`** | `task_runner` (`mise`), `toolchain_manager` (`mise`), `environment_manager` (`mise`), `dependency_manager` (`uv`), `lint_and_hooks` (`hk`), `language` (`Python`), `secrets` (`fnox`), `departure_reason` | Prefilled from `HOUSE_PRIOR` (mechanically verified against `devflow/defaults/toolchain.md`). Live preview shows `invocation(runner, "ship")`. Refuses blank `task_runner`. | Five tool rows & four task invocations in `CLAUDE.md`; `ADR 0002` (notes `devflow/references/hk-builtins.md` when `hk` is chosen) |
| **4. `StorageStep`** | `rung` (`UNDECIDED` or ladder `0–4`), `rung_exit` (optional) | Labels parsed from `devflow/defaults/storage.md` ladder. | Extra ADR if decided; nothing written if `UNDECIDED` |
| **5. `DesignStep`** | `design_system` (`UNDECIDED`, `HOUSE`, `CLIENT`, `NONE`), `design_note` (optional) | — | Extra ADR for `HOUSE` or `CLIENT`; nothing written for `UNDECIDED` or `NONE` |
| **6. `DocsStep`** | `conditional_docs` checkboxes | Entering `step == 5` populates `default_conditional_docs()` when `conditional_docs` is still empty: production adds deployment/observability/diagnostics; on-spec adds demo; persisting rung (`>= 2`) adds backups (and security for on-spec/production); active secrets tool adds security. | Passed to `prune()` |
| **7. `ConfirmStep`** | `git_init` (`True`) | Displays `summarise()` preview (roles, gate invocation, kept/deleted docs, missing departure reason warning). Catches `InitError` and stays on screen. | Calls `plan.create()` |
| **`CreatePipeline`** | `Answers` + `Catalogue` | Copies `template/` wholesale → applies `anchors.toml` renderers (blank optional fields leave template placeholders intact) → prunes unselected conditional docs, unlinks surviving references, and drops 5-way comparison (<2 surviving) and retention paragraph (when `diagnostics.md` deleted) → writes/indexes storage & design ADRs → runs `git init`/`add`/`commit` with `_REPOSITORY_ENV` stripped so a calling hook's repo cannot leak in. | `Result` with `files_written`, `adrs`, `pruned`, `missing_anchors`, `git` status |
| **`DoneScreen`** | — | Lists created ADRs, pruned/unlinked counts, any unresolved anchors, and remaining manual Step 0 work (`docs/journeys/`, `docs/roadmap.md`, `README.md`, optional bar). | Exits app |

---

## 3. Handoff & Residue Loop Sub-Machine

The handoff file in `docs/handoff/` is a committed burn-down register for the
journey in flight ([`../template/docs/handoff/README.md`](../template/docs/handoff/README.md),
[`../template/CLAUDE.md`](../template/CLAUDE.md#7-the-handoff-and-the-residue-loop),
[`../template/.claude/skills/handoff/SKILL.md`](../template/.claude/skills/handoff/SKILL.md)).
Every time it is touched, the residue loop runs until no signals remain. **The
deletion is the receipt**, and handling one signal may surface another (*the loop
lengthens before it shortens*).

```mermaid
stateDiagram-v2
    [*] --> Absent

    state "Absent (no handoff file)" as Absent
    state "Active (rewritten in place, committed)" as Active
    state "Residue Check" as ResidueCheck
    state "Classify Signal" as ClassifySignal
    state "Route by CLAUDE.md §6 cascade (1-7)" as RouteByCascade
    state "Append to roadmap clean-up list" as AppendCleanupList
    state "Add refusing task / check" as AddRefusingTask
    state "STOP — Log E3 & raise with user" as ProcessFinding_Stop
    state "Delete Signal Line (receipt)" as DeleteLine
    state "Deleted (committed with Step 8)" as Deleted

    Absent --> Active : journey starts or pauses mid-journey
    Active --> ResidueCheck : handoff touched or Step 8 reached

    ResidueCheck --> ClassifySignal : signal remains
    ClassifySignal --> RouteByCascade : Knowledge
    ClassifySignal --> AppendCleanupList : Small work (names journey)
    ClassifySignal --> AddRefusingTask : Checkable state
    ClassifySignal --> ProcessFinding_Stop : Fits no category

    RouteByCascade --> DeleteLine : routed to first matching home
    AppendCleanupList --> DeleteLine : listed in roadmap.md
    AddRefusingTask --> DeleteLine : check refuses bad state
    ProcessFinding_Stop --> DeleteLine : logged in experiments.md E3 & discussed

    DeleteLine --> ResidueCheck : repeat (may uncover new signal)

    ResidueCheck --> Active : no signals remain, journey still in flight
    ResidueCheck --> Deleted : no signals remain, at Step 8 (file empty)
    Deleted --> Absent : committed with Step 8
```

### The §6 ordered routing cascade

When a signal is classified as **Knowledge** (or when Step 8 answers its four
questions), test each destination in order and take the **first** that fits
([`../template/CLAUDE.md`](../template/CLAUDE.md#6-where-a-thing-goes--ask-in-this-order)):

1. **Architecturally significant** (expensive to reverse, constrains later choices) → an **ADR** in `docs/adr/`, including *Reconsider this if*
2. **Rule worth having in hand before writing similar code** → `docs/design-notes.md`
3. **A word, or a rejected name** → `docs/glossary.md`
4. **Changes what is left to build** (or work too small for a journey) → rewrite `docs/roadmap.md` (or append to the current release's clean-up list)
5. **Must change how the next change is made** → `CLAUDE.md`
6. **Belongs to business/domain knowledge** → `docs/stakeholder-questions.md`
7. **Fits none, not ready to discard** → `docs/inbox/` (dated, one-line summary, subject to sweep expiry)

---

## 4. Supporting Artifact & Repository Gate Lifecycles

### 4.1 Journey Inventory & Document Lifecycle

Derived from [`../template/docs/journeys/README.md`](../template/docs/journeys/README.md)
and [`../template/docs/roadmap.md`](../template/docs/roadmap.md#journey-inventory).
Numbers (`J1`, `J2`, …) are permanent and never renumbered.

```mermaid
stateDiagram-v2
    [*] --> Sketch_Waiting : later release, blocked by earlier decisions
    [*] --> Sketch_Unexamined : identified, not yet examined
    [*] --> Document_Blank : drafted in Step 0 (Release 1)

    state "Sketch (waiting on prior release)" as Sketch_Waiting
    state "Sketch (unexamined)" as Sketch_Unexamined
    state "Document (state blank)" as Document_Blank
    state "Document (state next)" as Next
    state "In Flight (handoff active)" as InFlight
    state "Done (state done)" as Done
    state "Deferred (keeps doc & number)" as Deferred

    Sketch_Waiting --> Document_Blank : release boundary promotion
    Sketch_Unexamined --> Document_Blank : release boundary promotion
    Document_Blank --> Next : scheduled next in roadmap
    Next --> InFlight : ColdStart begins journey
    InFlight --> Done : Step 8 complete & committed
    InFlight --> Deferred : pushed to later release
    Next --> Deferred : pushed to later release
    Deferred --> Next : pulled back into active release
    InFlight --> Document_Blank : sibling needed — spawn suffix (JNb)
    Done --> [*]
```

| State | Home | Rule |
|---|---|---|
| **`Sketch_Waiting` / `Sketch_Unexamined`** | Row in `docs/roadmap.md` only | Deliberately not written as a full file to avoid fiction reading as decision |
| **`Document_Blank`** | `docs/journeys/JN-name.md` + roadmap row | All journeys in the current release are drafted before building any |
| **`Next`** | Roadmap row marked `next` | Target of next implementation session |
| **`InFlight`** | Journey doc + active `docs/handoff/` | Single unit crossing domain, storage, service, and interface |
| **`Deferred`** | Keeps `docs/journeys/JN-name.md` & number | Never reverts to a sketch; what was learned drafting it remains valid |
| **`Done`** | Roadmap row marked `done` | E2E stands as contract; revised by later journeys' Step 8 when contradicted |
| **Sibling suffix (`JNb`)** | New file `docs/journeys/JNb-name.md` | Used when a journey needs a sibling without renumbering later journeys |

### 4.2 ADR Lifecycle

Derived directly from [`../template/docs/adr/README.md`](../template/docs/adr/README.md#lifecycle).

```mermaid
stateDiagram-v2
    [*] --> proposed
    proposed --> decided : Step 0 DevFlow Boot or decision agreed
    decided --> reopened : Reconsider-this-if condition fires
    reopened --> decided : original decision survives (Reconsideration kept)
    decided --> superseded : new ADR added with Supersedes link
    reopened --> superseded : new ADR replaces it
    superseded --> [*]
```

| Status | Transition rule |
|---|---|
| **`proposed`** | Written up, not settled; options may still change (default in `template/docs/adr/0001` & `0002`) |
| **`decided`** | In force; codebase reflects this (`teamwork-init` sets `0001`, `0002`, and extra ADRs to `decided`) |
| **`reopened`** | Keeps the same number; appends dated *Reconsideration*; still in force until resolved |
| **`superseded`** | Replaced by a new ADR linking back via `Supersedes:`; original reasoning stays intact as history |

### 4.3 Inbox Entry Lifecycle

Derived from [`../template/docs/inbox/README.md`](../template/docs/inbox/README.md).

```mermaid
stateDiagram-v2
    [*] --> Added_Dated : unrouted idea added with date & 1-line summary
    Added_Dated --> Sweep_1 : release boundary sweep 1
    Sweep_1 --> Routed : routable now
    Sweep_1 --> Deleted : no longer relevant
    Sweep_1 --> Sweep_2 : still unroutable

    Sweep_2 --> Routed : routable now
    Sweep_2 --> Deleted : no longer relevant
    Sweep_2 --> Sweep_3 : still unroutable

    Sweep_3 --> Routed : routable now
    Sweep_3 --> Deleted : honest deletion
    Sweep_3 --> ProcessFinding : survived 3 sweeps — missing category?
    ProcessFinding --> [*] : escalated to process loop
    Routed --> [*] : file & index row deleted together
    Deleted --> [*] : file & index row deleted together
```

| Event | Rule |
|---|---|
| **Entry added** | Dated and given a one-line summary in `docs/inbox/README.md` |
| **Sweep 1–2** | Checked at each release boundary; almost all resolve to ADR, design note, roadmap open item, stakeholder question, or deletion |
| **Sweep 3** | Signals either a missing routing category (process finding) or uninteresting material (delete) — never ignored into a fourth sweep |

### 4.4 Framework Repository Verification & Merge Gate

This is the concrete state machine enforcing changes inside **this** repository
(`teamwork-loop`), implemented across [`../boot/mise.toml`](../boot/mise.toml),
[`../mise.toml`](../mise.toml), [`../.githooks/pre-commit`](../.githooks/pre-commit),
and `.github/workflows/` (`ship.yml`, `security.yml`, `cla.yml`, `cla-trigger.yml`),
plus the `main` branch ruleset requiring a pull request and all status checks.

```mermaid
stateDiagram-v2
    [*] --> Editing

    state "Editing on feature branch" as Editing
    state "boot/ mise run check" as LocalCheck
    state "Pre-commit hook (.githooks/pre-commit)" as PreCommit
    state "Pull Request against main" as PullRequest
    state "Merged to main" as MergedToMain
    state "Tagged release (vX.Y.Z)" as TaggedRelease

    Editing --> LocalCheck : run check
    LocalCheck --> Editing : ruff, verify, or pytest fails
    LocalCheck --> PreCommit : git commit

    PreCommit --> Editing : gitleaks --staged or check fails
    PreCommit --> PullRequest : commit succeeds & pushed

    PullRequest --> CI_Gates : opened or updated

    state "Required CI Gates (main ruleset)" as CI_Gates {
        state "Ship/ship (check + 16-kind render_every_kind)" as CI_Ship
        state "Security (actionlint, yamllint, zizmor, gitleaks)" as CI_Security
        state "CLA (trigger -> workflow_run / issue_comment)" as CI_CLA
        state "CodeQL (actions & python, high_or_higher)" as CI_CodeQL
        [*] --> CI_Ship
        [*] --> CI_Security
        [*] --> CI_CLA
        [*] --> CI_CodeQL
    }

    CI_Gates --> Editing : any check red or CLA unsigned
    CI_Gates --> MergedToMain : ship, security, cla, CodeQL green
    MergedToMain --> TaggedRelease : process version bumped & tagged
    TaggedRelease --> [*]
```

| Gate / Check | Source | What it refuses |
|---|---|---|
| **`check`** (`boot/`) | [`../boot/mise.toml`](../boot/mise.toml) | `ruff check src tests`, `teamwork-init verify` (anchors, `HOUSE_PRIOR` vs `devflow/defaults/toolchain.md`, dial/ladder/conditional tables, process version, all markdown links & heading anchors), `pytest -q` |
| **Pre-commit hook** | [`../.githooks/pre-commit`](../.githooks/pre-commit) | `gitleaks git --staged --redact --no-banner`, then `check` in `boot/` (enabled via `git config core.hooksPath .githooks`) |
| **`Ship/ship`** | `.github/workflows/ship.yml` | Runs `mise run ship`: `check` plus `python -m tests.render_every_kind` (16 rendered kind × conditional-doc combinations checked for broken links, missed anchors, and unfilled placeholders) |
| **`Security Checks/security`** | `.github/workflows/security.yml`, [`../mise.toml`](../mise.toml) | `actionlint`, `yamllint`, `zizmor --offline`, and `gitleaks git` (full history + staged) |
| **`cla`** | `.github/workflows/cla-trigger.yml`, `.github/workflows/cla.yml` | Checks PR author and every commit author against repo owner/bots (exempt) and `signatures/cla.json` on branch `cla-signatures`. Unlinked commit emails fail until fixed and commented `recheck`; unsigned contributors comment the exact `CLA.md` sentence |
| **`CodeQL`** | Repository ruleset on `main` | Fails on `high_or_higher` security alerts or `errors` threshold |
| **`TaggedRelease`** | [`README.md`](README.md#versions) | Tag `v` + `**Process:**` version in [`../template/CLAUDE.md`](../template/CLAUDE.md) once `ship` is green |

---

## 5. Dial Modulation & Hard Invariants

The project kind recorded in `ADR 0001` modulates specific transitions in the
macro state machine ([`../template/docs/dev-process.md`](../template/docs/dev-process.md#the-dials-and-what-sets-them)).
**Two transitions are never optional**, regardless of project kind:

1. **A named gate** (`ship`), even if it runs a single command.
2. **Step 8**, in some form, so lessons and contradictions are recorded instead of rediscovered.

| Transition / State | Spike / POC | Learning | On spec | Production |
|---|---|---|---|---|
| **`Step2_RedE2E`** (commit red first) | `one, maybe` | `yes` | `yes` | `yes` |
| **`Step3_InnerTDD`** (real deps in tests) | `no` | `yes` | `where constraints matter` | `yes` |
| **`Step4_A11y`** (accessible-name assertions) | `no` | `no` | `yes` | `yes` |
| **`Step5_GateCommitDeploy`** (deploy inside loop) | `no` | `no` | `per release` | `every journey` |
| **`Step6_SimplifyRedeploy`** (simplification pass) | `skip` | `yes` | `yes` | `yes` |
| **`Step7_ArchAndADRs`** (ADRs written) | `only what you would re-argue` | `yes` | `yes` | `yes` |
| **`Step8_FoldIntoPlan`** | `light` | `yes` | `yes` | `yes` |
| **`ReleaseEnd`** (clean-up & layer pass) | `skip` | `yes` | `yes` | `yes` |
| **Config & secrets guard** | `committed defaults fine` | `fine` | `must not leak` | `no defaults, refuses at startup` |
| **Document set beyond roadmap + journeys** | `none` | `glossary, design notes` | `the full set` | `the full set` |

Any dial turned down from its kind's default requires a recorded reason in
`CLAUDE.md` and `ADR 0001`, so deliberate omission never looks like absence.
