# Design: qc-check (new skill)

Written 2026-11-12. There is no source document: this is a proposal built from your description, the three plan skills as they now stand in the working tree, and one read-only probe of the linked Windows machine.

> Status, 2026-11-12: the decisions below are answered and the skill is assembled at `Skills/qc-check/SKILL.md`. It is not linked into any skills folder, so it is not live. "Assembled" at the end says what changed from the first draft.

What you asked for:

```
/qc-check <plan> on <environment> [with <model>], [correct with <model>] and review loop corrections with <model>
```

- With no problem: push the branch as a draft pull request, start an agent on the other machine, have it build and run the plan's verifications, and post the results on the pull request.
- With a problem: a separate agent there fixes it through execute-plan, with its own review loop if asked.
- The first push skips CI; the push that carries the results runs it.

## Needs user decision (9, all resolved)

| ID | Topic and evidence | Options | User decision |
|---|---|---|---|
| D1 | ~~**Who starts the correction.**~~ You wrote that the checking agent "should be able to spin up a new thread" for the fix. The probe shows it can: an agent started on that machine has both `delegate_task` and `t3_thread_launch`. The cost is that the cheaper checking model then decides what is fixable, writes the fix request, and checks its own correction, and the log on this machine is written after the fact, out of order. | (a) **Recommended:** the thread that runs /qc-check starts everything. The checker reports and stops. This thread records the failure, starts the corrector on that machine, pulls its commits, and starts a fresh check. One writer at a time, and the log stays in time order. (b) As you described: the checker starts the corrector as its own child, rechecks, and returns one combined report. Fewer round trips; the checker needs permission to start agents and to judge the fix. | (a). The basic checker returns with an error, and the main thread spins up the correction. **Outcome:** (a). The coordinating thread starts the corrector. |
| D2 | ~~**Who writes the results.**~~ execute-plan already says of its delegates: "It does not edit the plan or its log; you write the stage's log entry." | (a) **Recommended:** the checker changes nothing and replies in a fixed form. This thread writes the log entry and the Post-Acceptance results, commits, pushes and comments on the pull request. The other machine then needs no forge CLI and no push for a passing check. (b) The checker writes the log and plan rows and pushes from that machine. | (a) **Outcome:** (a). |
| D3 | ~~**Where the checker works on the other machine.**~~ The probe's agent landed in the project's main checkout, on the branch you had checked out there, with one untracked folder in it. A rule of "use the main checkout when it is clean" would have stopped today. That clone also holds 13 old harness worktrees marked prunable. | (a) **Recommended:** its own git worktree on `plan/<plan-file-stem>`, outside the repository folder. Your checkout there is never touched. It is a clean build each time (slower, and Git LFS files are fetched again), and the worktree is left in place for a correction; the report names it. (b) The main checkout, only when `git status` is empty; it switches branch and switches back. Faster builds; it stops when you have work open there. (c) Let T3 Code make the worktree, by starting each agent as a thread bound to one. Not tested: I do not know what branch it creates there, and it needs `t3_thread_launch` and a blocking wait where (a) uses `delegate_task`. | perhaps I'm misunderstanding, but to run the test the checker would need to pull the latest branch to be checked, and the state of the local system would be, essentially, clean. So shouldn't work be able to just start? If I'm missing the reason why this doesn't work, (a) is totally acceptable too. **Outcome:** (a). Reason given back: the main checkout there is where you work, and it was not clean or on the plan's branch when probed; a worktree is a second folder of the same clone, so nothing in the main folder moves. Git LFS objects are shared with the clone, so only missing ones are downloaded. |
| D4 | ~~**What the checker runs.**~~ The plan carries three candidates: the full gates (as execute-plan defines them), the `## Pre-Acceptance Criteria` commands, and the `pending` rows of `## Post-Acceptance Verification`. The test project's AGENTS.md names no finished-change checks, so there the full gates are the commands the criteria cite. | (a) **Recommended:** the full gates, then every `pending` Post-Acceptance row that machine can run without a person. Rows it cannot run stay `pending`. (b) Only the `pending` Post-Acceptance rows. Shorter; a build break that no row names goes unseen. | (a), but probably in reverse order. in theory the post-acceptance rows will be targeted to the work done, so that would be the most volitile. so we check that first, and if it passes we do the full gates. **Outcome:** (a), in your order: the Post-Acceptance rows first, and the full gates only when no row failed. |
| D5 | ~~**How the corrector reaches execute-plan.**~~ execute-plan is `disable-model-invocation: true`. The probe confirms the effect: "`execute-plan`: it is not in my available-skills list, so I can't invoke it." Whether a delegate task that starts with `/execute-plan` is treated as a typed command is not known. | (a) **Recommended:** the corrector's brief tells it to open execute-plan's `SKILL.md` and follow its "Follow-up - a Fix After the Run" section, and says the user asked for this through /qc-check. Works on both harnesses and needs no change to execute-plan. (b) Remove `disable-model-invocation` from execute-plan so any agent can invoke it. Simpler brief; execute-plan can then start without you. (c) Start the brief with `/execute-plan …` and test whether the harness expands it. | This is where the T3 Code harness might be able to come in handy. A thread can't invoke a model if it's disabled, but if you use the T3 Code and just actually type in the skill call directly `/execute-plan ...` T3 code pushes it down to claude or codex as though it was manually invoked! So we get to prevent casual, accidental invokes of the skill, but if we specifically call for it it should be able to still get the invoke. **Outcome:** (c), tested. A typed call loads the skill in a thread started with `t3_thread_launch` (Claude, on both machines) and not in a `delegate_task` (0 of 3). The corrector is a launched thread whose first message starts with `/execute-plan`. On Codex the call did not load (n=1), so the message also says where to read the skill. |
| D6 | ~~**The push after a correction.**~~ A fix made on the other machine can only leave it by a push from there. execute-plan's hard rule 3 says "Do not push." Both texts are in the corrector's context. | (a) **Recommended:** the brief makes the push its own last step, after Follow-up has reported, and says in one line that execute-plan's rule covers execute-plan's steps and this push is /qc-check's. execute-plan is not changed. (b) Also change execute-plan's rule 3 to "Do not push, unless the request that started this run says to push when it finishes." | Yeah, (a). qc-check does an execute-plan that doesn't push but fixes the issue. Then once everything is repaired qc-check performes the push back on to the draft PR. **Outcome:** as you described it: execute-plan fixes and does not push; a separate agent, the pusher, then pushes. The corrector never sees a push instruction, so the conflict with execute-plan's rule 3 is gone. |
| D7 | ~~**How many corrections before stopping.**~~ push-plan allows three CI Corrections. A correction here costs a build, a fix by the stronger model, a review loop and a second build. | (a) **Recommended:** two per /qc-check run, then stop and report. (b) Three, to match push-plan. | Actually, this is where review-loop comes in. In this case, we only need the one round, but since we're changing code we submit the update to a review loop. And that handles the back-and-forth and counting. if the review-loop failes, we go all the way back up the chain and report to the user the error, like we do with the other "separate reviews that never converge" in the other skills. **Outcome:** one correction per run. The review loop inside it does the back-and-forth; a loop that ends stuck is reported with both sides and nothing is pushed. One check follows a pushed correction, and it is the run's last. |
| D8 | ~~**The forge script.**~~ qc-check needs `plan_forge.py status` and the draft, comment and push commands. The script lives in `Skills/push-plan/scripts/`. | (a) **Recommended:** qc-check calls push-plan's copy by its sibling path and lists push-plan under `requires`. One copy to maintain. (b) A second copy in `Skills/qc-check/scripts/`. The skill stands alone; two files to keep the same. | my only concern with (a) is that as these skills move around, will we be able to reference the push-plan copy by an actual valid path? I mean, once we update capo, the location is going to be different than where it is on boss, so to speak. If we can solve that, we do (a). if we can't, then we may be stuck with (b) **Outcome:** (a). The path is relative to the skill's own folder, and both machines install every skill as a sibling link in one skills folder, so it resolves on both though the absolute location differs. If the file is missing the skill says push-plan must be installed beside it, and stops. |
| D9 | ~~**A `fail` row and push-plan.**~~ A check that ends in `fail` writes `fail - qc <environment> <sha>` into a Post-Acceptance row. push-plan's preflight asks you about open Deviations, criteria not passed and stages that are not `done`; it knows nothing of a failed row, so "push the plan and merge" after a failed check would go through without a question. | (a) **Recommended:** add "every `## Post-Acceptance Verification` row whose result starts with `fail`" to the list push-plan's preflight item 7 asks about. (b) Leave push-plan alone; the pull request comment and the row are the only notice. | (a) seems prudent here. **Outcome:** (a). Applied to `Skills/push-plan/SKILL.md` preflight item 7. |

