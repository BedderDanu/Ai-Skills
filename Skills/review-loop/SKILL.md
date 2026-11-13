---
name: review-loop
description: Runs an iterative review of the current change or plan by a delegated reviewer model. Use when the user says "review loop". Example "/execute-plan ./docs/plans/example.md and review loop with Sol on high"
argument-hint: "<model> [on <effort>] [target]"
disable-model-invocation: false
metadata:
  harness: [codex, claude]
  requires: "T3 Code delegation, or some other way to call the provided model as a subagent from the current running harness."
---

# /review-loop - Review Rounds With a Second Model

You own the code. The provided model will review it. Fix what it gets right, and push back on what is wrong. The Goal is the smallest change that meets the intent. Review makes things correct, not bigger or longer.

## Budget

- Default: 3 rounds total. Round 1 is a full review. Further rounds check changes and open findings.
- A finding is open when the latest reply raises it or marks it `still open`. Go past 3 rounds only while each reply holds fewer open `Blocker` and `Should` findings than the reply before it. Stop at 5 rounds unless the user grants more. If the count does not drop, stop; section 5 names the ending.
- Stop early when every new finding in a reply carries the reviewer's own `Nit` label and the reply marks no earlier `Blocker` or `Should` `still open`, unless a fix you then make changes behavior (section 4). A change that alters no behavior does not need a round: a comment, formatting, a nit you declined. In a plan, that is wording that changes no stage, commitment, criterion or command.
- One primary reviewer only. The reviewer may spin up its own assistant model for testing or fact finding to assist it, but no secondary reviewers.
- With several targets, run one loop per target, one after another. Each has its own budget and its own entries.

## 1. Scope

If the project is tracked by git, run `git status --short`. Do not stash, discard, or include unrelated changes. When the tree holds changes that are not part of this change, pass this change's paths to the diff command. When one file holds both, say in the brief which parts are yours.
If there is no clean listing of changed files, provide the reviewer with your list of files you edited as part of your change, and let it know the scope of the change you were trying to make.

If the invoking skill names a base, use it. Otherwise run `git fetch <remote>` (`origin` unless AGENTS.md names another) and find the base:

 - PR: `gh pr view <n> --json baseRefName,headRefOid` on GitHub, or `gt pr view <n> --json base,head_sha` on Gitea. Check out the branch only if clean. Confirm `HEAD` is the PR head, or ahead only by this change. Base: `git merge-base HEAD <remote>/<the PR's base branch>`
 - Local: `git merge-base HEAD <remote>/<default-branch>`. No Remote: a base the user names, or `HEAD` for uncommitted changes only.

The change is base to working tree in those paths, with untracked files. Use one diff command for all rounds. State intent and out-of-scope in 1-2 sentences.
Before round 1, have a result for the checks that cover the change, taken on the tree as it now stands. Run them if you have none. Record the results and `git diff --shortstat <base>`.
Do not send code this change breaks; note missing or pre-failing checks in the brief.

## 2. Start Reviewer

If using T3 Code delegation, call `orchestrator_capabilities`. Pick the specific model that was provided in the arguments.
A general name (Fable, Sol) means the newest version of that model in the catalog.
If a model wasn't provided, use the same model as the currently running thread.
If a model was provided but can't be matched, start no reviewer: the loop ends `not run`, with a note that the model couldn't be found.
Take the model id from the catalog, not from memory.
When the model has an effort option, send the effort the user named, or `high` when they named none. Record the provider, the model, and the effort sent.
Use `delegate_task` every round (`role: "review"`, `mode: "async"`, `isolation: "shared"`), with a new `clientRequestId` per round.
Do not use `t3_thread_send`, `create_threads`, or `t3_thread_launch` for reviews.

If T3 tools are not available, look for another tool in this harness that reaches the named model, and follow that tool's guidance. If none reaches it, do not use another model: the loop ends `not run`, and you report the blocker.

