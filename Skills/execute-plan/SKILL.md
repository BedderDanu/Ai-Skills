---
name: execute-plan
description: Executes a make-plan plan file on a work branch, stage by stage, logging progress in the plan's progress log so an interrupted run can resume. Use when the user invokes /execute-plan with a plan path.
argument-hint: "[plan file] [review loop with <model>]"
disable-model-invocation: true
metadata:
  harness: [codex, claude]
---

# /execute-plan - Implement a Plan from Beginning to End

You are responsible for implementing the plan, as described below.

- `<plan-file-stem>` is the plan's file name without `.md` and without a `.complete` suffix. Use it unchanged in the branch name and in every commit subject, even when it ends in `-plan`.
- The **log** is `<plan-file-stem>.log.md`, beside the plan. Every entry in the log is a `##` heading.
- A **gate** is a command in a stage's `Verify:` or an item in `## Pre-Acceptance Criteria`. The **full gates** are the checks the project's AGENTS.md names for a finished change; where it names none, they are the commands the criteria cite.
- A plan has **merged** when its `<plan-file-stem>.complete.md` is on `origin/<default-branch>` after a `git fetch origin`, in the plan folder or in its `complete/` or `finished/` subfolder. With no remote, look on the local default branch.

## Hard Rules
1. Do not edit a `## Pre-Acceptance Criteria` item or a stage's `Verify:` command to make it pass. An item you think is wrong is a `Deviation:` for the user to rule on.
2. Change the plan file only in these places: `Status`; a row or a result in `## Post-Acceptance Verification`; `## Completion Record`; and an amendment the user gave in this run, written as a dated line that names what it replaces. Everything else goes in the log.
3. Do not push. Ask the user when a Post-Acceptance item needs the branch pushed.
4. Never commit to the default branch.
5. After Phase 0, stay on `plan/<plan-file-stem>`.

## Phase 0 - Preflight

1. Resolve the plan file from the arguments. A bare file name is looked up in the plan folder: the one the project's AGENTS.md names, else `./docs/plans/`. A `.log.md` path means the plan beside it. A plan that /push-plan finished is `<plan-file-stem>.complete.md`, in the plan folder or in its `complete/` or `finished/` subfolder. When the user gave a description, a partial name or a likely typo instead of an exact path or file name, find the plans whose file name or title fits, and ask the user to confirm one before continuing, even when only one fits. With no plan named, or nothing that fits, list the plans in the plan folder whose `Status` is DRAFT, READY or EXECUTING and ask. If the named file is not in the working tree and `plan/<plan-file-stem>` exists, the plan is committed on that branch: ask the user whether to switch to the branch, and read the plan there.
2. Read the plan and its log fully. Find the default branch (`git symbolic-ref refs/remotes/origin/HEAD`, else ask), and run `git fetch origin` if a remote exists.
3. If `## Completion Record` is filled in and `Status` is not `EXECUTED` or `COMPLETE`, stop and ask. Otherwise read `Status`:
   - `READY`: continue.
   - `DRAFT`: tell the user the plan has not passed review, and continue only on their yes.
   - `OUTLINE`: stop; `/make-plan <plan path>` finishes it.
   - `EXECUTING`: go to step 5.
   - `EXECUTED`, or `COMPLETE` on a plan that has not merged: if the user's request describes a fix, go to Follow-up. Otherwise stop; the plan already ran.
   - `COMPLETE` on a plan that has merged: stop; the plan already ran.
   - Anything else, or no `Status` line: stop and ask.