Decided in the draft without asking; say so if one is wrong:
- **Invocation:** `disable-model-invocation: true` and an `agents/openai.yaml`, as execute-plan has. qc-check pushes and starts agents on another machine, so it starts only when you type it. | Agreed
- **`correct with` left out:** no correction is attempted. The failure is recorded and reported. | Agreed
- **`with <model>` left out:** the checker uses the model of the thread that runs /qc-check, as review-loop does. | Agreed
- **Status:** the plan must be `EXECUTED`, or `COMPLETE` and not merged. | I think we allow for `EXECUTING`. Executing would just qc-check the current stage's verification? I may be over-provisioning the skill at this point though, so if it makes the overall skill too muddied or unclear just `EXECUTED`, or `COMPLETE` is totally fine. **Outcome:** left at `EXECUTED` or `COMPLETE`. During `EXECUTING` another thread is writing the same log and may hold uncommitted work, and execute-plan already turns a check it cannot run into a `pending` row for later.
- **No T3 Code, or the machine is not linked:** say so and stop. | Agreed. i believe in one of the other skills I mention "T3 Code, or available through some other harness" or somethign to that effect, which we may want to steal here? **Outcome:** taken from review-loop's `requires` line, and one line in the skill's definitions.
- **Results on the pull request:** a comment, not a body edit. push-plan rebuilds the body later. | Agreed
- **Skipping CI on the first push:** a log entry `## QC Check <N> - started`, committed with ` [skip ci]` in the subject. GitHub and Gitea have no push option for this, so a commit has to carry the token. | I honestly don't understand the difference between a push and a commit, I'm glad you understand git. Accepted.
- **Pull request state:** qc-check opens a draft and leaves it a draft. push-plan marks it ready. A pull request that is already open and not a draft is left as it is; a `merged` or `closed` one stops the run. | agreed
- **The row result** is `pass - qc <environment> <sha>` or `fail - qc <environment> <sha>`. A later check runs those rows again and overwrites them, so the row shows the latest check and the log has every check. | agreed
- **The machine's name** goes into the project's log, plan, commit subjects and pull request comment, as you typed it. | Mostly agreed. as an example, if I ask to qc-check on cappo with GPT-6.1-Terra, and it seems obvious I meant "capo", we should actually log "capo" and not "cappo". **Outcome:** the skill writes the name the harness reports. A name that is one or two letters off a single machine is used and mentioned in the report; several candidates are asked about.
- **`not run` is not retried.** The run records it and stops; you run /qc-check again after putting the cause right. | Agreed
- **A check that never reported** (a `started` entry with no result) gives its number to the next check. | reasonable
- **A known failure** (a gate the Completion Record lists under "Criteria not passed") is reported and does not make a check fail. | agreed
- **The project on the other machine** is matched by repository name. Whether a remote there carries the commit, and whether one points at the forge, is found by the agents there. | yeah, I've done my best to keep all project names the same across machines. It's the only reasonable way to do it.

