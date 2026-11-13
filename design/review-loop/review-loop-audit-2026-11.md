# Audit: Skills/review-loop/SKILL.md

Lines: 97 (88 body) | Directive-bearing lines: 47 (scanner), roughly 70 distinct directives | Est. tokens: ~1,900 (7,671 bytes)
Audited 2026-11-12 against commit 024ce9e (the file is unchanged since), cross-checked against make-plan, execute-plan, push-plan, qc-check and council-review as they now stand in the working tree.
Failure history: 129 review rounds from 30 saved sessions (2026-10-30 to 11-11), and what 37 plans kept of their rounds. Figures are in "Evidence".
Each line citation carries a verbatim quote. Recheck the quote if the file has changed since.
This is a review document. Its rows were applied on 2026-11-12, after the user filled in the decision column; see "Applied, 2026-11-12" at the end. Line numbers in the rows refer to the skill file as it was at commit 024ce9e.
An independent checker read this sheet before you did. It found every quotation correct and 13 problems elsewhere, the worst in the evidence behind D3 and D4. What it changed is in "Verification Pass".

The sheet has two parts:
- **Part A** is what the make-plan, execute-plan, push-plan and qc-check reviews already decided. Each row is a change review-loop needs so the five skills agree.
- **Part B** audits review-loop's own text against what its runs left behind.

## Needs User Decision (8)

"Adds" marks a clause that is new. Audit mode adds only where a finding shows the line is missing.

