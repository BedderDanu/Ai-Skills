---
name: make-plan
description: "Grills the user about a piece of work until every design decision is settled, then creates a planning document. Use when the user invokes /make-plan."
argument-hint: "[plan location] [description of the work to plan]"
disable-model-invocation: true
metadata:
  harness: [codex, claude]
  prefers: "request_user_input or AskUserQuestion tool available"
---

# /make-plan - Grill Until Settled, then Write the Plan

The arguments plus whatever the user said in conversation are the request being planned. If neither the arguments nor the conversation describe the work, ask for a description and stop until you have it. An existing plan at the plan location counts as the description. Treat the first argument as the plan location only if it contains `/` or `\` or ends in `.md`; otherwise it is part of the description.
If the plan location is an existing `OUTLINE` plan, first check that each plan in its `Depends on` has merged: its `<plan-file-stem>.complete.md` is on the default branch, beside the plan or in a `complete/` or `finished/` subfolder. If one has not, say which and stop.

## Hard Rules
1. Write nothing before the user confirms the summary.
2. Write only plan files and their progress logs. Change no other file.
3. Never overwrite a pre-existing unrelated plan.
4. Do not start executing the plan.
5. Do not push or commit the plan files or their progress logs. (execute-plan commits the plans and their logs as the first commit on the plan's branch.)

## Phase 1 - Grill

You will interview the user until you reach a shared understanding. Map the work as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask *now* without guessing at answers you haven't heard yet. Ask the whole frontier in one round with the `AskUserQuestion` or `request_user_input` tool (use whichever tool is available, within its own limits; skip fields it doesn't support). A frontier larger than 4 questions is split across consecutive calls; that's fine, since frontier questions are independent. For each question:
 - Keep `question` short and self-contained (name the subsystem or file it concerns).
 - Give 2–4 options; put your recommendation first with `(Recommended)` and its rationale in the `description`.
 - Cumulative scope (`a`, `a+b`, `a+b+c`) is single-select with one option per tier; independent components use `multiSelect: true`.
 - Put longer detail (API sketches, file paths, code) in an option's `preview`, not the question.
 - If a decision has more than 4 options, split it into two questions across rounds.
 - When an answer can't be given as a choice among 2–4 options, or neither tool is available, ask in this prose-format:

❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>
➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>
➡️ <your recommended answer>

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a *later* round, not this one. Ask the tool questions first; put the round's prose-format questions in your message after the dialogs return.

Read the information from the repo to get answers to questions before going back to the user: `AGENTS.md`, the guide/plan docs it names for any subsystem the work touches, and the actual code, so questions are grounded in real file paths and API names. Never ask the user anything you could look up yourself; ask only genuine **decisions** - scope boundaries, trade-offs, acceptance criteria, ordering constraints. You may use T3 Code delegates or subagents to search the repository. Suggested model for a search delegate: the latest Sonnet- or Terra-tier model.

The grilling is done when the frontier is empty: every branch settled, or deferred by the user with who decides and when. Confirm the shared understanding with the user before writing anything: Provide a plan summary and ask for confirmation. The summary lists every assumption that will stand in for a question you did not ask. Include the stage count and then report where the work could be cut into two plans (or more) that each merge on their own, or report `no clean cut` if it can't.

## Phase 2 - Write the Plan

Write the plan to `<plan location>/<plan-file-stem>.md`. If a plan location wasn't provided the default plan file location will either be defined in the project's AGENTS.md or defaulted to `./docs/plans/<plan-file-stem>.md`. Use the filename provided if a specific name was included in the `<plan location>` argument, otherwise `<plan-file-stem>` is the kebab-case topic. If the name is taken, read the existing file first - if it's a prior version of the same plan, update it in place only while its `Status` is DRAFT, OUTLINE, or READY; for any other status, ask. An update sets `Status: DRAFT` and keeps `Created` and `Draft Review Rounds`. If it is a pre-existing unrelated plan, pick a more specific name; if the user gave the name, ask. A name also counts as taken when `<plan-file-stem>.complete.md` exists beside it or in a `complete/` or `finished/` subfolder.

If the user asked for more than one plan, in the request or after seeing the cut line, write one plan file per plan. Each has a header line `Depends on: <plan-file-stems, or none>`. Write in full only the plans whose `Depends on` is `none`. Write each other plan with `Status: OUTLINE` and only `## Original Request` filled in. Run the review loop only on plans written in full. A later `/make-plan <outline path>` run finishes an outline.

