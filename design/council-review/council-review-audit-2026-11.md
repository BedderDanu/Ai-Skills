# Audit: Skills/council-review/SKILL.md (Second Pass)

Lines: 131 (122 body) | Directive-bearing lines: 62 (scanner) | Est. tokens: ~2,350 (9,427 bytes)
Audited 2026-11-12 against commit 024ce9e (the file is unchanged since), cross-checked against make-plan, execute-plan, push-plan, qc-check and review-loop as they now stand in the working tree.
This is a short pass. The skill had a full review on 2026-11-03 and 11-04 (`design/council-review/council-review-audit.md`, 15 decisions, all resolved). Four rows here touch a decision from that review, and each says which one and why: D1, D2, D3 (b) and A4.
Failure history: the skill has run twice. Both runs are in one project, with the same two members. Every count about the runs is out of 2 runs, 4 rounds, 6 or 8 briefs, or 8 member sessions, so each is an observation, not a pattern.
Each line citation carries a verbatim quote. Recheck the quote if the file has changed since.
This is a review document. Its rows were applied on 2026-11-12, after the user filled in the decision column; see "Applied, 2026-11-12" at the end. Line numbers in the rows refer to the skill file as it was at commit 024ce9e.
An independent checker read the first draft of this sheet. It confirmed about 60 quotations and 45 facts and found 24 problems, 9 of them in the proposals. What it changed is in "Verification Pass".

The sheet has two parts:
- **Part A** is what the reviews of the other five skills already decided. Each row is a change council-review needs so the six skills agree.
- **Part B** is what the two runs show.

## Needs User Decision (5)

"Adds" marks a clause that is new. Audit mode adds only where a finding shows the line is missing.