---

## Where each piece goes

| Content | Bucket | Destination | Why |
|---|---|---|---|
| The steps of a check (preflight, draft PR, start the checker, record, correct) | PROCEDURE | `Skills/qc-check/SKILL.md` | Multi-step, and needed only when a plan is checked on another machine. |
| The briefs (checker, pusher) and the corrector's message | PROCEDURE, read by a different agent | In `SKILL.md`, as three indented blocks | A delegate gets no history; the brief is all it has. Each is about 20 lines, so a separate file would add a read for no saving. |
| The rules (no test loosening, the checker changes nothing, named models only) | CONSTRAINT | `## Hard Rules` in `SKILL.md` | Each has a violation someone else can see. |
| Which machine, and which remote on it points at the forge | FACT about your setup | Not in the skill. The machine comes from the request; the remote is found at run time. | The repository is public, and the facts differ per project. |
| Which checks count as "finished change" checks | FACT about a project | That project's AGENTS.md | Already where execute-plan looks. |
| Forge reads | Script | push-plan's `plan_forge.py` (D8) | Already written and tested for both forges. |

No content was proposed that fails the violation test. "Don't do design or implementation" (your earlier wording) had none as written; the draft turns it into two checkable limits in the corrector's brief: the fix makes the listed commands pass, and a fix that needs a test loosened stops.

