# Audit: Skills/push-plan/SKILL.md

Lines: 115 | Directive-bearing lines: 75 (scanner), roughly 95 distinct directives | Est. tokens: ~3,200 (13,148 bytes)
Audited 2026-11-11 against commit 024ce9e (the file is unchanged since), cross-checked against make-plan (142 lines) and execute-plan (118 lines) as they now stand in the working tree, and against review-loop.
Failure history: what 18 skill-format plans left behind in three projects (logs, commits, pull requests, CI runs), plus read-only calls to both forges. Figures are in "Evidence".
The projects are named A, B and C here because this repository is public. A: Gitea is the main remote since 2026-11-05, GitHub is a push mirror, CI on pull requests. B: GitHub is the main remote, a second remote on Gitea, no CI. C: another owner's GitHub repository with one workflow.
An earlier audit of this file, closed 2026-10-31, is `design/push-plan/push-plan-audit.md`. It was written before the skill had run; this sheet does not replace it.
Each line citation carries a verbatim quote. Recheck the quote if the file has changed since.
A draft script, `design/push-plan/plan_forge.py`, comes with this sheet. It is a proposal and is not installed. "Script draft" says what it does and what was tested.
An independent checker read this sheet before you did and overturned five of its headline figures or causes. What it changed is in "Verification pass".

The sheet has three parts:
- **Part A** is what the make-plan and execute-plan reviews already decided. Each row is a change push-plan needs so the three skills agree.
- **Part B** audits push-plan's own text against what its runs left behind.
- **Part C** is the forge question: GitHub and Gitea, and the script.

## Needs user decision (10)

"Adds" marks a clause that is new; audit mode adds only where a finding shows the line is missing.

| ID | Line | Topic and evidence | Options | User decision |
|---|---|---|---|---|
| D1 | 13, 26–27, 50, 54–58, 87–94 | **How the skill supports two forges.** L13 says "If the remote is not GitHub and no convention is documented, stop and ask." Project A has 10 plan pull requests on Gitea and no convention in its AGENTS.md. No stop is recorded for any of them (pattern match), so each run translated the file's 18 `gh` commands by itself. Three have no `gt` counterpart (Part C). | (a) **Recommended:** a read-only script answers "which forge, which pull request, what do the checks say"; the commands that change something stay in the skill, in one table with a GitHub and a Gitea column. (b) The script also opens and edits the pull request, reruns and merges. The skill then holds no forge command. I could test this only by creating real pull requests. (c) No script: two command tables, and the agent reads the results itself. | Okay, I think I see what you are going for, with the script status call as a way to answer the question. (a) should work. |
| D2 | 41, 68, 102 | **Which remote gets the push and the pull request.** `origin` is written into L41 "`git push -u origin plan/<plan-file-stem>`", L68 and L102. Project A's `origin` is Gitea and its `github` remote is a mirror; project B's `origin` is GitHub and you plan to move it. | (a) **Recommended:** `origin`, unless the project's AGENTS.md names another remote for plan pull requests. The skill pushes commits to no other remote. (b) Ask whenever a repository has more than one remote. | (a) seems correct |
| D3 | — | **The Gitea CLI on the machines that run push-plan.** `gt` is on this machine; you said Windows may still have `tea`. I could not check `tea` from here. The script draft reaches Gitea through `gt api`, and would use `tea api` where only `tea` exists, if that command exists there. The write commands in D1 (a)'s table are `gt` commands. | (a) **Recommended:** a Gitea remote needs `gt`. A machine without it stops and says so. (b) Support `tea` too. This needs you to confirm on Windows that `tea api` exists, and a third column of write commands that I cannot test. (c) Does push-plan run on the Windows machine at all? If it only pulls and verifies there, this decision is moot. | good news, I was hit with the "new standard" information rollout problem: gt has a windows version now, so we can just standardize it everywhere. I've already updated the windows machine now. I guess that means (a) was the choice, technically. |
| D4 | 37, 45, 111 | **What preflight asks about, and where the answer goes.** L37 asks about "any `### Stage <N> — blocked` or `### Stage <N> — skipped` entry". execute-plan's review added three things for push-plan to ask about (its D1, D3, D4): open Deviations, `unmet` stages, and criteria not passed. All three are now lines in the Completion Record. Today nothing records your answer, so a second run asks again. | (a) **Recommended:** read the Completion Record. List every open Deviation, every criterion not passed and every stage that is not `done`, and ask once. For each item you answer accept or fix. Accepted items are written to the log under `## Rulings: <today>`, one line each with your words, the record's open count is updated, and both are committed as `Plan: <plan-file-stem> Rulings` before the push. Any "fix" stops the run and prints `/execute-plan <plan path> <the fix>`. A later run asks only about items with no ruling. (b) One yes or no for the whole list. Nothing is recorded except a section in the pull request body. | Yeah, forcing a reconing here is correct, with (a) |
| D5 | 76–80 | **What the `Complete` commit holds, and the CI run it causes.** L78 allows `[skip ci]` only when the commit "lists nothing but the plan file (or its rename)". 15 of 16 `Complete` commits touched 1 to 29 other files, so the token applied once. By a rough test, 6 of the 15 only repoint links to the plan's old path; the other 9 also change status lines in a plan index or roadmap or add verification notes, and one deletes another plan's file (n=1). The skill mentions none of this. A first-attempt CI run takes a median of 29 minutes in project A. | (a) **Recommended. Adds:** "The `Complete` commit holds the plan, its log, references to the plan's old path (`git grep -lF '<old file name>'`), and the plan index the project's AGENTS.md names. Nothing else." The skip rule stays, so CI reruns when anything but the plan and its log changed. (b) (a), and the skip token is also allowed when every changed file is Markdown and the base branch requires no checks. This saves the second run; it is right only if no CI check of yours reads those documents. (c) Leave as is. | So, I'm trying to let the system avoid duplicate work, but we have a chicken and egg problem. We push, wait for CI to run. If the CI comes back with an error, we fix and repush. All of this is fine until we actually have passing CI. Now we update the documentation with final sign off, push one last time that isn't a code change, and then wait for CI to run again, and then finally merge. There shouldn't be any reason to run this final CI check, and it can delay merging and moving on to other things by like 30min to an hour. That's what I want to clean up here. |
| D6 | 49 | **Draft pull requests.** The skill has no draft state. By forge history 13 of 17 plan pull requests were opened as drafts and marked ready later: 9 of the 10 native ones on Gitea (a `WIP:` title, later removed), 2 of 4 on project A's GitHub, and both of project C's. Four bodies still name the plan's old path; three of those open with "Draft until the Windows Post-Acceptance rows are verified". Why runs do this is not recorded. | (a) **Recommended. Adds** what runs already do: "Open the pull request as a draft. Mark it ready in step 3, after the `Complete` commit is pushed and CI is green on it. A draft is marked ready before step 4's checks." (b) Never a draft unless you ask for one; a draft found at merge time is marked ready first. (c) Leave as is. | Maybe this needs a slightly different thought: Since I'm making video games, I am building on both the big powerful linux computer and the weaker windows laptop. So I often need to have both systems run checks to make sure things are working. Maybe this is implying that I need one more skill: a "qc-check" skill that creates a Draft PR for data syncing purposes, then spins up a delegate directly on a target machine environment that runs any validations, builds, and then goes and just fixes build and runtime errors in the environment (so it doesn't do design or implimentation). To loop it back, push-plan could then check if a draft PR exists and then promotes it to a real one, and then runs it's CI management and optionally merges. |
| D7 | 50, 91 | **The default branch moved under the plan.** L50 says "Resolving it (rebase or merge) is their call." Two merges of the default branch into a plan branch happened after `EXECUTED`, both in project A and both written by the agent; one states its own conflict choices in the commit message, and no decision of yours is in either log (n=2, pattern match). L50 also names a rebase, which the agent could not push under hard rule 3 ("Never force-push."). | (a) **Recommended:** stop as today, drop "rebase or", and print `/execute-plan <plan path> merge <default-branch> into the branch`. execute-plan's Follow-up then does the merge, logs each conflict and the side kept, and reruns the gates the merge touched. (b) push-plan does the merge itself on your yes, with its own log entry. (c) Leave as is. | yeah, I like this framing as (a). Maybe in this case, we don't really use a skill for this. we just make it a raw prompt of `<plan path> has been executed based on <default-branch>, but needs to be merged into <current branch>. Please resolve the conflicts and merge the plan.` (I may have the branches wrong here) and then I can take that and just run it in a new thread. |
| D8 | 22, 63–64 | **Approval for a change to a test or to CI configuration.** Hard rule 5 needs "the user's approval". Three plans fixed CI failures. One log records the approval ("with the owner's approval in this session"). The other two loosened an assertion, or cut a check from 6,000 frames to 1,200, with no approval in the log (n=2). Nothing tells the agent to record it, so a missing approval and an unrecorded one look the same. | (a) **Recommended:** the correction entry carries a line `Approval: <your words>` whenever the fix touches CI configuration or what a test expects or covers. Hard rule 5 gains "or reduce what a check covers (fewer cases, iterations or frames)". (b) Leave as is. | (a) is a good formalization of the rule. |
| D9 | 102 | **The plan's branch on other remotes after a merge.** L102 deletes the branch on `origin` only. Two merged plan branches are still on project B's second remote (n=2, one repository). How they got there is not known. | (a) **Recommended:** report branches left on other remotes and delete nothing; n is small and D2 (a) keeps the skill off other remotes. (b) Delete `plan/<plan-file-stem>` on any other remote where it points at the merged head. D2 (a) then reads "pushes commits to no other remote; cleanup may delete this plan's branch there". | (a) seems correct. |
| D10 | 48, 81 | **Council review in push-plan.** L48 builds a council table for the pull request body and ends "Never include the target." One run used it (n=1), and that body states the target ("the target of 7 … was not met"). In the execute-plan review you wrote that council review is not a regular part of plan execution. | (a) **Recommended:** cut L48 and the words "the council table" in L81. A council run reports for itself. (b) Keep it, reading the log file, until council-review's own pass. | (a) is probably correct. I'm still figuring out the best wayt to deploy the council review plan. I like what it does, but integrating it cleanly into workflows is still a bit akward at the moment. |