Cite code by path and symbol name, never by line number.

Document Structure (the other plan skills parse it, so keep the headings exact):
```markdown
# <Title>

Status: DRAFT
Created: <today>
Depends on: <plan-file-stems, or none>
Draft Review Rounds: 0

## Original Request
<The user's request plus every decision from the grilling, restated completely.
Every requirement, constraint, and example belongs here, in full sentences -
this section must let someone reconstruct what was asked and decided without
the conversation. Do not summarize away details. State any assumptions made
in place of unasked questions.>

## Design

### Commitments
Binding. A departure is logged as a `Deviation:` and needs the user's ruling.
<What another module, a user or a later plan can observe once this lands:
public API, file and wire formats, settings, defaults, diagnostics,
and how the change respects the repo's contracts. Number each one (`C1`, `C2`, …)
so a stage can name them.>

### Approach
Advice. The executor may build it differently.
<Where the work can start: projects and files touched, internal structure.>

### Alternatives Rejected
<Contains a list of considered alternative implementations, along with the reasons
for their rejection. If no alternatives have been rejected, write `none`.>

## Documentation
<A list of the project documentation that would need to be updated alongside
the updated design files.>

## Seams
<One bullet per other subsystem or module this change touches or is touched by,
stating what happens at that boundary and which test or stage covers it.>

## Stages
In every stage, `Commitments:` and `Verify:` bind as `### Commitments` does; `Approach:` is advice.
<Numbered, independently verifiable stages, each under `### Stage <N> - <what exists when it is done>`,
with four labelled parts. `After:` the stages it needs, or `none`. `Commitments:` the Design commitments
this stage lands, by number, its consumer migrations, and anything binding in this stage only; `none` if none.
`Approach:` the files it is expected to touch and where to start. `Verify:` the exact build/test/testbed
commands this machine can run, and what counts as a pass.>

## Pre-Acceptance Criteria
<Checkable statements that define `done`, including documentation updates.
Only evidence the local machine can produce before a push belongs here: builds,
tests, local native fixtures, performance metrics, etc.>

## Post-Acceptance Verification
Not completion gates. A missing result is pending, never a pass, and never a blocking review finding.
<Acceptance evidence that does require outside assistance: Compile and execution
checks on different operating systems, repository automated CI, human usability
verification, etc. One row per item: what is checked, the exact command or the steps
a person follows, what counts as a pass, and the result (`pending` until someone records it).
Write `none` if there are no items.>

## Risks & Open Questions
<Risks that could invalidate the plan, and each decision left for later
with who makes it and when (`executor, at Stage 3`; `user, before Stage 5`).>

## Completion Record
<filled in by /execute-plan when the work lands.>
```

## Progress Log
After writing the plan, create `<plan-file-stem>.log.md` beside it.
Its first line is `# Progress Log: <plan-file-stem>.md` and its first entry is `## Plan Created: <today> (<model>[ on <effort>])`.
If the log already exists, keep its entries and append `## Plan Updated: <today> (<model>[ on <effort>])`.

## Review-Loop
If the user asked for a review loop (e.g. `review-loop with <model>`), invoke the `review-loop` skill on the plan file after writing it, before Finish.

## Finish

End with:
 - The plan file path, a 3–6 sentence summary, and every plan written or outlined along with its `Status`.
 - A command to kick off project execution in a new thread for fully written and `READY` plans (/execute-plan `<plan-file-path>`).
 - If the planning document is over 1000 lines, report that fact to the user and offer to search the plan for a natural place to split it into multiple plans.