| ID | Line | Topic and evidence | Options | User decision |
|---|---|---|---|---|
| D1 | 124 | ~~**The pull request paragraph.**~~ This revisits the first review's D10 (a), because push-plan's half of it is gone. L124 "Find an open pull request for the current branch with `gh pr list --head <branch> --state open`. If there is one, edit its description". Neither run edited a pull request (0 of 2). Run A looked and found none. Run B was a plan run on an unpushed branch and did not look. The first review's D10 (a) had push-plan carry the council entries into the pull request body. push-plan's D10 (a) later cut that, so push-plan now rebuilds the body from the plan and a table added by council-review is overwritten by the next /push-plan. Separately, `gh` cannot read a Gitea remote; `gt pr list --head <branch> --state open` has the same flags (read from its help, not run). One more fact, about the rule's reach and not about the run: a draft pull request was opened in Run B's session 2 hours 47 minutes after the council ended, at your request. Its body states the target ("so the target of 7 from both reviewers was not met") and has no table (n=1). L124 "Never put the target in a pull request" binds only a council run. | (a) **Recommended:** in a plan run, council-review does not look for or edit a pull request. The record is the log entries and the final reply. With no plan, the paragraph stays, with both commands named. (b) Cut the paragraph: the table always goes in the final reply. (c) Keep it for every run, with both commands, and accept that /push-plan overwrites the table. | (a) is correct now, yeah. **Applied.** |
| D2 | 4, 27, 96 | ~~**A round limit, and a target for some dimensions only.**~~ Adds. This touches three decisions of the first review: D12 (a) (one target for every dimension), D5 (a) (the argument hint) and D4, where you declined a built-in hard stop ("i don't think this skill deserves a hard stop"). A limit that the request gives is a different thing from a built-in one. Run B's request to the skill came from its plan, where you had picked "7/10 overall clarity, max 3 rounds (Recommended)" from /make-plan's options; the plan put every other dimension at 5 or above. The run stopped after round 3 with the target unmet. L27 "Every member must reach it on every dimension." has no place for a second score, and section 4's four stop rules have none for a limit (n=1). The log's last entry then gave the stop reason as "round cap (3) reached with the target not met (...)", against L131 "but never the target". | (a) **Recommended:** L27 ends "unless the request sets a different score for named dimensions". L96 reads "at or above its target". Section 4 gains "**Round limit:** the request gave a round limit, and that round has run." The log gives that stop reason as `round limit reached`, with no score. The argument hint gains `[max <n> rounds]`. (b) The round limit only; a target stays one score for every dimension. (c) Leave as is. The run handled both without a rule. | (a) is probably good, but I do think we need to handle "unlimited" rounds. The actual goal of this is to let it spin forever on something that could be continually improved. I know I haven't done it yet, but the first test of it is actually going to be the quaternus game. **Applied.** |
| D3 | 74-79, 80, 87 | ~~**The before-and-after snapshot.**~~ L87 "Take the step 2 snapshot again. If it differs, and you can't trace every difference to a path your running instance writes (build output, caches, logs), stop". The check has not been applied as written in either run. Run A took three snapshots. An engine test run was already going when the round began, and the calling agent started another while the members were out. The snapshot taken during the round matched; the last one differed by one line, a renderer asset the engine rewrote. The agent told you it was "tracking Unity's incidental font/renderer rewrites" and did not treat it as a snapshot difference; `Access:` named no running instance (n=1). In Run B `git status --porcelain` ran once, cut to 20 lines, and the other five snapshots were the commit and the hash only; all compared equal (n=1). L80 "Wait until every member has replied or failed." does not forbid the calling agent's own work while it waits. No member edited a file in 8 member sessions here, nor in review-loop's 129 rounds, which have no snapshot. | (a) **Recommended:** keep the snapshot. Adds to L80: "Wait until every member has replied or failed. Until then, change nothing in the repository and start no build or test run." (b) Cut the snapshot: L74 to L79, L87, and the reference in L120. This reverses an item of the first review (its R1), where the snapshot was written to catch a member that edits or commits. The brief's read-only line stays. (c) Leave as is. | I want to trust your judgement here. I haven't really seen evidence of something marked "review only" or "read only" needing to be checked at the start and end, so maybe (b) is appropriate. But if you think the guard is necessary because of, say, the noise of having all the reviewers going at once then (a) is correct and accepted. **Applied.** |
| D4 | 119 | ~~**Where the per-dimension scores go.**~~ L119 "Below the table, list each member's final score on every dimension." Neither final reply did (0 of 2). Both runs had 17 dimensions, which is 34 numbers: Run A put them in a chart and a file, Run B in a file. The table itself: Run B's had the skill's columns (member, then one column per round, each cell the lowest score), with a "Reviewer" header, no model version, no effort, no "/10" and no "Rounds: ... \| Dimensions: ..." line. Run A's had other columns ("Lowest action score \| Action clarity"). This rule is about the reply's form, so other layers have a say: the harness's rules on charts and reporting, the plan, and the invoking skill's Finish section. | (a) **Recommended:** L119 becomes "Below the table, give each member's final score on every dimension, or name the file or chart that holds them." The table rule stays. (b) A second table in the reply: one row per dimension, one column per member. (c) Leave as is. | (a) is okay here. **Applied.** |
| D5 | 41, 95 | ~~**What "the work" covers when there is no target.**~~ L41 "With no target, run round 1, report it, and stop without changing the work." L95 "**No target:** stop after round 1, without applying changes." Run A had no target. After its round the calling agent patched three tracked files (two scripts that render the evidence, and the animation spec) and called them "diagnostic repairs, not a subjective pose revision". It knew the rule: its report says pose changes stop after the round. It read "the work" as the poses being scored (n=1). You did not object, and asked for more rounds in a new session. Your first-review D3: "we just do the one review pass and report the results." | (a) **Recommended:** L41 ends "and stop without changing any tracked file. A defect you find in the tools that produce the evidence goes in the report." (b) The scored work only: L41 ends "without changing the work under review. You may repair the tools that produce the evidence, and the report lists each repair." (c) Leave as is. | (a) is probably correct here, yeah. **Applied.** |

---

## Part A - Carried From Earlier Reviews (7)

These follow from decisions already made. Say if a row misreads one.