Round 1 Brief for code (T3 delegates don't get history), assumes git:
```
Review Only. Do not edit, commit, push, comment on PRs, or Start subagents with jobs beyond simple factfinding or local testing.
Repo: <absolute path>; Base: <sha>; Intent:<intent>; Out of Scope: <scope>; Checks: <results>
See: git diff <base> [-- <paths>]; git status --short (read untracked).
Read surrounding code. Find bugs, broken callers, mismatch with intent. Skip style unless it hides a bug. Hold to the smallest change. Flag Code, tests, or Guards the intent does not need. Other paths, rare cases, small performance, extra compatibility are nits.
`Blocker` means intended case is wrong. `Should` is a real bug callers will hit. `Nit` is the rest.
Reply:
VERDICT: [APPROVE|CHANGES]
S1 [Blocker|Should|Nit] <file>:<line> <claim>. Recommended Fix: <suggestion> (use stable IDs)
```

Round 1 Brief for a plan document:
```
Review Only. Do not edit, commit, push, or start subagents with jobs beyond simple fact finding.
Repo: <absolute path>; Plan: <path>; Base: <sha, or "the plan is untracked">; Intent: <intent>; Out of Scope: <scope>
Read AGENTS.md and the plan in full. `## Original Request` records the user's decisions: they are settled, not review targets.
Check the plan against the code and documents it cites:
- Every class, method, file and test it names exists as described, or is marked new.
- The Commitments deliver the Original Request, with nothing required missing and nothing the intent does not need.
- The stages are in a workable order, each can be verified alone, and every `Verify:` command exists.
- Seams: callers the change breaks, tests it breaks that the plan does not list, conflicts with plans it depends on.
- Each Pre-Acceptance criterion can be checked on this machine. A Post-Acceptance row with no result yet is not a finding.
Skip style. A finding against `### Approach` or a stage's `Approach:` is a Nit unless it makes a Commitment or a criterion unreachable.
`Blocker` means the plan builds the wrong thing or cannot be executed as written. `Should` is a real defect the executor will hit. `Nit` is the rest.
Reply:
VERDICT: [APPROVE|CHANGES]
S1 [Blocker|Should|Nit] <file or section> <claim>. Recommended Fix: <suggestion> (use stable IDs)
```

If the project is not tracked via git, or the work is a medium other than code or a plan document (other prose, a 3D model), you may modify or simplify the code brief. Follow its intent for the medium you are reviewing, and keep the reply form: the reviewer should still be able to reply with Blockers, Shoulds, and Nits.

## 3. Answer Findings

Check each finding and its severity yourself. Another path, a rare case or a small cost is a nit. When you lower the reviewer's `Blocker` or `Should`, rule it `disagree` and say why. The finding stays open under the reviewer's label and goes back in the next round.
 - Agree: Apply the smallest fix. Prefer to delete or narrow over a new lock, helper, or option. Fix the case that happened. Add one focused test that fails without the fix, if the intent needs it.
 - Disagree: State Why, with evidence (file:line, test, output, etc.)
 - Nit: Apply the correction if you agree, or List as follow up.
 - Out of Scope: Decline in one line, List as follow up.

Re-run the checks and `git diff --shortstat <base>`, and write both in the round's entry. When a round's fix added a helper, option or guard the finding did not ask for, or a test beyond the one focused test, remove it before the next round.
For prose, skip tests and checks; measure size by line count.

### Round Entry

When the work belongs to a plan (the plan file itself, or changes on `plan/<plan-file-stem>`), write one entry per round in the plan's log, before the next round starts or the loop ends. No other skill writes this entry. `<plan-file-stem>` is the plan's file name without `.md` and without a `.complete` suffix, and the log is `<plan-file-stem>.log.md` beside the plan. If it is not there, look in the plan folder; if there is none, create it with the first line `# Progress Log: <plan-file-stem>.md`.
 - Reviewing the plan file: add 1 to the plan's `Draft Review Rounds` (in whatever letter case the plan spells it), then append `## Draft Review Round: <N> (<model>[ on <effort>])`, where `<N>` is the new value. If the plan has no such line, do not add one: `<N>` is one more than the highest `## Draft Review Round` number in the log, or 1.
 - Reviewing work on the plan's branch: append `## Review Round: <N> (<model>[ on <effort>])`, where `<N>` is one more than the highest number among the `## Review Round` entries in the log and, in a plan from before the log file, the `### Review round` entries in the plan file's own `## Progress Log` section. With none, `<N>` is 1.

Under the heading, one finding line per new finding and one per earlier finding the reviewer re-checked:
```
Verdict: <APPROVE|CHANGES>
<ID> [<the reviewer's severity>] <claim> - <ruling>
<ID> resolved
<ID> still open: <reason> - <ruling>
Open: <count of open Blocker and Should findings in this reply>
Size: <`git diff --shortstat <base>` after this round's fixes, or the line count for prose>
Checks: <results after this round's fixes, or `none` for prose>
```
A `<ruling>` is `fixed`, `disagree: <evidence>` or `declined: <reason>`. In the loop's last entry, write `fixed, not reviewed` in place of `fixed` for each fix the reviewer will not see.

The invoking skill says how the entry and the fixes are committed. For work with no plan, keep the same lines in your working notes. Each ID's latest finding line is the ledger that section 4 sends.

## 4. Next Round

Start one if budget remains and any of these holds: a `Blocker` or `Should` is open, code behavior changed, or approval does not cover the current behavior. In a plan, a changed stage, commitment, criterion or command counts as changed behavior.
Use a new `delegate_task` in T3. With another tool, continue the same reviewer session when that tool allows it.
Send a brief that stands alone. From round 1: the Review Only line, Repo (and Plan), Base, Intent, Out of Scope, the severity definitions and the reply form; for a plan, also the lines on `## Original Request`, Approach and Post-Acceptance. Then the ledger, one line per ID (`fixed`, `disagree: <evidence>` or `declined: <reason>`), the same base diff command, and how to see the change since the last round.
Ask the reviewer to review only the open IDs and the code changed since the last round, and to mark each old ID `resolved` or `still open: <reason>`.
New findings continue numbering from the last round.

## 5. Stop and Ship

A loop ends one of four ways:
 - `agreed`: the last reply is `APPROVE`, or every new finding in it carries the reviewer's `Nit` label; no `Blocker` or `Should` is open; nothing you changed after that reply alters behavior; and you have no concern of your own. If the target is a plan file whose `Status` is `DRAFT`, set `Status: READY`.
 - `disputed`: the loop stopped with a `Blocker` or `Should` open that you ruled `disagree`. Stop for this once the reviewer has marked the finding `still open` twice. Give both sides in 2-3 lines each.
 - `budget ended`: the loop stopped short of agreement for any other reason: the rounds ran out, or the open count did not drop. List each fix the reviewer has not seen and each finding still open.
 - `not run`: no reviewer could be started. Give the blocker.

Only `agreed` is approval. After the other three, a `DRAFT` plan stays `DRAFT`, and the user decides how to proceed.

Do not push during the loop. Afterwards, push only when the user asked to push, ship or update a PR, and either the loop ended `agreed` or the user asked after seeing the report. When a skill invoked the loop, that skill's rules on committing and pushing apply.
For work with no plan log, when you create or update a PR, put `review-loop: <N> rounds with <model>[ on <effort>]` in the PR body, with `<N>` as in the report, and add the ending when it is not `agreed`. For plan work, push-plan writes that line from the log.

Report, per target:
1. `Review: <agreed | disputed | budget ended> - <N> rounds with <model>[ on <effort>]`, where `<N>` counts this loop's rounds; or `Review: not run - <blocker>`
2. Every finding still open, and every fix the reviewer has not seen. For a disputed finding, both sides.
3. What changed, and the size before and after.
4. The findings fixed and the findings declined, with reasons.
5. Whether anything was pushed.

Give usage only when the tool results show it.
When a skill invoked the loop, these lines go into that skill's own report: where it reports review rounds, or at the end when it names no place.