4. If `Depends on` names a plan that has not merged, say which and ask before continuing.
5. If `plan/<plan-file-stem>` exists, or the log has a `## Stage` entry, ask the user whether to resume. On no, stop: recovery is handled outside this skill. On yes, check out the branch, or work in the worktree that has it, and skip steps 6 and 7.
6. `git status --porcelain -uall` may list plan files and their logs in the plan folder, and nothing else. If it lists anything else, tell the user what is there and stop.
7. Check out the default branch, run `git pull --ff-only` if a remote exists, and stop if the pull fails. If the plan file is gone after the checkout, it is committed only on another plan's branch that has not merged: go back to the branch you were on, tell the user which branch holds the plan, and stop. Otherwise `git checkout -b plan/<plan-file-stem>`.
8. If the log is missing, create it with the first line `# Progress Log: <plan-file-stem>.md`.
9. Before the first stage, ask the user every decision that `## Risks & Open Questions` leaves to the user and the log does not already answer. Record the answers in the log under `## User Decisions: <today>`, one line per decision.
10. If the branch has no `Plan: <plan-file-stem> Start` commit, set `Status: EXECUTING` and commit every plan file and log that `git status` lists, and nothing else, as `Plan: <plan-file-stem> Start`.

## Phase 1 - Execute

On a resume, first confirm that each stage logged `done` has a commit whose subject starts `Plan: <plan-file-stem> Stage <N>:`. If one has none, tell the user and stop. Continue at the first stage whose last log entry is not `done`, `unmet`, `blocked` or `skipped`; if every stage has one, go to Phase 2. Uncommitted changes other than plan files and logs are that stage's unfinished work: read `git status` and `git diff`, and finish the stage from them. Never start over.

Work through `## Stages` in order under the `plan/<plan-file-stem>` branch. At your judgement, you may spin up a T3 Code Delegate or a subagent to do the specific execution, as you coordinate across the stages. For each stage:

- Build the stage's `Commitments:`. Its `Approach:` is advice.
- A departure from `## Original Request`, `### Commitments`, `## Seams`, a stage's `Commitments:` or `Verify:`, or `## Pre-Acceptance Criteria` gets a `Deviation:` line in the stage's log entry: what the plan says, what you did, and why. Carry on with the smallest departure that works. End the line with `Ruling: open.`, or with the user's ruling if they gave one in this run. Rewording a command for this machine's shell or paths, without changing what it checks, is not a departure.
- Make each decision that `## Risks & Open Questions` leaves to the executor at this stage.
- A `Choice:` line in the stage's log entry records each of these three, and nothing else: you built something other than what an `Approach` describes; you added something observable the plan did not name (a public type, a file format, a setting, a default); you made a decision the plan left to the executor.
- Update each document the plan's `## Documentation` section lists, in the stage that changes what the document describes.
- Run every command in the stage's `Verify:`. Log each command with its exit code and its result line.
- On a failure, rerun only the failed step, then do one full confirming run.
- AGENTS.md's verification guidance sets when and how often a check runs, never whether a plan gate runs.
- A verification this machine cannot run is added as a row to `## Post-Acceptance Verification`: what is checked, the exact command or steps, what counts as a pass, and the result `pending`. The first row replaces a `none`. The row gets a `Deviation:` line if a stage's `Verify:` named the command. A pending row is never reported as an unmet gate or as a pass.
- Give the stage one status:
  - `done`: the work landed, and every `Verify:` command passed or became a pending row.
  - `unmet`: the work landed, and a `Verify:` command ran and does not pass after your fixes. Later stages continue.
  - `blocked`: you could not build the stage, even with a departure.
  - `skipped`: a stage its `After:` names is `blocked` or `skipped`. Do not build it.
  - `in progress`: a part of the stage is logged and the stage is not finished. A later entry for the same stage carries the final status.
- Append the stage's entry to the log when the stage lands, not at the end of the run. The heading is exactly `## Stage <N> - <status>`, with nothing after the status. Under it: what you did, the files touched, each `Verify:` result, and the `Deviation:` and `Choice:` lines.
- Commit a stage's work together with its log entry, as `Plan: <plan-file-stem> Stage <N>: <summary>`. A stage may take several commits; each uses that subject. Consumer migrations named in a stage land in that stage's commits. A log entry with no work of its own (a `blocked` or `skipped` stage, a review round with no fixes) goes in the next commit.

You may use T3 Code delegates or subagents to search the repository. Suggested models: the latest Sonnet- or Terra-tier for search, and Opus- or Sol-tier or higher for writing code. Do not hand code writing to a Sonnet- or Terra-tier model. A delegate builds and reports. It does not edit the plan or its log; you write the stage's log entry.

## Phase 2 - Review