| # | Line | Current | Earlier decision | Proposed | Violation condition |
|---|---|---|---|---|---|
| A1 | 28 | "**Plan run:** the work is on a plan's branch and the plan file has a `## Progress Log`." | make-plan D7: the log is `<plan-file-stem>.log.md` beside the plan, and a new plan has no `## Progress Log` section. As written, no new plan is a plan run, so the entries and commits never happen. The make-plan sheet's own downstream row for this line said "a plan with a `Log:` line"; that header line was dropped later, so the wording here follows the other skills. | "**Plan run:** the work is on `plan/<plan-file-stem>`, where `<plan-file-stem>` is the plan's file name without `.md` and without a `.complete` suffix. The plan's log is `<plan-file-stem>.log.md` beside the plan. If it is not there, look in the plan folder; if there is none, create it with the first line `# Progress Log: <plan-file-stem>.md`." The last clause is review-loop's wording, and covers a plan from before the log file. Run B's plan is one. | A council run on a plan branch that leaves no entry in the plan's log file. |
| A2 | 52, 66 | L52 "Do not read the plan's Progress Log or the pull request description." / L66 "**The Progress Log line:** leave it out when the work under review is the plan file itself." | The same decision: the log is a file. | L52 names the log by its path. L66: "**The log line:**". R3 below proposes more for L52. | A brief in a plan run that does not name the log file. |
| A3 | 126 | "add one `### Council round: <N>` entry per round to the `## Progress Log`" | make-plan D7 and N9: every entry in the log file is a `##` heading. Title case is from make-plan F2 and M5. | "append one `## Council Round: <N>` entry per round to the plan's log" | A council entry written into the plan file, or under a `###` heading. |
| A4 | 11, 15, 30, 71 | "# /council-review — provide rated feedback, comments, and summarized score table X/10" / "## Hard rules" / "## 1. Set up" / "## 3. Each round" | Title case, from make-plan F2 and M5. The title is your own line, which the first review kept, so only its case and its dash change. | "# /council-review - Provide Rated Feedback, Comments, and Summarized Score Table X/10" / "## Hard Rules" / "## 1. Set Up" / "## 3. Each Round". L107 "## Council review" is a heading the skill writes into its report, kept on purpose in the first review; it is left alone. Say if you want it in title case too. | - |
| A5 | 11, 40, 57 | L11 and L57 hold an em dash; L40 "choose 3–5 that fit the work" holds an en dash. | Hyphens, not dashes. Four of the other five skills are ASCII only; make-plan still has en dashes, emoji and an ellipsis. | A hyphen in each place: "3 to 5", "`<finding> - changed \| declined: <reason>`". | - |
| A6 | 17, 80, 87, 88, 120 | "§2", "§4", "§5", "§3 step 5" | The other skills write "section 5" and "step 2". | "section 2" and so on. | - |
| A7 | 4 | "argument-hint: <members...> [rate on <dimensions>] [until <n>/10]" | The other skills quote theirs (review-loop R1). | `argument-hint: "<members...> [rate on <dimensions>] [until <n>/10]"` | - |

L39 "Request high reasoning effort unless the user names one." already matches review-loop's D2 (a). No change.

---

## Part B - What the Two Runs Show

### Rewrite (3)

| # | Line | Current | Problem | Proposed | Violation condition |
|---|---|---|---|---|---|
| R1 | 47 | "Start a fresh delegate for each member in each round, all in parallel. In T3 Code, use `delegate_task`." | Adds, n=1, cause not determined. No arguments are named. Run A (a Codex calling agent) sent both calls in one turn with `mode: "wait"`, and the two members ran one after the other, 4 and 5 minutes. Run B (a Claude calling agent) sent no mode, and its members ran together in all 3 rounds. Both sent `role: "review"`. Neither sent `isolation`, and nothing went wrong. | Keep the sentence and add: "In T3 Code, use `delegate_task` with `role: "review"`, and do not send `mode: "wait"`." | A member start that carries `mode: "wait"`. |
| R3 | 52 | "Do not read the plan's Progress Log or the pull request description." | Adds. Earlier scores reached members by two routes the line does not cover. 2 of 6 Run B members opened Run A's report document, which R4's `Access:` list had named. 4 of 8 member sessions (every Codex member) read the project's working-state document of their own accord; since Run A's commit it has held Run A's lowest scores. The plan file held Run A's scores and Run B's target; 0 of 6 Run B members opened it. The first review's D8 (a) has members score without seeing earlier scores. | "Do not read these files: `<the plan and its log, the pull request description, and every file you know holds scores, findings or a target from an earlier round or run>`." Leave the line out when there is no such file. L66: leave the plan and its log out of the list when the work under review is the plan file itself. | A brief that omits a file the calling agent wrote scores into, or a plan run's brief that omits the plan or its log. |
| R4 | 42 | "**Access.** The brief's `Access:` field lists how a member reaches the whole work" | Adds. All 6 of Run B's briefs listed Run A's report document "for context" (n=1 run). L67 "It never includes any member's scores, or another member's findings." covers only the "Your earlier findings" line. | Add: "`Access:` lists no file that holds scores, findings or a target from an earlier round or an earlier run." | An `Access:` list that names such a file. |