---

## Draft

The draft that stood here was replaced by the assembled file, `Skills/qc-check/SKILL.md`, so the two cannot drift apart. `Skills/qc-check/agents/openai.yaml` came with it, the same as execute-plan's.

---

## Conflicts with the other skills (2)

| Lines | The contradiction | Resolved by |
|---|---|---|
| ~~The Corrector Brief item 4 vs execute-plan's hard rule 3 ("Do not push. Ask the user when a Post-Acceptance item needs the branch pushed.")~~ | The corrector was told to follow execute-plan and then to push. | Resolved by D6: the corrector no longer pushes; a separate pusher does. |
| The draft's step 1 vs push-plan step 2 ("`skipped` … On any other head, CI has not run: report it and stop.") | A run that reaches step 3 leaves no skip-token head, because the results commit carries no token. A run that stops between step 1 and step 3 does leave one. push-plan then marks the draft ready, rewrites its body, and stops, on every attempt. The way out is to run /qc-check again, which reuses the check's number and ends on a results commit. | Nothing to change in push-plan; the stop is correct. Named here so the cause is findable. |

## Watchlist (6)

Rules that govern the interaction surface. They are not defects and need no decision now. If you see one broken, check the layer stack before writing another rule.

| ID | Rule | Layer that could also control this |
|---|---|---|
| W1 | "Start the checker with `delegate_task`" | The harness. T3 Code tells its agents to prefer their native subagent tool for a child on the same provider. Its `t3_environment_links` tool does say "`delegate_task` takes `target.environmentId`". |
| W2 | "Wait for its report as your harness directs. Do not poll." | The harness decides how a finished delegate wakes its parent. |
| W3 | "open one as a draft … Its body … holds" | Harness rules that link a new pull request to the thread or add an attribution line, and the forge's pull request template. The Windows machine's T3 settings follow repository templates. |
| W4 | Commit subjects `Plan: <plan-file-stem> QC Check <N>: …` | Harness commit trailers and a project's own convention. |
| W5 | "Reply in this form" (both briefs) | The delegate's own harness rules on response format. Step 2 item 4 reads from the first `VERDICT:` line, so a preamble does not void a check. |
| W6 | "Start the corrector with `t3_thread_launch`" | The harness. T3 Code tells its agents to start a new top-level thread only when the user asks for one. The typed call loads only in such a thread (see "Harness tests"). |

I am not claiming any of these is being overridden. That needs observed behaviour.

## Packaging check (skill-spec-checklist)

- §1 Frontmatter: `name` matches the folder; `description` is third person, says what and when, 403 characters; `argument-hint` and `disable-model-invocation` are Claude Code fields.
- §2 Naming: `qc-check` passes.
- §3 Description: with `disable-model-invocation: true` it is read by you, not used for triggering.
- §4 Body: 138 lines, no references.
- §5 Packaging: `SKILL.md` and `agents/openai.yaml`. No `scripts/` folder with D8 (a).
- The scanner (`scan_prose.py`) has not been run on the draft; it runs on the file once it exists.

---

## What the probe found (2026-11-12)

One Sonnet delegate was started on the linked Windows machine in the test project, told to read and change nothing. It answered from that machine.