1. After the last stage, run the full gates. Log each command with its exit code and its result line under `## Full Gates`. Fix the failures your work caused, and commit the fixes as `Plan: <plan-file-stem> Full gates: <summary>`. A failure is `pre-existing` when the same check fails the same way on the parent of the `Start` commit, and the log line says how you know: a baseline the plan recorded, or the same command run in a temporary worktree at that commit. A pre-existing failure is not yours to fix.
2. If the user asked for a review loop, run it as Review-Loop below says.
3. If a commit landed after step 1's run, rerun the gates its diff touched, as AGENTS.md directs; with no such guidance, rerun the full gates. Log the rerun under another `## Full Gates` entry. A result already taken on the final commit counts.
4. Append `## Pre-Acceptance Check` to the log: one line per criterion, `<criterion>: <pass|fail|pre-existing> - <evidence>`. It is committed with the Completion Record.

### Review-Loop
If the user asked for a review loop (e.g. `review loop with <model>`), invoke the `review-loop` skill on this branch's changes and name the `Start` commit as its base. Commit each round's fixes with that round's log entry as `Plan: <plan-file-stem> Review round <N>: <summary>`. If the loop does not end `agreed`, stop and let the user decide, as review-loop says.

## Phase 3 - Completion Record

Fill in the plan's `## Completion Record` in this shape:

```markdown
## Completion Record
Completed: <date>  Branch: plan/<plan-file-stem>
Deviations: <count>, <count> open
- <one line for each Deviation whose ruling is open>
Criteria not passed: <count>
- <criterion> - <fail|pre-existing> - <why, in one line>
Stages:
- <N> <status> - <what landed, in one line>
Full gates:
- <command> - <result line> at <commit>
```

The record holds no verification output; the log has it.

Set `Status: EXECUTED` and commit as `Plan: <plan-file-stem> Executed`. An open Deviation or a criterion not passed does not hold the status back. Do not set `COMPLETE` and do not move the plan; /push-plan does both.

## Finish

Report, in this order: every Deviation whose ruling is open, every criterion not passed, and every stage that is not `done`, with the reason; the plan path and status; the branch name and commit list (from git, not from memory); the Deviation count and the full-gate results; and the total review rounds, if review-loop ran. Then give the next command, to run in a new thread: `/push-plan <plan path>`.

## Follow-up - a Fix After the Run

Phase 0 step 3 sends you here when the plan is `EXECUTED`, or `COMPLETE` and not merged, and the user's request describes a fix. The hard rules apply. `Status` does not change.

1. Check out `plan/<plan-file-stem>`, or work in the worktree that has it. If the branch does not exist, tell the user and stop. `git status --porcelain -uall` may list plan files and their logs in the plan folder, and nothing else. If it lists anything else, tell the user what is there and stop. If the log is not beside the plan, look in the plan folder.
2. Make the fix. The plan's Commitments still bind: a departure gets a `Deviation:` line, as in Phase 1. A merge of the default branch into the plan branch is a fix: commit the merge as step 5 says, and list each conflict and the side you kept in step 4's entry.
3. Rerun the gates the fix's diff touches, as AGENTS.md directs; with no such guidance, rerun the full gates.
4. Append `## Follow-up <N>` to the log, where `<N>` is one more than the number of `## Follow-up` entries already there. Under it: why the fix was needed, what you changed, the files touched, each gate with its exit code and its result line, and any `Deviation:` lines.
5. Commit the fix and its log entry together as `Plan: <plan-file-stem> Follow-up <N>: <summary>`.
6. If the user asked for a review loop, invoke `review-loop` and name the parent of step 5's commit as its base. Commit review fixes as Review-Loop says, then rerun the gates their diff touches and add the results to the `## Follow-up <N>` entry.
7. Update the `## Completion Record` lines the fix makes untrue, citing the commit each gate last ran on. If the fix answers a failed `## Post-Acceptance Verification` row, set that row's result back to `pending`. Commit the plan and its log as `Plan: <plan-file-stem> Follow-up <N>: record`.
8. Report what changed and each gate result, starting with any gate that does not pass. Then give the next command: `/push-plan <plan path>`.