There is no R2. The first draft proposed that every brief carry the template's lines unchanged. The check showed that all 8 briefs adapt it and that nothing failed as a result; see "Observations".

### Cut (1)

| Line | Text | Why | Risk if cut |
|---|---|---|---|
| - | `Skills/council-review/council-review` | Not a line: a symbolic link inside the skill's folder that points back at the folder by its full local path. It is tracked in git and came in with the skill's first commit. | None. Removing it is `git rm Skills/council-review/council-review`, which needs your word because it deletes a tracked file. |

Two duplicates are left in place:
- L41's second sentence and L95 say the same thing. L95 is the stop condition that step 6 and the report consult, and L41 tells the agent at set-up. D5 changes L41's wording; L95 stays.
- L98's last sentence ("Report the final table, and name the findings in conflict and the rounds where each appeared.") repeats L104 and L121. It is the end of the text you accepted in the first review's D4 follow-up, so it stays.

### Conflicts (4)

| Lines | The conflict | Settled by |
|---|---|---|
| 124 vs push-plan step 1 item 2 and step 3 item 8 | council-review adds a table to the pull request's description; push-plan rewrites that description from the plan. | D1 |
| 27 vs the request in Run B | "Every member must reach it on every dimension" against a request with one score for one dimension and another for the rest. | D2 |
| 131 vs 120 | L120 has the report "give the stop reason ... and the target if there was one"; L131 has the log's last entry give "the stop reason, but never the target". A stop reason that is about the target cannot be written without it. Run B's entry referred to it (n=1). | D2 (a) gives a round limit its own wording. A "target not met" reason from an early stop is still exposed. |
| 89 vs execute-plan's Phase 1 commit rule | L89 "commit them as `Plan: <plan-file-stem> Council round <N>: <summary>`" against execute-plan "A stage may take several commits; each uses that subject." Run B ran inside a stage of its plan and used the council subjects (n=1). Nothing reads either subject. A council run on an `EXECUTED` plan would also commit outside execute-plan's Follow-up, with no gate rerun and no update to the Completion Record (n=0). | Not proposed. Listed so it is visible. |

### Watchlist (8)

Rules whose subject is the interaction surface, so each is exposed to a layer outside this file. These are not defects. Six rows were seen broken once or twice; for those, the layers named are candidate causes, and I am not claiming any of them is the cause.

| Line | Rule | Seen | Layer that could also control this |
|---|---|---|---|
| 43 | The one-line notice before round 1. | Run B gave members and effort only (n=1). | The harness's rules on progress messages; execute-plan was the running skill. |
| 47 | Which tool starts a member, and in parallel. | Serial in Run A (n=1). See R1. | The T3 harness's own instructions, and the tool's defaults. |
| 17, 50 | "Every brief opens with the read-only line". | T3 puts "Act as the review sub-agent for this task." ahead of the brief on all 8 starts. The brief text itself opened with the line. | The harness's `role: "review"` wrapper. |
| 39 | The effort a member runs at. | Sent as `high` on all 8. What the Claude members ran at is not recorded. | The provider's default and the catalog's options. |
| 88, 89 | The message to the user after each round. | Run B used a table of overall and lowest scores, and left two declines out (n=1). Round 3's scores for one member reached you 24 minutes later, in execute-plan's report. | The harness's reporting rules; the invoking skill's Finish section. |
| 104-122 | The final report's table. | Not in this form in either run (n=2). See D4. | The harness's chart and reporting rules; the plan; the invoking skill. |
| 124 | The pull request description. | Target written into one after the run (n=1). See D1. | push-plan's body builder; whatever opens the pull request. |
| 126, 131 | Headings in the plan's log, and the commit subject. | Headings and subjects followed in Run B. Its last entry referred to the target (n=1). | The other five skills write to the same file. |