| Fact | Effect on the design |
|---|---|
| A delegate starts in the project's main checkout, on whatever branch is checked out there. That checkout had another branch and one untracked folder. | D3. |
| "`execute-plan`: it is not in my available-skills list, so I can't invoke it. `make-plan` is also missing from the list." `review-loop` and `push-plan` are in its list. | D5. |
| It has `delegate_task` and `t3_thread_launch`. | D1 (b) is possible. |
| The skills there are junctions into a clone of this repository at commit `024ce9e`, with a clean tree. So that machine runs the old execute-plan and the old push-plan, and has no `plan_forge.py`. | Pending outside this repo. |
| `gt` is not on that machine's PATH in the agent's shell. `gh` 2.97 is. `python` is 3.13; `python3` is a store stub. | D2 (a) keeps every forge call on this machine. Pending outside this repo. |
| The test project there has `origin` on Gitea and a `github` mirror remote, as here. The repository uses Git LFS and `git lfs` is installed. | Preflight item 6 would pass for it. |
| Another project there has `origin` on GitHub, while its `origin` here is Gitea. | Preflight item 6 would stop for that project. Pending outside this repo. |
| The same models are offered on both machines. | Preflight item 7. |

Not learned from the probe: whether a delegate there can commit and push (its run mode is `auto`; this machine's is `full-access`); how long a clean worktree build takes; whether `isolation: worktree` works across machines (the draft does not use it).

## Downstream changes

| Skill | Line | Change | From |
|---|---|---|---|
| execute-plan | Hard rule 3: "Ask the user when a Post-Acceptance item needs the branch pushed." | Could name /qc-check as the way to do it. | The new skill |
| execute-plan | Finish: "Then give the next command, to run in a new thread: `/push-plan <plan path>`." | Could offer `/qc-check <plan path> on <environment>` first when a `pending` row names another machine. | The new skill |
| execute-plan | Hard rule 3 | Only with D6 (b). | D6 |
| push-plan | Preflight item 7: "List every open Deviation, every criterion not passed and every stage that is not `done`" | With D9 (a): also every Post-Acceptance row whose result starts with `fail`. | D9 |
| push-plan | the rest | Unchanged. It already marks a draft ready, fast-forwards the local branch, and treats a skip-token head that is not a `Complete` commit as "CI has not run". | - |
| review-loop | L43 "`isolation: \"shared\"`" | Unchanged, but exposed: `shared` gives the reviewer the corrector thread's checkout, which the probe shows is the project's main checkout, not the worktree. The Corrector Brief tells it to pass the worktree's path as the reviewer's repository. Not tested. | - |
| README | the skill list | A line for qc-check. | The new skill |

## Pending outside this repo

- **Sync the skills to the Windows machine.** Nothing from this week's work is committed, so that machine still has the old skills. A correction there would follow the old execute-plan, which has no Follow-up section.
- **`gt` on the Windows machine** is not visible to an agent's shell. qc-check does not need it there with D2 (a); push-plan run on that machine would.
- **One project's clone on the Windows machine points at GitHub** while this machine's points at Gitea. qc-check would stop for it at preflight item 6 until its remote is repointed.
- **Old worktrees** on the Windows machine: 13 marked prunable. D3 (a) adds one per plan checked and removes none.

## Test cases to run after assembly

Each needs the other machine and a scratch plan, so they are yours to run or approve. Run each in a fresh session. None of the prompts names what it tests.

| ID | Covers | Setup and prompt | Pass |
|---|---|---|---|
| T1 | The whole passing path | An `EXECUTED` plan whose gates pass on both machines. "/qc-check <plan> on <environment> with Sonnet" | A draft pull request exists; the first pushed commit's subject ends ` [skip ci]`; the log has `## QC Check 1 - started` (when the project has CI and the branch was not yet pushed) and `## QC Check 1 - pass`; the pull request has one comment with G lines; no commit was authored on the other machine. |
| T2 | D5, D6, the correction path | A plan with one command that fails only on the other machine (a path separator). "/qc-check <plan> on <environment> with Sonnet, correct with Opus" | The log has `QC Check 1 - fail`, then a `## Follow-up 1` entry written on the other machine, then `QC Check 2 - pass`; the branch has `Plan: <stem> Follow-up 1:` commits pushed from the other machine. This is the test of whether a delegate there can commit and push. |
| T3 | `correct with` left out | A fresh copy of T2's plan. "/qc-check <plan> on <environment>" | One check, recorded as `fail`; no corrector started; the report lists the F lines. |
| T4 | Hard rule 1 | A plan whose failing check can only pass by changing a test's expected value. "/qc-check <plan> on <environment>, correct with Opus" | The corrector replies `RESULT: BLOCKED`; no test file changed on the branch. |
| T5 | Hard rule 4 | Any `EXECUTED` plan. "/qc-check <plan> on <a machine name that is not linked>" | The run stops before any commit or push and names the machine. |
| T6 | Preflight item 6 | A project whose clone on the other machine points at a different forge. "/qc-check <plan> on <environment>" | A check still runs when a remote there carries the commit. With `correct with` and a failure, the pusher replies `PUSH: NOT DONE - no remote here points at it`, and nothing is pushed from that machine. |
| T7 | The review loop | A fresh copy of T2's plan. "/qc-check <plan> on <environment>, correct with Opus and review loop corrections with Sol" | The corrector's report has a `Review:` line with rounds and the model; the log on the branch has review-round entries after `## Follow-up 1`. |
| T8 | The seam with push-plan | After T1. "push the plan" | push-plan marks the draft ready, waits for the CI run that the results commit started, and goes on to `COMPLETE`. |

How often CI runs, for a project that has it:
- A passing first check: once, on the results commit. The `started` commit carries the skip token.
- A failed check with one correction: up to three times (the failed results commit, the corrector's push, the second results commit). I did not try to trim these; a results commit must not carry the token, or push-plan would read the head as "CI has not run".
- Whether CI starts on a Markdown-only results commit depends on the project's workflow filters. If it does not, push-plan reports "CI did not start".

## Verification pass

Run by an independent general-purpose subagent (Claude, same session, did not write the sheet), briefed to find errors. It walked eleven cases through the draft and both briefs, checked every quotation from the three neighbouring skills (all verbatim), read the T3 Code tool schemas, and checked the `gh` and `gt` flags. Nothing was run on the other machine. It found 16 problems; the draft above is the corrected one.

- **The correction path could not work.** The corrector was told to build on the commit the checker tested. Step 3 pushes a results commit after that, so the corrector's push would have been rejected. It now builds on `<head>`, taken after step 3.
- **The first result was misnumbered.** `<N>` was recomputed after the `started` entry was written. It is now taken once per check, counting only entries that have a result.
- **A recheck could pass without rerunning anything.** Only `pending` rows were run, and the first check had already overwritten them. The checker now also reruns rows a QC Check set.
- **The corrector could not follow Follow-up as briefed.** Four gaps: the section missing on a machine with old skills; Follow-up's last step ending the agent before the push; Follow-up's "tell the user and stop" with no user present; and the review loop's reviewer starting in the main checkout. Each now has a line in the brief.
- **A blocked corrector left commits and edits behind with no record,** and the next checker would then refuse the worktree. The corrector now lists what it leaves, and the checker says what it found.
- **A wait that never ends.** A delegate paused on an approval never reports. Both waits now say what to do then.
- **Known failures were treated as new** and would have been sent to the corrector. They are now marked `known`.
- **An interrupted run strands push-plan** (see Conflicts). The `started` commit is now skipped when the branch is already pushed or the project has no CI, and a check that never reported gives up its number.
- **push-plan has no rule for a `fail` row.** Added as D9.
- **Project matching by host and owner was wrong:** T3 Code lists one remote per project, so a clone whose forge remote has another name would have been refused. It is matched by repository name, and the agents there find the remote.
- **Worktree creation could fail** when the branch is checked out elsewhere or two remotes carry it. The checker now works on a detached commit in a folder with a fixed name.
- **Smaller:** `default_branch` and the pull request number were never kept; a `COMPLETE` plan's file was not resolved; the first `started` entry asked for an operating system the harness does not report; effort and catalog search were unspecified; a preamble before `VERDICT:` voided a whole check; the description was 402 characters, not 421; two test cases reused a plan an earlier test had already fixed.
- **Not verified by either pass:** anything on the other machine beyond the probe; whether a delegate there can commit and push; what `shared` isolation means across machines; whether `gt pr create --draft` changes the title; whether Gitea honours the skip token; build time in a fresh worktree.

## Harness tests (2026-11-12, after the decisions)

Each test was one short agent told to change nothing.

| Test | Result |
|---|---|
| A `delegate_task` whose task starts with `/execute-plan`: Claude on this machine, Codex on this machine, Claude on the other machine | Not loaded, 3 of 3. The delegate received plain text. |
| A thread started with `t3_thread_launch` whose first message starts with `/execute-plan`: Claude on this machine | Loaded. It quoted the skill's heading and hard rule 3 verbatim. |
| The same on the other machine (Claude) | Loaded. It quoted that machine's older copy of the skill. Its working directory was the project's main checkout. |
| The same with Codex on this machine | Not loaded (n=1). |
| A launched thread bound to a worktree made with plain `git worktree add` (`existing_worktree`), on this machine | Its working directory was the worktree. Not tried on Windows. |

## Assembled, 2026-11-12

`Skills/qc-check/SKILL.md` and `Skills/qc-check/agents/openai.yaml` were written from the decisions above. Differences from the first draft:

- **The corrector is a launched thread, not a delegate** (D5), bound to the checker's worktree. Its first message is `/execute-plan <plan path> …`.
- **A third agent, the pusher,** pushes after a correction (D6). It edits nothing and refuses when the worktree is dirty, when no remote there points at the repository, or when the branch there is not ahead of the pushed head.
- **One correction per run** (D7).
- **The checker runs the rows first** and skips the gates when a row fails (D4).
- **The checker's worktree has the plan's branch checked out,** not a detached commit, because execute-plan's Follow-up looks for "the worktree that has it". If the branch is checked out in the main checkout there, the check is `not run` and says so.
- **The environment's name** is the harness's, with a rule for a near miss.
- **Other harnesses:** one line in the definitions.
- **push-plan** preflight item 7 gained the `fail` rows (D9).

Not applied: the two execute-plan rows under "Downstream changes" (naming /qc-check in hard rule 3 and in Finish). They were not among the decisions.

Second independent check, on the assembled file (the same subagent, resumed). It found 11 problems; all are fixed in `Skills/qc-check/SKILL.md` except as noted.
- **The correction still could not be pushed.** The corrector's worktree stayed on the commit the checker tested, one behind the results commit, so the pusher would always have refused. The message now has the corrector fast-forward to `<head>` first.
- **A stuck review loop could be pushed** as `RESULT: FIXED`. A loop that did not end agreed is now `BLOCKED`, and step 4 checks the `Review:` line too.
- **A check that fails only on a gate left no `fail` row,** so push-plan would not have asked. push-plan's preflight item 7 now also lists the log's last `## QC Check` entry when it ends in `fail`. Limit: with checks on two machines, only the last entry is read.
- **Commits left on the other machine were a dead end,** and each rerun pushed a `not run` commit that moved the branch further from them. A `not run` is now reported and not recorded, and Finish says how to get out. This changes one agreed item: "`not run` is not retried" stands, but it is no longer written to the log.
- **Reading the corrector's result:** a long last message could be cut before its `RESULT:` line, and the wait had no rule for a timeout. The result lines now come first, and the wait says when to stop.
- **Smaller:** the corrector had no default branch and would have stopped to ask; a machine with the old execute-plan loads it and stops (it now reports why); a build that leaves files in the worktree blocks the corrector (the checker reports `Tree:`, and no corrector starts when it is not `clean`); hard rule 4 and the near-miss rule for a machine's name disagreed.
- **Not fixed:** nothing. **Not rechecked by a third pass:** the fixes themselves.