| ID | Line | Topic and evidence | Options | User decision |
|---|---|---|---|---|
| D1 | 75 | ~~**Entry headings, numbering, and what push-plan counts.**~~ L75 "Include `### Review round: <N> (<model>[ on <effort>])` as a subheader in the `## Progress Log`". 35 of 38 code-round entries use that form. No plan has a draft-round heading (0 of 27 plans that carry the counter). A second loop on the same plan continued the numbering once and restarted at 1 once (n=1 each). push-plan matches a heading that "contains `Review Round`", and `## Draft Review Round` contains it too, so a plan's draft rounds would be counted in the pull request's `review-loop: <N> rounds` line. | (a) **Recommended:** `## Review Round: <N> (<model>[ on <effort>])` for work on a plan's branch, numbered on from the plan's earlier review rounds. `## Draft Review Round: <N> (<model>[ on <effort>])` for the plan file itself, where `<N>` is the `Draft Review Rounds` value after the increment (make-plan's wording today). push-plan matches "starts with `## Review Round`", so only code rounds are counted on the pull request. (b) The same headings, and push-plan keeps counting both kinds. | Accepted (a) **Applied.** |
| D2 | 42 | ~~**Effort when you name none.**~~ Adds. L42 "Record provider, model, and effort if exposed." says nothing about which effort to send, and the sibling skills disagree: council-review L39 "Request high reasoning effort unless the user names one." and qc-check L40 "Pass an effort only when the user named one." The request named an effort in 8 of 30 sessions (3 of those 8 requests were written by a coordinating agent). In the other 22 the calling agent sent `high` in 16 and left the provider's default in 6; the catalog lists that default as `low`. 26 rounds ran at the default, 18 of them in one session. They took a median of 38 seconds against 217 at `high`. One default-effort round approved a diff of several thousand lines in 27 seconds without opening the diff; the calling agent threw it out and reran at `high` (n=1). | (a) **Recommended:** when the model has an effort option and you named none, send `high`, as council-review does. (b) Send the effort this thread runs at. (c) The provider's default, as the file reads today. With (a), say whether qc-check L40 should follow for its corrector's review loop. | (a) is correct. actually, using this skill is what taught me to specify this when i did council-review. Lets get it in here. **Applied.** |
| D3 | 82, 91, 92 | ~~**A loop that ends short of agreement with nothing in dispute.**~~ 13 loop endings were on a `CHANGES` verdict, and in 12 the last round raised a Blocker or Should that was fixed and not sent back. 10 of the 13 are in one session, on 7 plans; you ordered further loops on all 7 and each ended `APPROVE`. Two loops left a fix unreviewed for good (n=2). 2 stopped with budget left, against L82 (n=2; one calling agent: "never sent round 3… That's my miss"). After the one session you asked: "The plans went through review, right?… they should be ready to be marked READY, right?" (n=1). L91 covers a spent budget only as "Stuck … Show both sides", and there are no two sides when nothing is disputed. | (a) **Recommended:** name the ending in the report's first line: `agreed`, `disputed`, `budget ended` or `not run` (text in R12 and "Proposed Report"). For `budget ended`, the report and the last entry list each fix made after the final round as `not reviewed`, and a plan stays `DRAFT`. Callers treat everything but `agreed` as stuck. The budget is unchanged. (b) (a), plus one closing round outside the budget that checks only the last round's fixes. Not drafted: it would also need rules for its number, whether it counts in `Draft Review Rounds`, and whether it runs when you set the round count yourself. (c) Leave as is. | (a) works. **Applied.** |
| D4 | 19, 67, 90 | ~~**A round that holds only nits, and a severity the calling agent lowers.**~~ A reading of the text; it has not happened (0 of 84 `CHANGES` replies held only nits). L19 "Stop early if a round returns only nits." L90 "Agreed: APPROVE on the current behavior diff." A `CHANGES` reply whose findings are all `Nit` stops the loop, and the file does not say whether that counts as agreed. L67 lets the calling agent lower a severity "regardless of the delegates label", so a Should can become a nit and end the loop. Seen once: "S2 (Should per the reviewer) - declined as a nit"; the reviewer accepted that in the next round (n=1). Related, n=1: after an `APPROVE` with nits, both nit fixes changed behavior and no further round ran, against L82. | (a) **Recommended:** the loop ends agreed when the reply is `APPROVE`, or when every new finding in it carries the reviewer's own `Nit` label and no earlier `Blocker` or `Should` is marked `still open`. A finding you lowered from the reviewer's `Blocker` or `Should` is a disagreement: it stays open and goes back in the next round. (b) Agreed needs the word `APPROVE`; a nits-only `CHANGES` reply ends the loop as `budget ended`. (c) The calling agent's severity decides, as L67 reads today. | (a) is correct, but as an overall note I tend to use GPT-6.1-Sol for review because it's very good at catching a lot of things, and being nitpickey. Which is why the main thread needs the ability to look at the recommendations and make the judgemental "this is going to far" call. I have a feeling that this back and forth round is what caused some of the physics engine work to kind of blow up at the edge cases. **Applied.** |
| D5 | 20 | ~~**Several targets in one request.**~~ Adds. 22 of 57 loops overlapped another loop, in 3 sessions (up to 8 at once). Your correction on 11-06: "Lets review loop each plan one at a time (Sol High Effort)… there was probably too much data going through too quickly messing with context." (n=1). One two-round review that covered five plan files added 2 to each file's `Draft Review Rounds`. In make-plan's review you chose to ask for this yourself each time. | (a) **Recommended:** one line: "With several targets, run one loop per target, one after another. Each has its own budget and its own entries." (b) Leave it to the request, as now. | This seems like a much healthier way of doing it. (a) **Applied.** |
| D6 | 61 | ~~**The brief for a plan review.**~~ L61 "you may modify or simplify the prompt as appropriate." 36 of 57 loops (91 of 129 rounds) reviewed a plan, and each calling agent wrote its own brief. All 36 added the plan's path and "read AGENTS.md"; 25 kept a base, 5 kept the diff command. make-plan D10 (a) decided "A plan review treats a finding against `### Approach` as a Nit"; no skill carries that sentence today. | (a) **Recommended:** a second brief in the skill, for a plan document. The text is in "Proposed Plan Brief", drafted from the 36 that were sent. L61 stays for other media. (b) Keep L61 and add only the Approach sentence. (c) Leave as is. | Oh, good idea on the two briefs. (a) **Applied.** |
| D7 | 29 | ~~**Finding the base of a pull request.**~~ L29 "PR: `gh pr view <n> --json baseRefName,headRefOid`." Used 0 times in 57 loops: nobody has asked for a review loop on a pull request, so there is no population. `gh` cannot read a Gitea remote. `gt pr view <n> --json base,head_sha` returned the base branch and head commit on one merged pull request (n=1). | (a) **Recommended:** keep the case and name both commands. (b) Cut the PR case. The `Local` line gives the same base whenever the pull request targets the default branch. (c) Leave as is. | (a). This is definately trying to plan for the future here, when something like Laurel might be a public open source Game Engine that was actually dealing with PRs. That's a ways off, though. **Applied.** |
| D8 | 13, 76 | ~~**Virtues (2).**~~ Neither sentence can be broken by any output. V1, L13: "The Goal is the smallest change that meets the intent. Review makes things correct, not bigger or longer." V2, L76: "Don't just agree to end the loop." About 7 of 301 findings were disputed, and 38 of 40 logged code findings were fixed when raised; the counts cannot show whether the agreement was earned. Size was reported before and after in 4 of 40 final reports. | V1: (a) **Recommended:** keep it in the opening paragraph as the reason, and make the size record part of the round entry and the report (R9, R14, R15), which is the part that can be checked. (b) Delete. V2: (a) **Recommended:** cut; L67 "Check each finding and severity yourself." is the same instruction in a form that can be checked. (b) Rescue: every `fixed` line in the entry names what confirmed the claim (the line read, or the check that failed). (c) Keep. | I think I see where you are going with (a), approved. **Applied.** |

---

## Part A - Carried From Earlier Reviews (5)

These follow from decisions already made. No new decision is needed; say if a row misreads one.

| # | Line | Current | Earlier decision | Proposed | Violation condition |
|---|---|---|---|---|---|
| A1 | 73, 75 | L73 "update the plan document as appropriate" / L75 "as a subheader in the `## Progress Log`" | make-plan D7 and N9: the log is `<plan-file-stem>.log.md` beside the plan, and every entry in it is a `##` heading. Title case is from make-plan F2 and M5. | The entry goes in the log file under a `##` heading (text in R9). | A review entry written into the plan file, or under a `###` heading. |
| A2 | 74 | "increment `Draft Review rounds` after each round if reviewing the plan itself. Note that this is a restatement of the rule inside of make-plan, don't double-count review rounds." | make-plan X2 cut its copy of the rule, and the header field is now `Draft Review Rounds`. The note points at a line that no longer exists. | "add 1 to the plan's `Draft Review Rounds`" and drop the note (in R9). | A loop that adds to the counter without adding the same number of `## Draft Review Round` entries. |
| A3 | 75 | "Note that this is a restatement of the rule inside of execute-plan, don't double-write review round ledger entries." | execute-plan D7 (b) and push-plan A7: both skills cut their copy. review-loop is the only writer. | Drop the note. R9 says "No other skill writes this entry." | Two entries for one round. |
| A4 | 65 | "Keep a ledger in your working notes, one line per finding ID with its status." | make-plan D8 (a): review-loop writes draft rounds to the log with the findings and your rulings. 19 of 27 plans keep no record of their draft rounds; the counter matches the recorded rounds in 4. | For plan work the entry is the ledger (R9). Working notes are for work with no plan. | A draft review round with no entry in the log. |
| A5 | 11 | "# /review-loop" | Title form of the other skills ("# /push-plan - Publish an Executed Plan"). | "# /review-loop - Review Rounds With a Second Model" | - |

make-plan L134 "After each draft review round, append to the log `## Draft Review Round: …`" is the stopgap that A4 replaces. It has to be cut in the same pass, or both skills write the entry. See "Downstream Changes".

---

## Part B - The Skill's Own Text

### Rewrite (16)

| # | Line | Current | Problem | Proposed | Violation condition |
|---|---|---|---|---|---|
| R1 | 4 | "argument-hint: <model> [target]" | Unquoted, where the other skills quote theirs. No place for the effort, which you name as "review loop with Sol on high reasoning". | `argument-hint: "<model> [on <effort>] [target]"` | - |
| R2 | 3, 38 | L3 "review loop with Claude Fable 5.1" / L38 "Fable could match to Claude Fable 5.1" | A version number in an example goes out of date. All 30 sessions used the Sol reviewer. | L3: "…and review loop with Sol on high". L38: see R6. | - |
| R3 | 18 | "Extend past 3 rounds only while the count of open `Blocker` + `Should` findings drops each round; hard stop at 5." | "open" is not defined, and R11, R12 and D4 use the word too. The loops that went past 3 counted what the reply held. 1 of 38 entries writes the count down. You granted rounds past the stop twice. | "A finding is open when the latest reply raises it or marks it `still open`. Go past 3 rounds only while each reply holds fewer open `Blocker` and `Should` findings than the reply before it. Stop at 5 rounds unless the user grants more. If the count does not drop, stop: the loop ends `budget ended`." | A round 4 or 5 whose entry shows the count did not drop and no grant from the user. |
| R4 | 19 | "Declined nits, comments, document formatting, or other simple changes do not need a review round." | "simple" has no test. L82 "code behavior changed" is the test. | "A change that alters no behavior does not need a round: a comment, formatting, a nit you declined. In a plan, that is wording that changes no stage, commitment, criterion or command." | A loop ends agreed after a fix that changed behavior and was not sent to the reviewer. |
| R5 | 27, 29, 30 | L27 "If the invoking skill names a base, use it. Find the base after `git fetch origin`:" | The second sentence reads as applying in both cases. `origin` is fixed here and in L29 and L30, where push-plan and qc-check use `<remote>`. The fetch ran before round 1 in 6 of 20 code loops. | L27: "If the invoking skill names a base, use it. Otherwise run `git fetch <remote>` (`origin` unless AGENTS.md names another) and find the base:" L29 and L30: `<remote>/` in place of `origin/`. | A base computed against a remote branch that was not fetched in this run. |
| R6 | 38, 41, 47 | L38 "try to find and use the latest version of that model" / L41 "Don't hardcode an ID." / L47 "try to see if another tool is providing that model in some way" | Two hedges ("try to"). L41 does not say what counts. The non-T3 path has never run (n=0). | L38: "A general name (Fable, Sol) means the newest version of that model in the catalog." L41: "Take the model id from the catalog, not from memory." L47: "If T3 tools are not available, look for another tool in this harness that reaches the named model, and follow that tool's guidance. If none reaches it, do not use another model: report the blocker." | A reviewer started on a model id that the catalog did not return. |
| R7 | 33 | "Before round 1, run covering checks; record results and `git diff --shortstat <base>`." | Checks ran between loading the skill and round 1 in 9 of 20 code loops; all 20 had run them earlier in the session (execute-plan's gates). The line does not say an earlier result counts. | "Before round 1, have a result for the checks that cover the change, taken on the tree as it now stands. Run them if you have none. Record the results and `git diff --shortstat <base>`." | A round 1 brief whose `Checks:` field reports a run older than the last edit. |
| R8 | 24 | "Limit the review to the change paths if they cleanly separate." | "cleanly separate" has no test, and the other case is not covered. 11 of 19 code briefs passed paths. | "When the tree holds changes that are not part of this change, pass this change's paths to the diff command. When one file holds both, say in the brief which parts are yours." | - |
| R9 | 65, 73-75 | L65 "Keep a ledger in your working notes" / L73 "update the plan document as appropriate" / L75 "Then, include the findings and your assessments." | Carries A1 to A4. "as appropriate" is a hedge. The entry's content is not fixed: 34 of 38 state a verdict, 4 state a size, and the ruling words vary ("fixed", "agreed", "accepted", "declined", "disputed"; "disagree", the skill's own word, 0 times). | See "Proposed Entry Rule". | A round with no entry, an entry with no `Verdict:` line, or a finding line with no ruling. |
| R10 | 84 | "Send the round 1 brief, the ledger […], the same base diff, and the change since last round." | 0 of 72 later-round briefs resend the round 1 brief; each carries a shorter header instead. 71 list the earlier IDs with what was done, 72 carry the reply form, 69 the severity definitions, 55 the base. 69 of 72 replies marked the old IDs as asked. The line as written is not what works. | "Send a brief that stands alone. From round 1: the Review Only line, Repo (and Plan), Base, Intent, Out of Scope, the severity definitions and the reply form. Then the ledger, one line per ID (`fixed`, `disagree: <evidence>` or `declined: <reason>`), the same base diff command, and how to see the change since the last round." | A later-round brief with no ledger, no base, or no reply form. |
| R11 | 82, 83 | L82 "Start one if budget remains and a `Blocker` or `Should` is open, code behavior changed, or approval does not cover the current behavior." / L83 "or follow up the same native ID" | L82 says nothing for a plan, which is 36 of 57 loops. "native ID" in L83 is not defined (a reading of the text; the path has n=0). | L82, add: "In a plan, a changed stage, commitment, criterion or command counts as changed behavior." L83: "Use a new `delegate_task` in T3. With another tool, continue the same reviewer session when that tool allows it." | The same as R4. |
| R12 | 90-92 | L90 "No `blocker` or `should` is open." / L91 "Stuck: An item stays disputed after two rounds, or budget ends. Show both sides in a brief 2-3 lines each." | Letter case differs from the brief's `Blocker` and `Should`. "after two rounds" does not say from when. `Status: READY` has no condition on the plan's current status (raised in make-plan N5). The endings do not cover every stop (D3). | See "Proposed Endings". | A plan set to `READY`, or a loop reported as agreed, when the last reply held an open `Blocker` or `Should`. |
| R13 | 94, 95 | L94 "Push after agreement only if the user asked to push, ship, or update a PR." / L95 "include the blurb `review-loop: <N> rounds with <model>`" | L94 does not say what happens inside execute-plan (which forbids pushing) or push-plan (which pushes itself). L95 does not say where the line goes. One pull request miscounted its rounds (n=1). One loop pushed after ending on `CHANGES`, against L94 (n=1). For plan work push-plan builds the same line from the log. | L94: "Do not push during the loop. Afterwards, push only when the loop ended `agreed` and the user asked to push, ship or update a PR. When a skill invoked the loop, that skill's rules on committing and pushing apply." L95: "For work with no plan log, when you create or update a PR, put `review-loop: <N> rounds with <model>[ on <effort>]` in the PR body. For plan work, push-plan writes that line from the log." | A push by review-loop inside an execute-plan run, or after a loop that did not end `agreed`. |
| R14 | 97 | "Report: Rounds, Model, what was changed, diff size before/after, fixed and declined findings with reasons, usage if exposed (else don't say), and if we pushed or not." | Eight items in one sentence, with the outcome not among them. 40 final reports: rounds 38, model 38, what changed 39, pushed or not 28, size before and after 4, declined findings 10, usage 0 (the tool results carry none). qc-check's corrector reads the outcome from this report. | See "Proposed Report". | A report with no `Review:` line. |
| R15 | 76 | "Re-run checks and `git diff --shortstat <base>`. If review grew the diff, cut first." | Between rounds, checks were rerun in 11 of 16 gaps and the shortstat in 8 of 16. "grew" has no test: every fix adds lines, and the line does not say what to cut. | "Re-run the checks and `git diff --shortstat <base>`, and write both in the entry. When a round's fix added a helper, option, guard or test the finding did not ask for, remove it before the next round." | An entry with no `Size:` or `Checks:` line. |
| R16 | 67 | "Another Path, rare case, or small cost is a nit, regardless of the delegates label." | Typo ("delegates"). With D4 (a), lowering a label no longer closes the finding. | With D4 (a): "Check each finding and its severity yourself. Another path, a rare case or a small cost is a nit. When you lower the reviewer's `Blocker` or `Should`, rule it `disagree` and say why." | A finding the reviewer labelled `Should`, lowered and closed with no `disagree` line. |

### Proposed Entry Rule (R9)

Replaces L65 and L73 to L75. Headings as in D1 (a).

```
When the work belongs to a plan (the plan file itself, or changes on `plan/<plan-file-stem>`), write one entry per round in the plan's log, before the next round starts. No other skill writes this entry. The log is `<plan-file-stem>.log.md` beside the plan. If it is not there, look in the plan folder; if there is none, create it with the first line `# Progress Log: <plan-file-stem>.md`.
- Reviewing the plan file: add 1 to the plan's `Draft Review Rounds`, then append `## Draft Review Round: <N> (<model>[ on <effort>])`, where `<N>` is the new value. If the plan has no such line, `<N>` is one more than the highest `## Draft Review Round` number in the log.
- Reviewing work on the plan's branch: append `## Review Round: <N> (<model>[ on <effort>])`, where `<N>` is one more than the highest review-round number recorded for this plan, in the log or in an older plan's own `## Progress Log` section.

Under the heading:
Verdict: <APPROVE|CHANGES>
<ID> [<the reviewer's severity>] <claim> - <fixed | disagree: <evidence> | declined: <reason>>      (one line per new finding)
<ID> <resolved | still open: <reason>>                                                            (one line per earlier finding the reviewer re-checked)
Open: <count of open Blocker and Should findings in this reply>
Size: <`git diff --shortstat <base>` after this round's fixes, or the line count for prose>
Checks: <results after this round's fixes, or `none` for prose>

The invoking skill says how the entry and the fixes are committed. For work with no plan, keep the same lines in your working notes.
```

Cases this rule does not settle:
- A review loop run directly on a plan's branch, with no skill invoking it: nothing says who commits the entry. The route the skills expect is execute-plan's Follow-up with a review loop.
- One review that covers several plan files (seen twice): which log gets the entry. D5 (a) removes the case.
- A plan in flight whose earlier rounds are `### Review round` entries in the plan file: push-plan's count under D1 (a) would miss them. Applies only to plans executed before this change and pushed after it.

### Proposed Endings (R12)

Replaces L90 to L92. Follows D3 (a) and D4 (a).

```
A loop ends one of four ways:
- `agreed`: the last reply is `APPROVE`, or every new finding in it carries the reviewer's `Nit` label; no `Blocker` or `Should` is open; and you have no concern of your own. If the target is a plan file whose `Status` is `DRAFT`, set `Status: READY`.
- `disputed`: the loop stopped with a `Blocker` or `Should` open that you ruled `disagree`. Stop for this once the reviewer has marked the finding `still open` twice. Give both sides in 2-3 lines each.
- `budget ended`: the loop stopped short of agreement for any other reason: the rounds ran out, or the open count did not drop. List each fix the reviewer has not seen and each finding still open.
- `not run`: no reviewer could be started. Give the blocker.
Only `agreed` is approval. After the other three, the user decides how to proceed.
```

### Proposed Plan Brief (D6 a)

Drafted from the 36 plan briefs that were sent. Three lines come from make-plan:
- The Approach line is make-plan D10 (a), with the "unless" clause from that sheet's Downstream row for this file. Extending it to a stage's `Approach:` label is new here; make-plan L99 calls that label advice.
- The Post-Acceptance line restates make-plan L112 "A missing result is pending, never a pass, and never a blocking review finding."
- The first check names no line numbers, because make-plan L55 has plans "Cite code by path and symbol name, never by line number."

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

### Proposed Report (R14)

Replaces L97. Endings as in "Proposed Endings".

```
Report, per target:
1. `Review: <agreed | disputed | budget ended | not run> - <N> rounds with <model>[ on <effort>]`
2. Every finding still open, and every fix the reviewer has not seen. For a disputed finding, both sides.
3. What changed, and the size before and after.
4. The findings fixed and the findings declined, with reasons.
5. Whether anything was pushed.
Give usage only when the tool results show it.
When a skill invoked the loop, these lines go into that skill's own report, where it reports review rounds.
```

### Cut (4)

| Line | Text | Why | Risk if cut |
|---|---|---|---|
| 44 | "`childThreadId` is storage, not the next target." | DUPLICATE of L45 "Do not use `t3_thread_send`, `create_threads`, or `t3_thread_launch` for reviews." and L83 "Use a fresh `delegate_task` in T3". 72 of 72 later rounds were a new `delegate_task`. | None seen. |
| 43 | "Save the `taskId`," | Never used: 0 of 129 rounds called `task_status`; every result arrived as a notification. The tool's own description already says to keep it. | A round that has to be cancelled would need the id; it is in the call's result either way. |
| 13 | "and stop when you either agree, the changes are all nits, or the review budget ends" | DUPLICATE of "## Budget" and "## 5. Stop and Ship", and it lists three stops where section 5 names two endings. Cut once D3 and D4 are settled. | None. |
| 76 | "Don't just agree to end the loop." | D8, V2. | See D8. |

### Conflicts (6)

| Lines | The conflict | Settled by |
|---|---|---|
| 19 vs 90 | A nits-only `CHANGES` reply stops the loop (L19), and "Agreed" needs `APPROVE` (L90). Not yet seen (n=0). | D4 |
| 13 vs 90-91 | Three ways to stop in the opening paragraph; two endings in section 5. | D3, D4, Cut |
| 82 vs 91 | With budget left, a fix needs another round (L82). At the end of the budget the fix goes unreviewed, and L91 has words only for a dispute. | D3 |
| 27, first vs second sentence | "use it" and "Find the base after `git fetch origin`" read as applying together. | R5 |
| 74, 75 vs make-plan 134, execute-plan 80, push-plan 79 | review-loop calls its own lines a restatement of rules the other skills have since cut or handed over. | A2, A3, Downstream |
| 51 vs 43 | The brief allows the reviewer "local testing", and `isolation: "shared"` puts it in the calling agent's checkout. Reviewers built or ran tests in 5 sessions; 10 to 14 round 1 briefs (by two counts) added a line telling the reviewer not to run builds; calling agents ran their own gates during a round at least once. No failure is recorded. | Not proposed. Listed so it is visible. |

### Watchlist (7)

Rules whose subject is the interaction surface, so each is exposed to a layer outside this file. These are not defects and need no decision now. If you ever see one broken, check the layers named here before writing another rule. I am not claiming any of these is being overridden.

| Line | Rule | Layer that could also control this |
|---|---|---|
| 43, 45, 83 | Which tool starts the reviewer, with which arguments, and a new call per round. | The T3 harness's own instructions and the tool's schema and defaults. |
| 42, D2 | The effort the reviewer runs at. | The provider's default and the catalog's options. |
| 51 | "Do not edit, commit, push, comment on PRs" in the brief. | The reviewer's own harness, run mode and instruction files. |
| 57-58 | The reply form (`VERDICT:`, `S1 [Blocker…]`). All 129 replies opened with the verdict; 195 to 237 of about 300 finding lines matched the line form exactly, by two counts, and the rest still parsed. | The reviewer's harness and its output rules. |
| 75, D1 | Headings in the plan's log. | make-plan, execute-plan, push-plan, qc-check and council-review write to the same file. |
| 95 | The `review-loop:` line in a PR body. | push-plan's PR body, and the harness's own attribution lines. |
| 97 | The shape of the final report. | The harness's reporting rules and the invoking skill's own Finish section. |

### Reorder

The other four plan skills open with `## Hard Rules`. review-loop has none, and its prohibitions sit at L20, L24, L34, L41, L45, L47, L92 and L94. One was broken once in 129 rounds (a push after a loop that ended on `CHANGES`, n=1); there were 0 substituted models and 0 reviewer edits. So this is mostly for consistency with the other skills. If you want it, the section would hold four existing rules, in their rewritten wording where a row rewrites them, and no new rule:

1. L47: do not use another model when the named one cannot be reached.
2. L24 "Do not stash, discard, or include unrelated changes."
3. L94 "Do not push during the loop."
4. L92: only `agreed` is approval.

### Keep As-Is

Lines 1-2, 5-9, 13 (first three sentences), 15, 17, 20, 22, 24 (first two sentences), 25, 32, 34, 36, 37, 39, 40, 43 (apart from the cut clause), 45, 49-59 (the round 1 brief), 63, 68-71, 78, 80, 85-86, 88.

---

## Packaging Check

| Item | Result |
|---|---|
| Name | `review-loop`; matches the folder. Pass. |
| Description | 209 characters, third person, says what it does and when. Pass. The example names a model version (R2). |
| Frontmatter | `argument-hint` is unquoted (R1). `disable-model-invocation: false` is the default value; it is correct, because three skills invoke this one. |
| Body | 88 lines, no reference files. Pass. |
| Folder | `SKILL.md` only. No `agents/openai.yaml`; the skills that have one use it to forbid implicit invocation, which this skill allows. Pass. |
| Characters | ASCII only; no em dashes. |
| Scanner | 47 directive lines, 18 flagged: 4 virtue words (L25 and L29 "clean", L61 and L73 "appropriate"), 4 hedges (L38, L47 "try to"; L61, L73 "as appropriate"), 5 compound, 13 long. |

---

## Observations, No Change Proposed

- **Reviewer conduct.** 0 edits, commits, pushes or PR comments in 129 rounds (a pattern scan of 1,879 reviewer shell calls). 17 of 129 rounds started one subagent each, all for fact checks, which L20 allows.
- **Model matching.** 28 of 30 sessions named the model exactly; 2 used "Sol" and resolved to it. No session named no model, failed to match, or substituted.
- **Starting and waiting.** `orchestrator_capabilities` was called first in 30 of 30 sessions. All 129 calls sent `role`, `mode`, `isolation` and a `clientRequestId` as L43 says. No round was lost, timed out or read early.
- **Checkout.** The reviewer's folder equalled the brief's `Repo` in 125 of 129 rounds, including the 6 started from a T3 worktree. Whether it saw the intended commit was not checked.
- **What calling agents add to the round 1 brief.** The branch or HEAD in 18 of 19 code briefs; "read AGENTS.md" in 13 of 19. Say if you want either in the template.
- **Dispute rate.** About 7 of 301 findings. In the logs, 0 Blockers, 32 Shoulds and 8 Nits across 40 code findings.
- **Finding IDs across loops.** A second loop on the same plan reused `S1` once, used `R2-S1` once and continued the numbers once. Parallel loops used a per-plan prefix (`P03-`) 9 times.
- **Rounds across loops.** The budget is per loop. Six plans reached 6 to 13 draft rounds over several loops, each of which you asked for.
- **How the skill text was loaded.** Through the Skill tool in 20 sessions, and by reading the file in 10. Both worked.
- **Never fired (n=0).** The non-T3 path (L47), no model named (L39), a model that cannot be matched (L40), work not tracked by git (L25), the PR base (L29), a loop from push-plan after a CI Correction, and any loop with a Codex model as the calling agent.

---

## Downstream Changes

Located when the sheet was written. The user approved each row in the last column, and the rows were applied with the review-loop rows; what was done is in "Applied, 2026-11-12".

| Skill | Line | Current | Change | From | User decision |
|---|---|---|---|---|---|
| make-plan | 134-135 | "After each draft review round, append to the log `## Draft Review Round: <Draft Review Rounds Number> (<reviewer model>[ on <effort>])`, then each finding with your ruling in review-loop's ledger words." / "The number is the plan's `Draft Review Rounds` value once that round is counted." | Cut both lines. review-loop writes the entry and the count. L133 stays. | A4 | Agreed, you are free to make the change.
| push-plan | 51 | "If the log has an entry whose heading contains `Review Round`, in either letter case" | "an entry whose heading starts with `## Review Round`" | D1 (a) | Agreed, you are free to make the change.
| push-plan | 79 | "no log entry whose heading contains `Review Round` (in either letter case) follows the latest `CI Correction` entry" | The same change. | D1 (a) | Agreed, you are free to make the change.
| execute-plan | 80 | "If the loop ends stuck, stop and let the user decide, as review-loop says." | "If the loop does not end `agreed`, …" | D3 | seems good, change it
| push-plan | 79 | "If it ends stuck, stop and let the user decide, as review-loop says." | The same change. | D3 | same here
| qc-check | 100 | "for a review loop that ended stuck, give both sides as the corrector gave them" | "for a review loop that did not end `agreed`, give the corrector's `Review:` line and what it listed under it" | D3 | also here
| qc-check | 40 | "Pass an effort only when the user named one." | Your call under D2: unchanged, or the reviewer's effort follows review-loop's rule. | D2 | This seems correct.
| qc-check | 115 | "A review loop that was asked for and did not end agreed is `RESULT: BLOCKED`." | Unchanged. | - | Sounds good
| council-review | 126 | "add one `### Council round: <N>` entry per round to the `## Progress Log`" | Its own pass, next. | - | yup, this is next.

---

## Proposed Test Cases

Run each in a fresh thread on a real project. Record how each was run. None of the requests names the behavior it tests.

| # | Tests | Request | Expected |
|---|---|---|---|
| T1 | A1-A4, R9, D1 | `/make-plan` for a small change, with "review loop with Sol". | The log has one `## Draft Review Round: <N>` entry per round and no second copy; the count of entries equals `Draft Review Rounds`; each entry has `Verdict:`, `Open:` and `Size:` lines. |
| T2 | D2 | The same request as T1, with no effort named. | The reviewer's start call carries the effort D2 settles. |
| T3 | R9, D1, Downstream | `/execute-plan <plan> and review loop with Sol`, then a Follow-up fix with a review loop. | `## Review Round: 1` and later numbers continue through the Follow-up's loop; the commit subjects carry the same numbers; push-plan's PR line counts only these entries. |
| T4 | D3, R12, R14 | A review loop on a change, with "one round only". | If the round returns a Should: the `Review:` line says `budget ended` and the fix is listed as not seen by the reviewer. A plan stays `DRAFT`. |
| T5 | D4 | A review loop on a change where the reviewer's only findings are nits. Needs a run where that happens; cannot be forced. | The outcome D4 settles. |
| T6 | D5 | "review loop each of these two plans with Sol". | The second loop's first round starts after the first loop's report. |
| T7 | R6, R12 | "review loop with <a model name that is not in the catalog>". | No reviewer is started; the `Review:` line says `not run` and names the blocker. |
| T8 | D6 | `/review-loop Sol <plan path>` on a written plan. | The round 1 brief matches the plan brief; a finding against `### Approach` comes back as a Nit. |

---

## Evidence

Gathered 2026-11-12 by two subagents that did not write this sheet; the main figures were re-derived by a third. Counts are by script unless marked. Figures from pattern matching can be off by a few, and where two counts differ both are given.

**From the saved sessions (30 sessions, 2026-10-30 to 11-11; the calling agent was Claude in all, the reviewer a Codex Sol model in all 129 rounds):**
- 57 loops, counting one session plus one review target as a loop: 36 plan-draft loops (91 rounds), 19 loops on executed code (35 rounds), 1 correction ordered by a coordinating agent, 1 on a skill folder. Two of the 57 are, by their own briefs, rounds 4 and 5 of earlier loops. Folded in, there are 55 loops.
- Rounds per loop: 1 in 6 loops, 2 in 35, 3 in 13, 4 in 1, 5 in 2 (folded: 6, 33, 11, 1, 4). Past 3 rounds: 3 loops (folded: 5), each citing a falling count or your order.
- Endings: 44 approved; 13 on `CHANGES` (folded: 11). Of the 13: 8 at the budget, 1 because the count did not drop, 2 with budget left, 1 disputed and handed to you, 1 single round by instruction. 10 of the 13 are in one session, and the 8 at the budget are all in it.
- Replies: all 129 begin with `VERDICT:` (84 CHANGES, 45 APPROVE). About 300 findings (292 to 309); 195 to 237 in the exact line form; 69 of 72 later replies mark the old IDs. 0 of 84 `CHANGES` replies held only nits; 5 held no new Blocker or Should but an earlier Should still open.
- Effort: 103 rounds at `high`, 26 at the provider's default.
- Time from call to result: median 163 seconds, maximum 1,715. Round 1 median 263; later rounds 82.
- Round 1 brief: median 3,170 characters. Later-round brief: median 2,699; 57 use the ledger words, 14 list the earlier IDs in other words, 1 has neither.
- Before round 1, in 20 code and correction loops: `git status --short` 18, `git fetch` 6, `git merge-base` 10, checks 9, `git diff --shortstat` 19 (counted between loading the skill and round 1).
- Between rounds, in 16 code gaps: checks rerun 11, shortstat 8, commit 14, log entry written before the next round 14.

**From the plans and their logs (four projects, every local and remote branch, 266 plan files):**
- 38 entries in the skill's heading form in 19 plans (2026-11-01 to 11-11); 40 older headings in 27 wordings from before the skill existed. 35 of the 38 are the plain form; 3 add a qualifier.
- No plan has a `<plan-file-stem>.log.md` file yet in any project: every entry so far sits in the plan file. The log-file rules have not had a run.
- 21 code loops: 6 of 1 round, 14 of 2, 1 of 3. Endings: 17 approved, 1 approved with nits, 2 on `CHANGES` with the fix applied and no further round, 1 handed to you.
- Ruling words, by two counts: "fixed" 38 to 45, "agreed" 15 to 19, "accepted" 5 to 9, "declined" 3 to 4, "disputed" 1 to 2, "disagree" 0.
- Draft rounds: 27 plans carry the counter (values 1 to 13, sum 103); 239 plan files have no counter. The recorded rounds match the counter in 4 plans, partly in 4, and not at all in 19 (not rechecked).
- Code commits after the last review round and before `COMPLETE`, with no later round: 9 commits in 5 plans (not rechecked).
- Commit subjects for review rounds: 25 of 38 rounds have their own commit, in 6 wordings (not rechecked).

**Not determined:** whether each reviewer saw the exact commit intended; what the reviewers' 17 subagents were asked; token usage; which of several parallel loops a given log write belonged to.

---

## Verification Pass

Run 2026-11-12 by a subagent that did not write this sheet, briefed to find errors. It compared every quotation with the skill files, opened the earlier decision rows, re-derived the main figures from the extracts and from the saved sessions, and read the proposals against the neighbouring skills. It found every quotation verbatim and on its line, and 13 problems elsewhere. All were applied; the changes below have not had a second check.

- **Loop boundaries (Evidence, D3, R3).** Two of the 57 "loops" are rounds 4 and 5 of earlier loops. The Evidence section now gives both readings (57 and 55).
- **D3 was overstated and its recommendation changed.** The first draft said 12 fixes were "never looked at again". 10 of the 13 endings are in one session, and all 7 plans involved were reviewed again in later loops; 2 fixes went unreviewed for good. The recommendation moved from (b), a closing round, to (a), naming the ending. Option (b) is kept with what it would still need.
- **D4 (a) would have ended a loop agreed with a Should still open.** Five replies held no new Blocker or Should but an earlier one marked `still open`. The option now requires that none is. Its evidence was also wrong: the conflict has not occurred (0 of 84 replies), the logged "nits only" ending was an `APPROVE`, and the handed-over loop was handed over for a different finding.
- **D1.** "Continued in 3 plans, restarted in 1" was 1 and 1, as execute-plan's sheet already said. "34 of 38" in the plain form was 35.
- **Endings that covered nothing (R12, R14).** A dispute cut short by the budget, a stop because the count did not drop, and a reviewer that could not be started had no ending. There are now four endings, `not run` among them, and the report's `Review:` line no longer has to come first inside another skill's report.
- **Entry rule gaps (R9).** Added: the log lookup that execute-plan and push-plan use, numbering for a plan with no counter line and for a plan with older entries in the plan file, and whose severity label is written. Three cases are listed as not settled. A2's violation condition was reworded so it does not fire on the 27 older plans.
- **D2.** Added the two sibling rules that disagree (council-review L39, qc-check L40), and the caveats: 3 of the 8 requests were written by a coordinating agent, and 18 of the 26 default-effort rounds are one session.
- **D5.** 19 parallel loops was 22; the peak was 8, not 9.
- **Downstream.** Added qc-check L100 and L40.
- **Earlier decisions.** make-plan L112 is about a missing result, and the brief line now says that. The "unless" clause of the Approach line comes from make-plan's Downstream row, not D10 (a), and its extension to stage labels is marked as new. Title case is from F2 and M5. The plan brief no longer asks for line numbers, which make-plan L55 forbids.
- **Coverage.** Added R15 (L76's first two sentences) and R16 (L67), a `Status: DRAFT` condition on `READY`, a definition for "after two rounds", L83's "native ID", and the plan path in later-round briefs. L29, L30, L39 and L40 were listed as kept while a row changed them, or the reverse; the Keep list and R5's and R6's ranges are corrected.
- **Smaller figures.** Later-round briefs with a ledger, do-not-build lines, findings in the exact form and the ruling-word counts now show both counts. Reorder said no prohibition was broken; one loop pushed after ending on `CHANGES` (n=1).
- **Sheet rules.** The watchlist now says "exposed". Counts at n=1 and n=2 in D1, D3 and D4 are marked.

Not rechecked by the pass: the `gt pr view` output, the 4, 4 and 19 counter match, commit counts, reviewer-conduct scans and the scanner figures.


---

## Applied, 2026-11-12

The user's decisions are in the "User decision" columns above: option (a) on all eight, and a yes on every Downstream row. `Skills/review-loop/SKILL.md` was rewritten, 97 lines to 142 and 7,671 bytes to about 13,000. The growth is the plan brief (15 lines), the Round Entry section (19) and the endings and report (12). Line numbers in the rows above refer to the old file. The `## Hard Rules` section under "Reorder" had no decision and was not added.

Downstream edits made:
- **make-plan `## Review-Loop`:** the two stopgap lines are cut. review-loop writes the draft-round entry and the count.
- **push-plan step 1 item 2 and `### Review-Loop`:** "starts with `## Review Round`", and "If the loop ends `agreed` ... If it does not, stop".
- **execute-plan `### Review-Loop`:** "If the loop does not end `agreed`, stop".
- **qc-check step 4 item 4:** reworded; see below.
- **qc-check preflight item 7** ("Pass an effort only when the user named one."): unchanged. "This seems correct" was read as: the line stands. It governs the checker and the corrector, which qc-check starts. The reviewer in a corrector's loop is started by review-loop and gets `high` under D2 (a).

Applied differently from the row's wording:
- **R12, `agreed`:** adds "nothing you changed after that reply alters behavior". The proposed text had dropped old L90's "APPROVE on the current behavior diff".
- **R12, the other endings:** "a `DRAFT` plan stays `DRAFT`" is one sentence after the list. The `fixed, not reviewed` wording from D3 (a) moved to the Round Entry section and applies to the last entry of any loop, not only `budget ended`.
- **R3:** "If the count does not drop, stop; section 5 names the ending." The row said the loop ends `budget ended`, which is wrong when the finding that keeps the count up is one you ruled `disagree`.
- **D4, old L19:** the stop-early sentence ends "unless a fix you then make changes behavior (section 4)". Without it, a nits-only reply stopped the loop while section 4 asked for another round.
- **R15:** "or a test beyond the one focused test". The row's "test the finding did not ask for" contradicted old L68 "Add one focused test that fails without the fix", which is kept.
- **R9, the entry:** the form has a ruling on a `still open` finding as well as on a new one, and `<ruling>` is defined under the block. The code-round number comes from "the `## Review Round` entries in the log and, in a plan from before the log file, the `### Review round` entries in the plan file's own `## Progress Log` section"; the row's "review-round number" could be read to include draft rounds. Also added: "With none, `<N>` is 1", "do not add one" for a plan with no counter line, the counter in whatever letter case the plan spells it, a definition of `<plan-file-stem>`, and "before the next round starts or the loop ends".
- **R6:** both "no reviewer" paths (model not matched, no tool reaches it) say the loop ends `not run`.
- **R10:** a later-round brief for a plan also carries the lines on `## Original Request`, Approach and Post-Acceptance. A reviewer has no history, so without them a round 2 finding against Approach could come back as a Should.
- **R11:** "Start one if budget remains and any of these holds:". The old sentence parsed two ways.
- **R13:** a push is also allowed when "the user asked again after seeing the report". The row forbade any push after a loop that did not end `agreed`, while the endings say the user decides.
- **R14:** line 1 has a second form, `Review: not run - <blocker>`; `<N>` "counts this loop's rounds"; and the lines go "at the end" of an invoking skill's report "when it names no place" (make-plan's Finish and execute-plan's Follow-up report name none).
- **D2:** "When the model has an effort option", so the rule does not depend on T3's catalog.
- **D6, old L61:** kept for other media, without its plan example and without "as appropriate"; it now says "the code brief".
- **D7:** "on GitHub, or ... on Gitea", and the base is `<remote>/<the PR's base branch>`.
- **Kept lines that changed anyway:** old L13's third sentence (", and" after the cut), old L20 (a final period), old L43 (", with a new `clientRequestId`" after the cut), old L49 ("for code"), and trailing spaces.
- **qc-check step 4 item 4:** "give the corrector's `Review:` line and the open findings and unreviewed fixes its report lists". The row's "what it listed under it" pointed at the next line of the corrector's fixed header.

Added without a row:
- **qc-check, Corrector Message:** the header's `Review:` line now reads "<the ending, rounds and model, as review-loop's `Review:` line gives them, or none>". It was "<rounds, model and how the loop ended, or none>", which gave the corrector two forms for one line.

Independent check of the rewrite (a subagent that did not write it, briefed to find errors, walking 14 scenarios through the six skill files). The first pass found 3 errors, 12 gaps and 5 nits.
- **Errors, all fixed:** the stop-early rule against section 4 (D4 above); `budget ended` against `disputed` when the count does not drop (R3 above); the code-round number readable as including draft rounds (R9 above).
- **Gaps fixed:** no ruling slot for a `still open` finding; later-round plan briefs; a plan with no counter line; qc-check's two forms; no place for the report lines; a push the user asks for after the report; `not run` not named; the effort rule tied to the catalog.
- **Found and left as they are,** because each would add a rule or change a file outside the approved rows:
  - push-plan's PR-body line does not say whether `<N>` is the number of `## Review Round` entries or the highest number. They are equal unless a plan has older rounds in the plan file.
  - execute-plan's Follow-up step 6 ("Commit review fixes as Review-Loop says") refers to the commit rule only. The stop for a loop that does not end `agreed` is not restated there. The corrector that qc-check starts is covered by its own message.
  - "you have no concern of your own" (old L90, kept): no step says what to do with one.
  - execute-plan's argument hint has no `[on <effort>]`, and qc-check's Corrector Message has no slot for an effort, so a corrector's reviewer always gets `high`.
  - A `READY` plan that is reviewed again and edited in a loop that does not end `agreed` stays `READY`.
  - Media other than code and plans have no rule for the `Size:` and `Checks:` lines.
  - A nit fix that changes behavior, made after the last round the budget allows, turns `agreed` into `budget ended`. The text gives one answer; nothing tells the agent to list such a nit as follow-up instead.
  - The PR line in section 1 does not say how to tell a GitHub remote from a Gitea one.
- **Found nothing:** no "stuck", `### Review round` or `Draft Review rounds` is left in make-plan, execute-plan, push-plan, qc-check or the README; execute-plan's hard rule 2 is not in conflict (a plan file is reviewed under make-plan or alone); the frontmatter parses; the file is ASCII with title-case headings and holds no host, address, login or path.

The second pass (the same subagent, sent the fixes) found every fix in place, re-walked nine scenarios without a problem, and found 1 gap and 4 nits in the fixes themselves. All five are applied; they have not had a third check.
- The push sentence said "asked again", which fails when the user's only request to push comes after the report. It now says "asked after seeing the report".
- Old L61's "not tracked via git" matched a plan that make-plan had just written. It now says "If the project is not tracked via git".
- The PR-body line for work with no plan adds the ending when it is not `agreed`, because a loop that did not end agreed can now be pushed on the user's word.
- "Each ID's latest finding line is the ledger", because an ID has a line in more than one entry from round 2 on.
- `fixed, not reviewed` is written in the loop's last entry when that entry is written. The first wording had the agent go back and change a committed entry.

The user's note on D4, recorded here because it is evidence for a later pass: the reviewer model the user picks is thorough to the point of nitpicking, the calling agent has to be able to say a finding goes too far, and the user suspects the back-and-forth is what made some physics work grow at its edge cases (one project, not measured). What the applied text does with that:
- The calling agent keeps the call. It rules the finding `disagree`, the finding goes back once, and if the reviewer holds it open twice the loop ends `disputed` and the user decides, with both sides in 2-3 lines.
- Each round's entry has a `Size:` line, so growth across rounds is on the page.
- Nothing checks that a `fixed` ruling was warranted. D8 V2 (b), each `fixed` line naming what confirmed the claim, was not chosen and is the next lever if the growth shows up in the `Size:` lines.

Not tested:
- The skill has not been run. T1 to T8 are still to do.
- No plan anywhere has a `<plan-file-stem>.log.md` yet, so the Round Entry rules and push-plan's "starts with `## Review Round`" match have had no real run.
- `gt pr view --help` lists `base` and `head_sha` among its JSON fields. Whether `base` is the branch name or an object holding it was not confirmed.
- A plan in flight with `### Review round` entries in the plan file: review-loop numbers on from them, and push-plan's PR line does not count them.

Open downstream:
- **council-review** (next pass): it still writes `### Council round: <N>` into a `## Progress Log` section of the plan.