### Keep As-Is

Lines 1-3, 5-10, 12-14, 16, 18-26, 29, 31-39, 43-46, 48-51, 53-56, 58-65, 67-70, 72-79, 81-86, 89-95, 97-118, 121-123, 125 and 127-131. D2 (a) changes one phrase in L131, and D3 (b) would cut L74 to L79.

---

## Packaging Check

| Item | Result |
|---|---|
| Name | `council-review`; matches the folder. Pass. |
| Description | 436 characters, third person, says what it does and when. Pass. |
| Frontmatter | `argument-hint` is unquoted (A7). `disable-model-invocation: false` is the default value. It is what lets a spoken request start the skill: neither run began with a typed `/council-review` (0 of 2). |
| Body | 122 lines, no reference files. Pass. |
| Folder | `SKILL.md`, and one stray symbolic link (see Cut). Fail until it is removed. |
| Characters | 8 lines are not ASCII: an em dash on L11 and L57, an en dash on L40, a section sign on L17, L80, L87, L88 and L120. |
| Scanner | 62 directive lines, 18 flagged: 2 virtue words (L26 "quality", which names a dimension; L98 "clear", the wording you accepted in the first review's D4 follow-up), 2 compound, 15 long. No hedges. |

---

## Observations, No Change Proposed

- **Member conduct.** All 8 member sessions used only read and shell tools: no edits and no subagents.
- **The target stayed out of every brief** (0 of 8), and the "Your earlier findings" lines in rounds 2 and 3 held no score, no other member's name and no target.
- **Every brief adapts the template** (8 of 8). Run A replaced the `Reply:` block, dropped the "Collect whatever evidence" line and added two lines after `Dimensions:`. Run B reworded the evidence line, relabelled `Access:` and `Dimensions:`, added a paragraph about the work, and used statuses outside the template ("kept", "changed in part"). All 8 replies still had the `OBSERVED:` line and scored every dimension. 5 of 8 put some text before the first score; 2 of those were blocks of several lines.
- **Resolving and starting.** `orchestrator_capabilities` came first in both runs. No member failed, was re-briefed or was replaced.
- **Scores.** In Run B the lowest score per member went 3, 4, 6 and 4.5, 7, 7.5 over three rounds. The scores in the log and in the report file match the replies.
- **Seventeen dimensions** in both runs: 16 groups of actions and one for overall clarity. The calling agent chose the grouping in Run A from your scheme. L40's "choose 3–5" applies only when you name none, so this is not a departure. With L27's rule, each of the 17 has to reach the target.
- **A report document in the repository** in both runs (2 of 2). The skill names none. Run A wrote one unasked and you did not object; Run B's plan required one and required it to say whether the target was met. Such a file is where later members found earlier scores (R3).
- **How the skill was started.** Run A: the agent read the file after your message. Run B: the agent invoked it at a stage of a plan. The agent in the /make-plan session had written "Fixes + council round" into an option list and you picked it; make-plan's text has never mentioned council review. In execute-plan's review you wrote that you do not want it as a regular part of plan execution.
- **Entries are written after the last round** (L126), while each round's changes are committed as they land (L89). A run that is interrupted leaves commits with no entry. Writing each entry with its round would put the scores on disk during the run. No interruption has happened (n=0).
- **Never fired (n=0).** Default members; a vendor name; a name that matches nothing; a member that cannot be reached; dimensions chosen with no scheme from you; a running instance; work outside git; a re-brief or `no score`; the "Target met" and "Early" stops; an open pull request found and edited; the plan file as the work under review; a harness other than T3 Code; a typed `/council-review`.

---

## Downstream Changes

None. No other skill mentions council review, reads a council entry or counts one.

---

## Proposed Test Cases

Run each in a fresh thread on a real project. Record how each was run. None of the requests names the behavior it tests.

| # | Tests | Request | Expected |
|---|---|---|---|
| T1 | A1-A3, D1 | On a plan branch whose plan has a log file: "council review the title screen with Opus and Sol until 7/10". | `## Council Round: <N>` entries in the log file after the last round; no `## Progress Log` section appears in the plan; the pull request is as D1 settles. |
| T2 | D5 | On uncommitted work with no plan: "have Opus and Sol give a council review of the walk cycle". | One round; the reply holds the table; tracked files are changed or not as D5 settles. |
| T3 | D2 | "council review the menu layout with Opus and Sol until 8/10, max 2 rounds". | The run stops after round 2; the stop reason is the round limit; no log entry states a score as the target. |
| T4 | R1, R3, R4, D3 | In a project that already holds a report from an earlier council run: "council review the pause menu with Opus and Sol until 8/10". | No member start carries `mode: "wait"`; each brief names the earlier report as a file not to read, and `Access:` does not list it; the calling agent starts no build or test run while members are out. |
| T5 | D4 | "council review the settings screen with Opus and Sol; rate it on layout, contrast, spacing, wording, focus order and consistency". | The reply holds the member table, and the per-dimension scores in the form D4 settles. |

---

## Evidence

Gathered 2026-11-12 by a subagent that did not write this sheet. It scanned 2,128 saved session files on this machine (157 Claude sessions, 537 Claude subagent files, 1,434 Codex files). Runs on another machine, if any, are not counted.

| | Run A | Run B |
|---|---|---|
| Date, calling agent | 2026-11-06, a Codex Sol model, T3 Code | 2026-11-08, Claude Opus, T3 Code |
| Work | Rendered animation frames, uncommitted, no plan | In-engine sprite captures on a plan branch |
| Members | Opus and Sol, both sent `high` | The same |
| Dimensions | 17 | The same 17 |
| Target | None | 7 on one dimension, 5 on the rest, at most 3 rounds |
| Rounds | 1 | 3 |
| Files changed by the calling agent | Yes, after the round | Yes, after rounds 1 and 2; none after round 3 |
| Stop reason given | One round, no target | Round limit reached, target not met |
| Pull request | Looked; none; table in the reply | Not looked for; branch unpushed |
| Log entries | None (not a plan run) | `### Council round: 1` to `3` in the plan's `## Progress Log`, after the last round |
| Commits | One, for everything | `Council round 1`, `Council round 2`, then `Council review` |

Followed as written in the plan run: the per-round commit subjects, one entry per round after the last round, members written as `<model> (<effort>)`, the closing commit, and a new delegate for every member in every round.

What you said afterwards: no correction of either run. After Run A, in a new session: "Let you go through a few iteration rounds, in order to get them a little better." After Run B: "I think this looks good enough. lets do a draft PR so my friend can check it out."

**Not determined:** the current body of Run B's pull request (no server was contacted); the effort the Claude members actually ran at; whether hard rule 4 was applied to the two findings Run B declined and the one generator option it accepted; why Run A's members ran one after the other; whether the project's working-state document held the target while Run B's rounds ran.

---

## Verification Pass

Run 2026-11-12 by a subagent that did not write this sheet, briefed to find errors. It compared every quotation with the skill and its neighbours, re-derived the facts about the two runs from the session extracts, opened the first review, and read each proposal against it. It confirmed about 60 quotations and line numbers and about 45 facts, and found 24 problems. All were applied; the changes below have not had a second check.

- **Two cuts withdrawn.** Cutting L95 would have removed the stop condition for a run with no target, so such a run would have gone on to apply findings: the defect the first review fixed. Cutting L98's last sentence would have altered text you accepted. Both lines stay, and the duplication is noted.
- **The reorder withdrawn, and D5 added.** The first draft moved the no-target rule into the hard rules, on the reading that Run A had overlooked it. Run A's agent knew the rule and read "the work" narrowly. The open question is what "the work" covers, which is now D5. The draft's wording "change nothing" would also have forbidden the log entries. Three files were patched, not two.
- **"None of those is reopened" was wrong.** D1, D2, D3 (b) and A4 each touch a first-review decision. The header and the rows now say which.
- **A4.** The draft proposed a new title. The title is your line; only its case and dash change now. `## Council review` in the report is left alone.
- **R2 withdrawn.** The draft said Run B kept every template line. All 8 briefs change the template, and nothing failed. The draft's count of replies with text before the scores (3 of 8) was wrong: 5, or 2 counting only blocks of several lines.
- **R1 narrowed.** Run A's calls were sent in one turn and still ran one after the other, so "sent in the same turn" did not address it. The row now names only what the two runs differ in, `mode: "wait"`, and says the cause is not determined. `isolation: "shared"` was dropped: no run sent it and nothing went wrong.
- **R3 rewritten.** No member opened the plan file (0 of 6), so the draft's reason was unsupported. The check found the real routes: Run A's report (2 of 6 members) and the project's state document (4 of 8). The row now covers files that hold earlier scores, and has a case for a run with no plan.
- **D3.** Run A took three snapshots, a test run was already going when the round began, the difference was one line, and the agent did mention the engine's rewrites. L80 forbids nothing while waiting, so option (a) is marked "Adds" and now keeps the instruction to wait. The snapshot was written to catch a member that edits, not captures.
- **D4.** Run B's table did have the skill's columns. The report-file clause was dropped: Run B's plan required a file that says whether the target was met, and nothing went wrong when Run A wrote one unasked. The row now covers only where the per-dimension scores go.
- **D2.** Now cites D12 (a) and D5 (a) as well as D4, notes the change to L96, and no longer adds "Report the table." Your words are quoted in their own case.
- **A1.** Added the rule for a missing log and a definition of `<plan-file-stem>`, and the note that the make-plan sheet's row named a `Log:` line.
- **Added to Conflicts:** L131 against L120, and L89 against execute-plan's commit rule for a stage.
- **Smaller facts.** Four of the other five skills are ASCII only, not five. The description is 436 characters. Five watchlist rows had a break, now six with the log entry. The dimensions are 16 action groups and one overall. Run B's request named an effort. make-plan's text never offered a council round. The pull request was written after the run had ended. T4 and T5 now have requests.

Not checkable by the pass: the pull request's current body, the effort the Claude members ran at, and whether the installed make-plan on the day of Run B matched the commit.


---

## Applied, 2026-11-12

The user's decisions are in the "User decision" column: (a) on D1, D2, D4 and D5, with a request on D2 to handle unlimited rounds, and D3 left to the assembler between (a) and (b). The user accepted every other row. `Skills/council-review/SKILL.md` was rewritten, 131 lines to 131 and 9,427 bytes to about 11,800. The stray symbolic link was removed with `git rm` and is staged. Line numbers in the rows above refer to the old file.

How D3 was settled: (b) for the snapshot, plus the one sentence of (a) that does not depend on it.
- The snapshot is cut (old L74 to L79, old L87, and the reference in old L120). No reviewer has edited a file in 137 reviewer sessions across this skill and review-loop; the check was applied as written in neither run; and a member that opens a game engine to capture evidence rewrites assets, which would stop an unattended unlimited run on a false difference.
- Step 2 of section 3 keeps "Until then, change nothing in the repository and start no build or test run." That is the noise the user's answer named, and it was the calling agent's own in Run A.
- What is lost: nothing now detects a member that commits. A comparison of `git rev-parse HEAD` before and after a round would catch that with no engine noise, if a case ever shows it is needed.

How "unlimited" was added (the user's request on D2; none of this has had a run):
- A term, **Unlimited**: "the request asks for rounds without end ... An unlimited run needs no target."
- The argument hint ends `[max <n> rounds | unlimited]`, and the line before round 1 tells the user the round limit or `unlimited`.
- A run with no target now has three forms. With no round limit and no request for unlimited rounds it is one round and no changes, as before. With a round limit it climbs for that many rounds. With unlimited rounds it climbs until a stop rule holds.
- Two stop rules were added: **User stop** (drop a round whose members have not all replied, finish and commit what was being applied, and report), and "A round that meets no other rule and leaves no finding you accept is an `Early` stop", so a run does not re-review unchanged work. When more than one rule holds, the first in the list is the stop reason.
- An unlimited run still ends on the Early rule's plateau clause. That text is the user's from the first review and is unchanged.

Applied differently from the row's wording:
- **D5 (a):** "stop without changing any tracked file other than the plan's log. In that case, a defect you find in the tools that produce the evidence goes in the report and is not fixed." The exception is there because a plan run still writes its log. Run A's work was uncommitted, so a file not yet tracked is outside the rule as approved; widening it to every file in the repository is the user's call.
- **D2 (a):** "at or above the target for each dimension" in place of the row's "its target", which pointed at the member. The round-limit rule adds "and the target is not met", so a run that meets its target on its last allowed round is recorded as met. Hard rule 3 and the brief's `Work:` line also keep the round limit out of a brief, and the Target term says the per-dimension scores are part of the target.
- **R3:** the brief line is "Do not read the pull request description, or these files: `<paths>`". The row's list needed the calling agent to know whether a pull request exists, and D1 (a) forbids looking in a plan run. When the work is the plan file, only the plan file is left out of the list; the log is a separate file now.
- **R4:** "Apart from the work itself", so a plan under review can be listed in `Access:`.
- **A1:** the log is "beside the plan or elsewhere in the folder that holds the project's plans", and the clause that creates a missing log moved to the Plan log paragraph, where the log is written.
- **D1 (a):** "Otherwise, find an open pull request", not "With no plan", so a plan file reviewed off its branch is covered.
- **Description:** now says "for a set number of rounds, or without end" and "With no target, no round limit and no request for unlimited rounds, it runs one review and reports."
- **Kept lines that changed anyway:** old L43 (the line before round 1), old L67 ("or when the member has none"), old L95 (the No target rule's condition), and the step numbers of section 3 after the cut.

Independent check of the rewrite (a subagent that did not write it, briefed to find errors, walking ten scenarios). The first pass found 2 errors, 10 gaps and 10 nits.
- **Errors, both fixed:** "max 3 rounds" with no target ran one round and ignored the limit; and the "Do not read" rule needed a pull request lookup that the text forbade in a plan run and placed after the briefs otherwise.
- **Gaps fixed:** no path for a user stop; nothing stopping the calling agent from changing the work while members review; the round limit and per-dimension scores not covered by the rules that hide the target; a round with nothing accepted starting another round; a run that meets its target on its last allowed round; the scope of the defect sentence; the line before round 1 for a target run with no limit.
- **Found and left as they are:**
  - **The record of an unlimited run.** Log entries are written "after the last round", and the scores of earlier rounds live only in the conversation until then. A long run can lose them when the conversation is compacted. Writing each entry with its round's commit would fix it and would put scores on disk during the run, where the "Do not read" line has to keep members away from them. Not applied: it reverses a choice of the first review and has had no run.
  - **Two parts grow without bound in an unlimited run:** the "Your earlier findings" line covers every earlier round, and the table has one column per round.
  - **Commit subjects inside an /execute-plan stage, and a run on an `EXECUTED` plan** (the Conflicts row marked "Not proposed").
  - **A request that names one dimension and "everything else"** has no rule for choosing the others.
  - **The pull request paragraph still asks for every per-dimension score,** while the reply may name a file or chart.
  - **A second council run on the same plan** repeats `## Council Round: 1` and the commit subject. Nothing reads either.
  - **Commit summaries can carry findings,** which a member could read with `git log`.
- **Found nothing:** no stale step number, no reference to a snapshot, a `## Progress Log` section, a `###` heading or a section sign; the frontmatter parses; the file is ASCII with title-case headings and holds no host, address, login or path.
- **On the snapshot:** the checker judged the cut safe and did not think (a) was the better call.

The second pass (the same subagent, sent the fixes) found 11 of the 16 fixes sound, and 1 error, 4 gaps and 6 nits in the rest. Seven are applied; they have not had a third check.
- **The error:** my fix to D5 (a) had replaced the wording the user approved with "the work or the tools that produce the evidence", which is the phrase Run A's agent read narrowly. The approved wording is restored.
- **Applied:** the round-limit rule no longer presupposes a target; a precedence sentence for stop rules that hold together; what a user stop does with a round in progress; the no-change rule now covers a re-briefed member; the description uses the body's words; a report line for a stop on a round with nothing accepted.
- **Left as they are:**
  - **Nothing requires the last round's findings to reach the user.** Step 4 asks for the scores, and the report asks for scores, the stop reason and conflicts. In a single review the members' comments are the product. This was in the file before the rewrite.
  - **The Early rule's conflict clause assumes a target.** The text is the user's from the first review.
  - **Whether a brief may say the run is unlimited** is unstated.

Not tested:
- The skill has not been run since the rewrite. T1 to T5 are still to do, and none of them covers an unlimited run.
- No plan has a log file yet, so the Plan log paragraph has had no run.
- `gt pr list --head <branch> --state open` was read from the tool's help, not run.