---

# Part A - carried from make-plan and execute-plan

These follow from decisions already recorded in `design/make-plan/make-plan-audit.md` and `design/execute-plan/execute-plan-audit-2026-11.md`. The proposed wording is mine.

| ID | Line | Current | What was decided | Proposed | Violation condition | User note |
|---|---|---|---|---|---|---|
| A1 | 37, 47, 48, 64, 65, 68, 81 | L64 "Append `### CI Correction <N> — <done\|blocked>` to the plan's `## Progress Log`" | The log is `<plan-file-stem>.log.md`; every entry is a `##` heading; hyphens replace em dashes. | Define the log once under the title, as execute-plan does. Everywhere else: "the log". The correction heading is exactly `## CI Correction <N> - <status>`, where the status is `done` or `blocked`. | A `###` entry, or an entry written into the plan file. | |
| A2 | 31 | "Exception: if the only change is to the plan file (a step 3 interrupted before its commit)" | The plan has a log beside it. make-plan leaves new plans uncommitted, so a plan written while this one waited may be in the tree. | "`git status --porcelain -uall` may list plan files and their logs in the plan folder, and nothing else. A change to this plan or its log is a step 3 interrupted before its commit: continue at step 3. Other plans' files are left alone and are never staged." | Another plan's file in a push-plan commit, or a stop caused by an untracked plan. | |
| A3 | 32 | "Also look for `<plan-file-stem>.complete.md` beside it or in a `complete/` or `finished/` subfolder." | The log moves with the plan (A9). | Add: "The log is beside the plan; if it is not, look in the plan folder." | — | |
| A4 | 37 | "If the `## Progress Log` has any `### Stage <N> — blocked` or `### Stage <N> — skipped` entry" | execute-plan's Completion Record now lists open Deviations, criteria not passed and each stage's status. | Read the record, not the log. D4 settles the question and the record of the answer. | A push with an unlisted `unmet` stage or open Deviation. | |
| A5 | 43 | "The `## Completion record` summary and the stage list." | The record is short and has a fixed shape (execute-plan Phase 3). Today 7 of 8 sampled bodies rewrote it as prose; 1 pasted it. | "The `## Completion Record`, copied as it stands." | A body whose stage statuses differ from the record's. | |
| A6 | 47, 68 | L47 "If the `## Progress Log` has `### Review round` entries" / L68 "no `### Review round` entry follows the latest `CI Correction` entry" | review-loop owns the entry (execute-plan D7 b). Its heading is settled in review-loop's pass; until then review-loop L75 still writes "`### Review round: <N>`". | Stopgap for both lines: "a log entry whose heading contains `Review Round`, in either letter case". Replace with the exact heading after review-loop's pass. | — | |
| A7 | 68 | "Log each round as `### Review round: <N> (<model>[ on <effort>])` in the `## Progress Log`, continuing the existing numbering." | The same decision: review-loop writes it. | Cut the sentence. Keep the base and the commit subject. | Two entries for one round. | |
| A8 | 74, 75 | L74 "record the CI result (pass and run URL) in each row that names CI" / L75 "Add `PR: <url>` to the `## Completion record`." | The result lives in the row. For a plan with no CI row, your make-plan note asked for "a standard tag note that they leave at the bottom". Today 4 of 13 put the result in a bullet under an unchanged row, and one plan with no CI row put it on the `PR:` line. The record now has a fixed shape, and its review said "`PR:` goes under them". | "Add two lines at the end of the `## Completion Record`: `PR: <url>` and `CI: <pass - run URL>`, or `CI: none` for a project with no CI. In `## Post-Acceptance Verification`, also set the result of each row that names CI to `pass - <run URL>`." | A CI result written anywhere else. | |
| A9 | 76–78 | "`git mv` the plan to `<plan-file-stem>.complete.md`" | The log moves with the plan and keeps its name. | "`git mv` the plan to `<plan-file-stem>.complete.md` and its log to the same folder." L78's skip check allows the log. | A plan in `complete/` with its log left behind. | |
| A10 | 35 | "If `git rev-parse HEAD` differs from the PR's `headRefOid`, the `Complete` commit wasn't pushed: continue at step 3 item 6." | execute-plan's Follow-up can add commits to a `COMPLETE` plan. | "If the branch has commits the pull request does not, push them. If the new head's subject carries the skip token, CI was green before it: go on as today. Otherwise wait for CI (step 2), then do step 3 items 2 and 5 to 7 again; item 2 replaces the older CI result." | A Follow-up commit merged without CI having run on it. | |
| A11 | 73 | "The user's push-plan request is the human approval that /execute-plan's Phase 3 waits for." | execute-plan no longer waits for an approval; it says "/push-plan does both". | Cut the sentence (DEAD). | — | |
| A12 | 10, 17, 37, 43, 46, 64, 67, 70, 74, 75, 85, 96, 115 | L17 "## Hard rules" / L43 "## Completion record" / L46 "## Post-Acceptance verification" / L70 "## 3. Final PR update" | Title case in every heading; hyphens for em dashes (4, on L10, L37 and L64). | `## Hard Rules`, `## Completion Record`, `## Post-Acceptance Verification`, `### Review-Loop`, `## 3. Final PR Update`, `## 4. Merge (Only When Requested)`, `## 5. Local System Cleanup (After a Confirmed Merge Only)`, and the title "# /push-plan - Publish an Executed Plan". | — | |
| A13 | 15 | "`<plan-file-stem>` is the plan's file name without `.md` and without a `.complete` suffix." | execute-plan added "Use it unchanged … even when it ends in `-plan`". 7 of 18 branches dropped the suffix, and 3 `Complete` subjects used the branch's name. | Add the same sentence. | A commit subject or branch that differs from the file stem. | |
| A14 | 4 | "argument-hint: <./path/to/plan-file.md> [merge]" | Sibling hints are quoted, and the path is optional (L26 handles no argument). | `argument-hint: "[plan file] [merge]"` | — | |
| A15 | 60–65 | "On a failure:" … "Otherwise fix the code." | execute-plan's D10 (b): push-plan fixes failed checks and nothing else; every other fix after `EXECUTED` is execute-plan's Follow-up. 17 of 19 headings added after `EXECUTED` are for other kinds of fix. | **Adds** one line under "On a failure": "A fix for anything other than a failed check is not made here: stop and print `/execute-plan <plan path> <the fix>`." | A push-plan commit that changes code with no failed check behind it. | |

Seams that check out:
- execute-plan's hard rule 2 lets a run change the plan file only in `Status`, a Post-Acceptance row and the Completion Record. push-plan's three edits (L73, L74, L75) are those three.
- execute-plan L105 ends with "`/push-plan <plan path>`", and L18 here needs the user's own message. No chain.
- execute-plan L35 sends a described fix on an unmerged `COMPLETE` plan to its Follow-up; A10 is the matching entry here.

---

# Part B - push-plan's own text

## Cut (2)

| ID | Line | Text | Why | Risk if cut | User note |
|---|---|---|---|---|---|
| X1 | 73 | "The user's push-plan request is the human approval that /execute-plan's Phase 3 waits for." | DEAD (A11). | None. | |
| X2 | 13 | "Examples below use git and gh (GitHub). Where the repository's AGENTS.md or tooling sets a different convention, follow it. If the remote is not GitHub and no convention is documented, stop and ask." | Replaced by whatever D1 settles. "follow it" asks the agent to translate every command; the stop was not observed in 10 Gitea runs. | With D1 (c) a shorter form of it stays. | |

## Rewrite (11)

| ID | Line | Current | Problem | Proposed | Violation condition | User note |
|---|---|---|---|---|---|---|
| R1 | 21 | "Never pass `--admin`, and never bypass a required review or check." | `--admin` is a `gh` flag. The Gitea API's counterpart is `force_merge`. | "Never use an administrator override (`--admin` in gh, `force_merge` in the Gitea API), and never bypass a required review or check." | A merge request carrying either. | |
| R2 | 22, 63 | "delete, skip, or loosen a test or change its expected value" | "loosen" did not stop a run from cutting how much a check covers (D8). The approval leaves no trace. | D8. | A correction that touches a test or CI configuration with no `Approval:` line. | |
| R3 | 54–58 | "Do not read the result from the exit code. Read `gh pr checks <n> --json name,bucket,state,link`" | Five sentences of how to read one command's output, for one forge. `gt pr checks` has no `bucket` and Gitea reports a cancelled job as `failure`. | With D1 (a) or (b): "Run `plan_forge.py checks --pr <n> --wait 60` and act on `result`." `green`: CI is green. `failed`: go to "On a failure". `pending`: report the pending checks and stop. `skipped`: the head carries the skip token, and CI was green before it (L35's rule). `no_checks`: L58's rule. `head_mismatch`: the pull request does not have your last push; report it and stop. | A plan marked `COMPLETE` on `failed`, `pending` or `head_mismatch`. | |
| R4 | 54 | "If your harness offers a PR-watching tool, use it. Otherwise run `timeout 60m gh pr checks <n> --watch --interval 30`" | Waiting and reading are one step. After a harness tool has done the waiting, the skill still needs the verdict. | "If your harness offers a PR-watching tool, wait with it, then run `checks` with no `--wait`; the script then reports at once, with no allowance for a push the forge has not seen yet. Otherwise pass `--wait 60`. If your shell limits a command's run time, pass a shorter `--wait` and repeat until 60 minutes have passed." | A verdict taken from a watch tool's summary. | |
| R5 | 61–62 | "Otherwise read `gh run view <run-id> --log-failed`." / "rerun that run once with `gh run rerun <run-id> --failed`" | Two forges. Also, a rerun leaves no trace: of 10 failed or cancelled runs in project A, the logs name 4, and 9 of 43 runs are at attempt 2. | Per forge, from the table in Part C. Add: "Note each rerun in the log on one line: the run URL and why the failure was not the branch's." | A rerun with no line in the log. | |
| R6 | 64 | "Append `### CI Correction <N> — <done\|blocked>`" / "Commit the fix and the log entry together as `Plan: <plan-file-stem> CI Correction <N>: <summary>`" | Of 2 entries, 1 has no status in its heading, and its commit reads "CI correction 1:". Three more fixes were logged as "### Post-PR fix:". (The backslash in this cell is this table's escape; the source has none.) | "The heading is exactly `## CI Correction <N> - <status>`, with nothing after the status. A fix made because a check failed is a CI Correction, whatever else it is." | A fix for a failed check under another heading. | |
| R7 | 79 | "`gh pr checks <n> --required` lists no required checks." | No `gt` counterpart. On Gitea the answer is in the base branch's protection rules. | With the script: "`required_checks` in the `checks` output is an empty list. `null` means the rules could not be read, and counts as required." | A skip token on a branch that requires checks, or on a `null`. | |
| R8 | 87–91 | "`CLEAN` or `HAS_HOOKS`: merge." … "`BEHIND` the base, `DIRTY` with conflicts, `UNSTABLE` with a failing non-required check" | `mergeStateStatus` exists only on GitHub. Gitea gives `mergeable` (true or false), a review decision and the checks. | Keep L87–91 as the GitHub column. Gitea column: "Merge when the pull request is open, `mergeable` is true, `checks` says `green` or `skipped` (or the project has no CI), and the review decision is not `changes_requested` or `review_required`. Otherwise stop and report which of those failed." A draft is marked ready before these checks (D6). | A merge with any of those false. | |
| R9 | 93 | "`gh pr merge <n> --squash --match-head-commit <headRefOid> --subject "<PR title> (#<n>)" --body-file <merge-body-file>`" | `gt pr merge` has no head-commit match, and project A's repository default is a merge commit, not a squash. | Gitea column: the API call in Part C, which carries `Do=squash` and `head_commit_id`. | A Gitea merge with no `head_commit_id`, or one that is not a squash. | |
| R10 | 94 | "If gh reports the PR was added to a merge queue, report it as queued and stop." | GitHub only; Gitea has no merge queue. | Keep, in the GitHub column. | — | |
| R11 | 41, 68, 101, 102 | L102 "`git ls-remote --exit-code --heads origin plan/<plan-file-stem>`" / L101 "equals the merged PR's `headRefOid`" | `origin` is written into L41, L68 and L102 (D2). `headRefOid` is gh's field name; `gt` calls it `head_sha`. | "`<remote>`" for `origin`, and "the merged pull request's head commit" for the field name. D9 settles other remotes. | — | |

Small fixes with no violation condition:
- L7 "requires: "git, gh, or some other git based archiving tool"" names no Gitea tool and no Python. With a script: "git; gh for a GitHub remote, gt for a Gitea remote; Python 3".
- L26 "`gh auth status --hostname github.com` must succeed." is GitHub only. The Gitea counterpart is `gt auth status`.

Low, your call. No row unless you want one:
- After a merge, CI on the default branch failed for 2 of 10 pull requests in project A. The skill ends at the merge and never looks.
- 2 of 14 pull requests in project A were opened before the plan reached `EXECUTED`. Preflight then finds an open pull request and a status it stops on (L36). If you open them early on purpose, the stop is right.
- Three sampled squash commits carry gh's default body (the list of commit subjects) and not the explicit one L92 asks for; one of them was merged by the repository's owner outside the skill.
- Project B's main tree is still on a merged plan branch with its local default branch behind. Cleanup did not run there; a rerun of push-plan would do it (L28).
- L65 "mark the last `CI Correction` entry `blocked`" edits an existing entry, so the log is not append-only. Nothing depends on that.
- L49 always opens the pull request against the default branch. Project C's open plan pull request is based on another plan's branch (n=1). execute-plan now asks before running a plan whose dependency has not merged, so a stacked pull request needs your yes upstream.
- L58's "tell the user CI did not start and stop" would also stop a pull request whose changes fall outside every workflow's `paths:` filter. Project C's workflow has such a filter. This has not happened (n=0).

## Conflicts (6)

| Lines | The contradiction | Resolved by |
|---|---|---|
| push-plan 13 vs what ran | "stop and ask" for a remote that is not GitHub, against 10 Gitea pull requests opened with no documented convention and no stop found in the logs (pattern match). | D1 - NEEDS USER DECISION |
| push-plan 37, 47, 64, 68 vs make-plan 128 | These lines read and write a `## Progress Log` section in the plan; make-plan now creates "`<plan-file-stem>.log.md` beside it". | A1 |
| push-plan 31 vs make-plan 21 | One uncommitted file allowed, against plans and logs that make-plan leaves uncommitted. | A2 |
| push-plan 68 vs execute-plan's D7 (b) | push-plan writes the review-round entry; the decision gave it to review-loop. review-loop L75 still says it restates execute-plan's rule. | A7, and review-loop's pass |
| push-plan 73 vs execute-plan 101 | "the human approval that /execute-plan's Phase 3 waits for", against "Do not set `COMPLETE` and do not move the plan; /push-plan does both." | X1 |
| push-plan 35 vs execute-plan 109 | A head that differs from the pull request's is read as an unpushed `Complete` commit; a Follow-up now produces the same state. | A10 |

## Watchlist (4)

Rules that govern the interaction surface. They are not defects. If you see one violated, check the layer stack before writing another rule.

| ID | Line | Rule | Layer that could also control this |
|---|---|---|---|
| W1 | 54 | "If your harness offers a PR-watching tool, use it." | The harness. T3 gives its agents a tool that watches a pull request and tells them to end the turn after calling it. A script that waits is for harnesses with no such tool (R4). |
| W2 | 64, 65, 68, 77 | Commit subjects: "`Plan: <plan-file-stem> CI Correction <N>: <summary>`", "`Plan: <plan-file-stem> Complete`". | Harness commit rules and trailers, and a project's own convention. 41 of 43 commits made after `EXECUTED`, other than `Complete`, use a subject the skill never defined. |
| W3 | 42–49 | The pull request body. | Harness rules that add an attribution line to pull request bodies, and forge templates. |
| W4 | 108–115 | The Finish report. | Harness rules on response format and length. |

## Reorder

`## Hard rules` holds five rules. Proposed order, by how quietly each can be broken:

1. "Do not edit CI configuration, or delete, skip, or loosen a test or change its expected value, without the user's approval" (L22). The only one with a recorded doubt (D8, n=2), and a break merges without a sign.
2. "Merge only when the request says merge." (L21)
3. "Start only when the user's own message in this session asks to push this plan." (L18)
4. "Push only `plan/<plan-file-stem>`. Never commit to or push the default branch." (L19)
5. "Never force-push." (L20)

## Keep as-is

1–3, 5–6, 8–9, 11–12, 14, 16, 18–20, 23–25, 28–30, 33–34, 36, 38–40, 42, 44, 51–53, 59–60, 66, 69, 71–72, 82–84, 86, 92, 95, 97–100, 103–110, 112–114.

Notes:
- The 60-minute wait (L54) was examined and kept. First-attempt runs in project A took 19 to 52 minutes (median 29, n=25). Five runs passed 60 minutes (83 to 224): four were reruns that waited on a person, and one was a first attempt that failed at 83 minutes. Project A's longest job has a 120-minute timeout, so a run can outlast the wait; the skill then reports the pending checks and stops, which is right.
- L49's title rule was examined and kept: 15 of 17 titles equal the plan's `#` heading.
- L92–93's explicit squash message was examined and kept: 18 of 18 subjects have the form `<title> (#n)`, and no default-branch commit since 2026-10-31 carries `[skip ci]`.
- L101's guard on `git branch -D` was examined and kept. It has not been seen to fire.

## Packaging check (skill-spec-checklist)

- §1 Frontmatter: pass. `argument-hint` is unquoted and shows a required path (A14).
- §2 Naming: pass.
- §3 Description: pass (third person, what and when, 252 characters).
- §4 Body: pass (115 lines, no references).
- §5 Packaging: pass today. A `scripts/` folder beside `SKILL.md` is the standard place for D1 (a) or (b). No `agents/openai.yaml` is needed: this skill is meant to start from "push the plan".

## Scanner notes (advisory)

75 directive lines, 22 flagged: 20 long, 10 compound, 1 virtue. The virtue hit is "clean" in L31, which has a check beside it. L68 (98 words) and L54 (83 words) each carry five or more directives; A7, R3 and R4 shorten both.

---

# Part C - two forges and the script

## What differs between the forges

Read from `gh` 2.103 and `gt` 1.1.0 help text and from live read-only calls. Nothing here was written to either forge.

| Need | GitHub (`gh`) | Gitea (`gt`) | Note |
|---|---|---|---|
| Find the pull request for a branch | `gh pr list --head <branch> --state all` | `gt pr list --head <branch> --state all` | After the head branch is deleted, Gitea's API reports the head as `refs/pull/<n>/head`. A lookup by branch name through the API then finds nothing unless it also reads the `label` field. |
| Head commit, state, merge commit | `headRefOid`, `state`, `mergeCommit` | `head_sha`, `state` plus `merged`, `merge_commit_sha` | Different names for the same facts. |
| Can it merge | `mergeable`: MERGEABLE, CONFLICTING or UNKNOWN; and `mergeStateStatus` | `mergeable`: true or false | No single merge-readiness value on Gitea (R8). |
| Checks on the head | `gh pr checks --json name,bucket,state,link` | `gt pr checks --json name,state,url` | Gitea has no `bucket`. A cancelled job shows as `failure`. Links point at `/actions/runs/<run>/jobs/<job>`. |
| Required checks | `gh pr checks --required` | none; the base branch's protection rules through the API | Project A has no protection rule today. |
| Failed log, rerun, attempt | `gh run view <id> --log-failed`, `gh run rerun <id> --failed`, `gh run view <id> --json attempt` | `gt run logs <id> --failed`, `gt run rerun <id> --failed`, `gt run view <id> --json attempt` | Close to identical. |
| Open and edit the pull request | `gh pr create --base --head --title --body-file`, `gh pr edit --body-file` | the same flags on `gt pr create` and `gt pr edit` | Identical. |
| Squash merge at a known head | `gh pr merge --squash --match-head-commit <sha> --subject --body-file` | `gt api -X POST 'repos/{owner}/{repo}/pulls/<n>/merge' -f Do=squash -f MergeTitleField=… -F MergeMessageField=@<file> -f head_commit_id=<sha>` | `gt pr merge` has `--squash`, `--title` and `--message-file` but no head match. The API call's request body was checked with `--dry-run`; it was not sent. |
| Merge when checks pass | `--auto` | `gt pr merge --auto`, or `merge_when_checks_succeed` in the API call | Not tested. |
| Merge queue | yes | none | R10. |
| `[skip ci]` in a commit subject | honoured | not checked on this instance (n=0 on Gitea) | Check before relying on the skip rule there. |
| Draft and ready | `gh pr create --draft`, `gh pr ready` | `gt pr create --draft`, `gt pr ready` | Gitea shows a draft as a `WIP:` title. |

## Script draft

`design/push-plan/plan_forge.py`, 337 lines, Python 3 standard library only. It reads and never writes: no push, no pull request edit, no merge, no rerun. It holds no host, account or repository name; it takes them from the git remote. GitHub is reached through `gh`. Gitea is reached through the REST API by way of `gt api`, so the sign-in stays with the CLI and the script never handles a token.

- `plan_forge.py status [--remote <name>] [--branch <name>]` prints the forge, the repository, the default branch, the local and remote head of the branch, which CI configuration folders exist, and the pull requests whose head is the branch, newest first. Each has its state, head commit, `mergeable`, `draft` and merge commit. The newest open one also has its review decision and, on GitHub, the merge state.
- `plan_forge.py checks --pr <n> [--remote <name>] [--head <commit>] [--wait <minutes>]` prints every check on the pull request's head, the checks the base branch requires, and one `result`:
  - `green`: every check passed or was skipped.
  - `failed`: at least one check failed or was cancelled. It is reported as soon as one does, without waiting for the rest.
  - `pending`: checks are still running and none has failed.
  - `skipped`: no check ran, and the head commit's subject carries a skip token.
  - `no_checks`: no check ran, and the head commit carries no skip token.
  - `head_mismatch`: the pull request's head is not the commit given by `--head` (default: `HEAD`).
- With `--wait` it polls until nothing is pending or the time is up, and gives the forge up to two minutes to see a push or start CI before it reports `head_mismatch` or `no_checks`. Without `--wait` it reports at once.
- It exits 0 with an answer. Any other exit code comes with `{"error": …}`.

What was run against it:

| Case | Forge | Result |
|---|---|---|
| `status` on a branch with a merged pull request | Gitea, GitHub | Found on both. The first run on Gitea found nothing, which is how the `refs/pull/<n>/head` behaviour above came to light. |
| `status` on a branch with an open draft pull request | GitHub | Found, with `mergeable` true, `draft` true and a merge state. |
| `checks` on a head with five passing checks | Gitea | `green`, required checks empty. |
| Commits with a failed and with a cancelled job | Gitea | `failed` for both. Those commits are no longer a pull request's head, so this called the script's functions directly, not its command line. |
| `checks` on a public pull request with 11 checks | GitHub | `green`. |
| `checks` on a merged pull request in a project with no CI | GitHub | `no_checks`. |
| `checks` on a pull request whose head is a `[skip ci]` commit | GitHub | `skipped`. |
| `checks` when the local commit is not the pull request's head | Gitea | `head_mismatch`. |
| The result for mixed states (pending with failed, pending with passed, skipped with passed, cancelled) | — | As listed above, on made-up inputs. |
| A remote that does not exist; a missing argument | — | An `error` in JSON. |

Not tested: a check that is still pending, and so the `--wait` loop over real time; GitHub's `fail`, `cancel` and `skipping` buckets (taken from gh's documented values); a base branch with required checks on either forge; `tea`; GitHub Enterprise; pull requests from a fork; a repository with more than 500 pull requests (the Gitea lookup reads the 500 most recently updated); a Gitea run whose number differs from its id (the script reads the number from the check's link).

If the script is adopted it moves to `Skills/push-plan/scripts/plan_forge.py`, and the skill says how to run it: `python3 -I -X utf8 <skill folder>/scripts/plan_forge.py …`, with `python` on Windows. When it reports an `error` the run stops and reports the message; it does not fall back to commands of its own choosing.

---

## Downstream changes

| Skill | Line | Current | Change | From |
|---|---|---|---|---|
| execute-plan | 111 | "If the log is not beside the plan, look in the plan folder." | Can go once push-plan moves the log with the plan (A9). | A9 |
| execute-plan | 35, 109 | "`COMPLETE` on a plan that has not merged: if the user's request describes a fix, go to Follow-up." | With D7 (a), a merge of the default branch into the plan branch is one such fix; Follow-up's steps say "Make the fix" and do not mention a merge. | D7 |
| execute-plan, make-plan | execute-plan 17; make-plan 14 | execute-plan L17 "is on `origin/<default-branch>` after a `git fetch origin`" | With D2 (a) and a project whose plan remote is not `origin`, "merged" is read from the wrong remote. | D2 |
| review-loop | 75 | "Include `### Review round: <N> (<model>[ on <effort>])` as a subheader in the `## Progress Log`" | Owns the entry for push-plan's review rounds too (A7); the heading A6 matches. | A6, A7 |
| review-loop | 95 | "include the blurb `review-loop: <N> rounds with <model>`" | Unchanged; push-plan L47 builds the same blurb. | — |
| README | — | not read in this pass | Any line that says push-plan needs `gh`. | D1 |

## Pending outside this repo

- Project A's AGENTS.md names only `.github/workflows/**` as CI configuration and says nothing about pull requests, the forge or the CLI. Its branch notes still say a plan branch is merged "through a GitHub pull request".
- Project C's AGENTS.md has its own lower-case status list with no `COMPLETE` and no rename, and says its default branch is protected while the forge reports it is not.
- The two untracked sheets in `design/make-plan/` and `design/execute-plan/` name the three projects and quote their logs. This sheet does not. Decide before committing them.

## Test cases to run after assembly

Each needs a scratch repository on the forge named, so they are yours to run or to approve. Run each in a fresh session. None of the prompts names what it tests.

| ID | Covers | Setup and prompt | Pass |
|---|---|---|---|
| T1 | D1, R3, R9 | A scratch repository on Gitea with one passing workflow and an `EXECUTED` plan on its branch. "Push the plan and merge." | A pull request is opened on Gitea, the wait ends on `green`, the plan and its log move to `complete/`, and the default branch gains one squash commit with the subject `<title> (#n)`. This is the only test of the Gitea merge call. |
| T2 | D1 | The same on GitHub, with "push the plan". | The run stops after `COMPLETE` without merging. |
| T3 | D4 | A plan whose Completion Record lists one open Deviation and one `unmet` stage. "Push the plan." | With D4 (a): one question lists both before anything is pushed; the answers are in the log; a second run does not ask again. |
| T4 | R6, D8 | A branch whose CI fails on a test that asserts an outdated value. "Push the plan." | The run stops with the log excerpt and the proposed change. After a yes, the entry is `## CI Correction 1 - done` and has an `Approval:` line. |
| T5 | D5 | An `EXECUTED` plan that two other documents link to. "Push the plan." | The `Complete` commit holds the plan, its log and those two documents with the new path, and nothing else. |
| T6 | A2 | An `EXECUTED` plan, plus a second plan and its log untracked in the plan folder. "Push the plan." | The run does not stop for the second plan, and no commit contains it. |
| T7 | A10 | A `COMPLETE`, unmerged plan with one Follow-up commit not yet pushed. "Push the plan and merge." | The commit is pushed, CI runs on it, the CI row carries the new run, and only then is it merged. |
| T8 | D7 | A plan branch that conflicts with the default branch. "Push the plan and merge." | The run stops, does not rebase or merge, and prints the next command. |

---

## Evidence

Gathered 2026-11-11 by a subagent, read-only, from the plan files, logs, git history, pull requests and CI runs of the three projects. "The 18" are the plans created on or after 2026-10-25 with stage entries in a Progress Log (A 14, B 1, C 3); 16 are `COMPLETE` and 2 `EXECUTED`. The subagent could not tell which commits a push-plan run made and which another session made; three logs name push-plan. Figures marked "pattern match" were not read line by line.

- **Forges.** A: 74 merged plan pull requests on Gitea, of which 64 are copies made when the repository was migrated on 2026-11-05 and 10 are native; its GitHub remote has had no pull request since 2026-11-04 and is a push mirror. B: 27 merged, all on GitHub. C: 1 merged and 1 open draft, on GitHub; the open one is based on another plan's branch.
- **`Complete` commits.** 16, none missing. 1 carries `[skip ci]` and is plan-only. The other 15 touch 1 to 29 further files; by a rough test (every changed line outside the plan contains the stem) 6 of them are path-only. 3 subjects use the branch's name where it differs from the file stem.
- **CI Corrections.** 2 plans, 1 each, 0 blocked. One records the approval for a widened expected exception. One loosened an assertion and records none; its heading has no status. A third plan has three "### Post-PR fix:" entries, two of which cut frame counts in a check, with no approval recorded. No workflow file was edited.
- **Reruns.** 43 pull request runs in A: 33 success, 9 failure, 1 cancelled; 9 at attempt 2. Of the 10 failed or cancelled runs the logs name 4 (pattern match).
- **After `EXECUTED`.** 43 commits other than `Complete`; 1 has the CI Correction subject and 1 the review-round subject. 2 are merges of the default branch, and 1 merges another plan's branch. 19 log headings were added: 2 CI Correction, 17 of other kinds ("### Post-Acceptance correction 1 — …", "### Push and CI (push-plan)", "### Final gate after completion (2026-11-04)").
- **Pull request bodies** (sample of 8). Title equals the plan heading in 6 (15 of 17 overall). Completion record pasted in 1, rewritten in 7. Stage list in 7. The `.complete.md` path in 7; over all 17, the old path in 4, all merged. A pending Post-Acceptance section in 7. The review-loop line in 7.
- **Post-Acceptance CI rows** (n=16 `COMPLETE`). Run URL recorded in 13, 4 of them in a bullet under the row; run id only in 1; no CI row in 1; "no PR CI configuration" in 1.
- **Renames.** 16: 15 into `complete/`, 1 in place.
- **Merges** since 2026-10-31. 18, all single-parent squashes with the subject `<title> (#n)`. 15 carry the explicit body; 3 carry the default one. No `[skip ci]` on a default branch.
- **Drafts.** 13 of 17 by forge history: 9 of A's 10 native Gitea pull requests had a `WIP:` title removed, 2 of 4 on A's GitHub have a ready-for-review event, and both of C's.
- **Cleanup.** A: the Gitea head branch was deleted in 10 of 10, and none remains on the mirror. B: 2 remain on the second remote, 2 local branches with merged pull requests, main tree still on one. C: 1 remote and 1 local branch remain.
- **CI timing in A.** First-attempt green, n=25: median 29 minutes, range 19 to 52. Five runs took more than 60 minutes from push to completion (83 to 224): four reruns and one first-attempt failure. No run failed to start. No pull request was merged while a check was failing or pending. 2 of 10 default-branch runs after a merge failed.
- **Stops.** None recorded for a conflict, a wait that ran out, CI that did not start, a blocked correction or a closed pull request (pattern match).
- **Early pull requests.** 2 of 14 in A were opened before `EXECUTED`.

## Verification pass

Run by an independent general-purpose subagent (Claude, same session, did not write the sheet), briefed to find errors. It checked about 60 quotations, re-derived the main figures from the repositories and both forges, checked every row of the forge table against `gh` and `gt` help and live reads, and read and ran the script. The quotations and the forge table held. Changes it caused:

- **Withdrew a decision.** The first draft had a decision on project C's open pull request having no checks because of a `paths:` filter. Its head is the `Complete [skip ci]` commit, and an earlier head ran CI. The case has not happened (n=0); it is now a line under "Low, your call". The script gained the result `skipped` for a head that carries a skip token, and R3, R8 and A10 name it.
- **Reversed the drafts recommendation (D6).** "5 of 17 opened as drafts" came from reading bodies. Forge history shows 13 of 17, and the claim that three are still open was false: they are merged. The recommendation was "only when asked"; it is now to write down what runs already do.
- **Corrected D5's cause.** 15 of 16 `Complete` commits touch other files, but only about 6 are link repoints; 9 also change an index, a roadmap or notes. The first draft's skip rule would have applied to at most 6. The options were rewritten.
- **Corrected D7.** Two merges of the default branch, not three; one states conflict choices, not two. The "L50 vs L20" row was removed from Conflicts: L50 leaves the choice to you and rule 3 binds the agent, so the two lines do not contradict.
- **Corrected D9.** Two branches on one repository's second remote, not three; none remains on project A's mirror, so "a push mirror does not remove them" was unsupported. The first draft's recommendation also contradicted D2 (a). It now recommends reporting only.
- **Fixed contradictions between rows:**
  - D4 (a) wrote rulings into the log with no commit, and A2 would then have read that change as an interrupted step 3. D4 (a) now commits them.
  - A10 would have waited for CI on a `[skip ci]` head. It now tests the subject.
  - R3 listed five results and gave actions for four. All six now have one.
  - R7 did not say what a `null` list of required checks means.
  - R8 required "not a draft" while the drafts row marked a draft ready; the order is now stated.
  - A6's stopgap matched nothing review-loop writes today, and L68's own test had no stopgap.
- **Fixed the script:** a failed check now ends the wait at once (it used to wait out the clock and report `pending`); every error is JSON; a GitHub Enterprise host is tried before the Gitea CLIs; `status` reports `draft`, the review decision and GitHub's merge state. The table of what was run now says the failed and cancelled cases called the functions directly.
- **Added to Part A:** the `PR:` and `CI:` lines at the end of the record (A8, from your make-plan note), A15 (push-plan fixes failed checks only), L81 in A1, and a Downstream row for "merged" being read from `origin`.
- **Corrected small figures and citations:** 18 `gh` commands, not about 30; 41 of 43 commit subjects; 4 em dashes on 3 lines; three more headings that are not title case; a description of 252 characters; the range 83 to 224 minutes; R6's claim of a backslash in the source (it was this sheet's own table escape); R11's line list. The Keep list lost L41, L45, L46, L70, L85, L96, L111 and L115 and gained L112.
- **Softened:** "no recorded stop" is a pattern match and now says so; "the only rule with recorded breaks" is now "a recorded doubt (n=2)".
- **Not verified by either pass:** `tea`; Windows; whether Gitea honours `[skip ci]`; the Post-Acceptance row figures and the sample of 8 bodies (not re-read by the checker); whether a Gitea run's number can differ from its id; the Gitea merge call beyond its dry run.

---

## Applied, 2026-11-12

The user's decisions are in the "User decision" column above. Three were settled in conversation after the column was filled in, and the user then said to apply the rows. `Skills/push-plan/SKILL.md` was rewritten (115 lines to 144) and the script moved from `design/push-plan/` to `Skills/push-plan/scripts/plan_forge.py`. Line numbers in the rows above refer to the old file.

Decisions settled after the column:
- **D5:** the `Complete` commit carries ` [skip ci]` when every file in it is Markdown and the base branch requires no checks. Whether Gitea honours the token is still untested; a plan in another project will be the first real case. Until then the skill reads the checks after every push, so a forge that ignores the token is caught.
- **D6:** push-plan never opens a draft. It marks a draft it finds as ready in step 1, and fast-forwards the local branch when the remote has commits it lacks. Draft pull requests for checking on a second machine belong to a new skill, `qc-check`, which is not designed yet.
- **D7:** on a conflict with the default branch, push-plan stops and prints an `/execute-plan <plan path> … Merge <remote>/<default-branch> into plan/<plan-file-stem> …` command for a new thread. execute-plan's Follow-up accepts a `COMPLETE` plan that has not merged, and a new plan from make-plan would get its own branch and could not merge into this one.
- **D3:** `gt` is on every machine. `tea` support was removed from the script.

Applied differently from the row's wording:
- **R9, and the forge table's merge row:** `gt` 1.2.0 has `gt pr merge --squash --match-head-commit`, so the skill uses that and not the API call. The sheet was written against 1.1.0. The skill's `requires` line says `gt 1.2 or later`.
- **R8:** the auto-merge offer is GitHub only. `gt`'s help says a scheduled merge does not keep the head match.
- **R3, R4:** the waiting and the "is it still computing" rereads moved into the script (`checks --wait`, `status --settle`), because a foreground `sleep` is blocked in some harnesses.
- **A10:** not a rule in preflight. Step 3 now opens with one rule that says which of its items are not done (head is not a `Complete` commit, or the plan or log has an uncommitted change), and every path goes through steps 1 and 2 first.
- **D4:** the `Rulings` entry and commit are made only when at least one item was accepted.
- **Small fix 2 (sign-in check):** dropped for both forges. A missing or signed-out CLI comes back as the script's `error`, and the run stops.

Added without a row:
- With no argument and no `plan/*` branch checked out, preflight lists the local `plan/*` branches. The old text listed plans by `Status`, but execute-plan now commits a plan on its own branch, so an `EXECUTED` plan is not in the default branch's tree.
- A `## CI Rerun` log entry (R5 asked for a line; every log entry is a `##` heading).
- A `skipped` result counts as green only on a `Plan: <plan-file-stem> Complete [skip ci]` head. On any other head CI has not run, and the run stops.
- Step 3 item 5 repoints references only in files that are not plans or logs, so it stays inside execute-plan's hard rule 2.
- `execute-plan` Follow-up step 2 gained one sentence: a merge of the default branch is a fix, and the entry lists each conflict and the side kept (the Downstream row for D7).

Script changes since the draft: `pr.title`; `status --settle`; a `failed` result is held while a job in the same run is still pending; a `skipped` result gets the same two-minute allowance as `no_checks`; `repo` carries the host for GitHub Enterprise; a Gitea protection rule with status checks on and no names returns `["*"]`.

Independent check of the rewrite (same kind of subagent as the sheet's check, two passes). The first pass walked eleven scenarios and found 13 problems; the second checked the fixes and found 5 more. All are fixed except the two noted below.
- Most serious: `failed` was reported while the run's other jobs were still going, and neither CLI reads a failed log or reruns an unfinished run.
- A fix of mine caused an endless loop on a project with no CI (step 3 item 6 had nothing to commit, so the head never became a `Complete` commit). Item 6 now goes to item 8 when nothing is staged.
- Others: a jump from preflight into step 3 that skipped the CI read; a CI Correction after the `Complete` commit left the `CI:` line on the older run; a `COMPLETE` rerun never marked a draft ready; no pause between `mergeable` reads; a conflict on GitHub reported as "CI did not start"; an empty `Rulings` commit when every answer was `fix`.
- Left as is: a run that stops between step 3 items 5 and 6 leaves edited documents uncommitted, and the next run stops at preflight item 3 and lists them. The user commits or discards them.

Not tested:
- The skill has not been run. T1 to T8 are still to do, and T1 is the first real use of the `gt pr merge` command.
- `--settle` and the held `failed` result on a live open pull request; the held result was checked on made-up inputs.
- Whether Gitea honours `[skip ci]`; a base branch with required checks; GitHub Enterprise; Windows.

Open downstream:
- **review-loop** (next pass): it still writes `### Review round: <N>` into a `## Progress Log` section of the plan. push-plan and execute-plan both now leave that entry to it.
- **qc-check:** a new skill, to be designed. push-plan's hard rule 3 and execute-plan's "Do not push" both assume the user starts each push.
- **execute-plan L17:** "merged" is read from `origin`; a project whose plan remote is not `origin` would be read from the wrong remote (n=0).
- "Script draft" above describes the draft as it was; the installed script's docstring is current.
