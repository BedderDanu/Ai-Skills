# Audit: Skills/make-plan/SKILL.md

Lines: 112 | Directive-bearing lines: 22 (scanner), roughly 50 distinct directives | Est. tokens: ~1,900 (7,485 bytes)
Audited 2026-11-10 against the working tree (commit 024ce9e, clean), cross-checked against execute-plan, push-plan, review-loop and council-review in the same tree.
Re-read later on 2026-11-10 against your uncommitted edits (130 lines, 9,240 bytes). The decision tables and the Cut table keep the original file's line numbers. Everything from "Fresh look" to the end of Part A uses the edited file's.
Failure history: the plan files this skill wrote in Laurel, BattleMarbles and the-fall. The figures are in "Evidence" at the end, as measured on 2026-11-10.

The sheet has two parts:
- **Part A** audits the text that exists. Four of its rows also add a clause (D6, R5, R6, R7); each says "Adds".
- **Part B** holds the additions you asked for: splitting a plan into smaller chunks, a dedicated progress log, and the completion record. Audit mode normally adds nothing (audit.md, "Do not add anything"), so Part B runs as DESIGN and every row in it is an addition.

The auditor also wrote the review that proposed Part B's direction, so the verification pass was briefed to challenge it. It changed three recommendations (D8, D11, D14) and weakened the evidence for a fourth (D12). See "Verification pass".
Each line citation carries a verbatim quote. Recheck the quote if the file has changed since.
The sheet lives in `design/make-plan/`, following the three earlier audits. The repo has no AGENTS.md or CLAUDE.md that names a folder.

## Needs user decision (14)

Part A, the existing text (D1–D6):

| ID | Line | Current | Problem | Options | User decision |
|---|---|---|---|---|---|
| D1 | 13 | "If no description was provided, ask for one and stop until you have it." | **Conflict inside L13.** The sentence before it makes "whatever the user said in conversation" part of the request. A bare `/make-plan` after a discussion can be read either way. README L9 says the skill "asks questions about your current thread". | (a) **Recommended:** "If neither the arguments nor the conversation describe the work, ask for a description and stop until you have it." (b) Require a description argument every time. | Updated. |
| D2 | 43 vs execute-plan 21 | make-plan: "if a plan location wasn't provided default to `./docs/plans/<kebab-case-topic>.md`" / execute-plan: "the default plan file location will either be defined in the project's AGENTS.md or defaulted to" | **Cross-skill conflict.** make-plan never consults the project's instructions for the plan folder, and execute-plan does. One project is exposed (n=1): the-fall's AGENTS.md says "**Plans** live in `Plans/<kebab-case-slug>.md`". Its plans are in `Plans/`, so the project file is winning over the skill text today. | (a) **Recommended:** make-plan uses execute-plan's order: the argument, then the folder the project's AGENTS.md names, then `./docs/plans/`. (b) Remove the AGENTS.md lookup from execute-plan. | Updated |
| D3 | 37 | "I'd recommend the latest Sonnet or Terra level models for this work." | A preference in the author's voice, with no violation condition. "this work" can mean the search or the whole planning run. It is also on the watchlist (W2). | (a) **Recommended:** a default: "A search delegate runs on the latest Sonnet- or Terra-tier model unless the user names another." (b) Delete it and let the harness pick. (c) Keep it as advice, reworded: "Suggested model for a search delegate: the latest Sonnet- or Terra-tier model." | Updated |
| D4 | 17 | "Interview the user relentlessly until you reach a shared understanding." | VIRTUE: no output violates "relentlessly" or "shared understanding". L39 already holds the checkable form (the frontier is empty and the user confirmed the summary). | (a) **Recommended:** keep it as the one-line role sentence, as you did for push-plan's L12. (b) Delete it; L39 carries the rule. | Updated |
| D5 | 5 | "disable-model-invocation: true" | This field is Claude Code's. Codex's own control is `policy.allow_implicit_invocation` in `agents/openai.yaml`, and it defaults to true (`~/.codex/skills/.system/skill-creator/references/openai_yaml.md`). No skill in this repo has an `agents/` folder. **Unverified:** whether Codex also honours the Claude Code field; I found no mention of it in Codex's skill-creator. If it doesn't, Codex can start make-plan and execute-plan on its own. | (a) Add `agents/openai.yaml` with `allow_implicit_invocation: false` to make-plan and execute-plan. (b) Leave it, and treat it as a watchlist item until you see Codex start one unasked. | Updated. I think including both like this works. |
| D6 | 43 | "if it's a prior version of the same plan, update it in place" | Three things are unstated. (1) Updating a plan that is EXECUTING or EXECUTED rewrites stages and criteria under a run in flight. (2) Nothing says whether an update keeps or resets `Status`, `Created` and `Draft Review rounds`. (3) A completed plan is renamed `<stem>.complete.md` (push-plan L76), so its name no longer counts as taken, and a new plan can reuse the stem and collide at push-plan's rename. No observed failure (n=0). | (a) **Recommended. Adds:** "Update it in place only while its `Status` is DRAFT or READY; for any other status, ask. An update sets `Status: DRAFT` and keeps `Created` and `Draft Review rounds`. A name also counts as taken when `<stem>.complete.md` exists beside it or in a `complete/` or `finished/` subfolder." If D12 is (a), OUTLINE joins DRAFT and READY. (b) Leave as is. | updated. |

Part B, the additions (D7–D14). The rows that follow from each choice are in "Part B":

| ID | Topic | Context | Options | User decision |
|---|---|---|---|---|
| D7 | Where the log lives | The log is 32% of the lines in Laurel's plans (median 390 lines per plan). execute-plan, push-plan, review-loop and council-review all write to it. | (a) **Recommended:** `<plan-file-stem>.log.md` beside the plan. Two downstream changes make it work: push-plan moves the log with the plan, and execute-plan never lists a `.log.md` file as a plan. (b) `logs/<plan-file-stem>.md` in a subfolder, which keeps the plan folder's listing clean but separates the pair. (c) Keep the `## Progress Log` section in the plan. | Ultimately going with A, but I think I formalized it slightly in my rewrite |
| D8 | Draft review history | review-loop keeps its ledger "in your working notes" (review-loop L65), and the template has no place for it. Two plans (n=2) put it in the plan anyway: `volumetric-lighting-plan.md` has "Review notes. Applied after the last review round (not re-reviewed)" under Risks and a 2026-11-07 review entry in its Progress Log before execution began; the audio plan has "Earlier late fixes, now reviewed" under Risks. | (a) **Recommended:** review-loop writes `### Draft review round: <N> (<model>[ on <effort>])` entries to the log, with the findings and your rulings. (b) Leave it; only the counter is kept. | (a) |
| D9 | Completion record | Median 80 lines, maximum 278, and it restates the log. Readers: push-plan L43 (PR body), push-plan L75 (adds the PR link), execute-plan L23 (treats an existing record as "already ran"). | (a) **Recommended:** keep it in the plan as a summary of the log: one header line, then at most one line per stage, the Deviations, the final gate result and the pending Post-Acceptance count. A finished plan then says what landed without the log open. (b) Move it to the end of the log, so the plan changes only in `Status` and the Post-Acceptance table after READY. (c) Drop it; push-plan builds the PR body from the log. | Accepting (a), with the notice that so far I'm only correcting make-plan this round, and most of this work actually lands in updating the other skills which are coming next. |
| D10 | What in Design binds the executor | execute-plan L34 logs "Any choice the plan does not specify, or that contradicts it" as a `Deviation:`. Laurel's plans hold 454 such lines, 104 in one plan. In my sample of about 20, both kinds appear: choices the plan was silent on, and plans contradicting themselves. Design is 36% of the body and Stages 26% in the 15 files that record draft rounds. | (a) **Recommended:** split `## Design` into `### Commitments` (binding) and `### Approach` (advice), and keep `### Alternatives rejected`. The executor logs a `Deviation:`, which needs your ruling, only for a departure from `## Original request`, `### Commitments`, `## Seams`, a stage's verification commands or `## Pre-Acceptance criteria`. Anything else it does differently, or that the plan left open, is a `Choice:` line, for information. A plan review treats a finding against `### Approach` as a Nit. Cost: an error in the Approach is found at code review, not plan review. (b) Keep one Design section and change only execute-plan: silent-plan choices become `Choice:`, contradictions stay `Deviation:`. (c) Leave as is. | I think I got (a) written out well. |
| D11 | When to raise a split | Stage count does not track draft review rounds in Laurel: the six plans with 6 or more rounds have 6–9 stages, and the 17- and 11-stage plans took 2 rounds. Body length tracks better: a 1,000-line threshold catches 5 of those 6, plus one 2-round plan. Length is known only after writing. | (a) **Recommended:** no stage threshold. Every confirmation summary states the stage count and one line on where the work could be cut into two plans that each merge on their own, or `no clean cut`. After writing, Finish reports the body length and offers a split above 1,000 lines. (b) Ask about a split only above N stages (8 is Laurel's 75th percentile), plus the same length offer. | Accepted (a) |
| D12 | Later plans in a sequence | The round-2 sequence wrote seven plans on 2026-11-05. Shown: the last plan's Stage 0 has the executor "Re-read on master" what earlier plans changed, and a 2026-11-07 loop re-reviewed plans 4–7 after an earlier plan's amendments. Not shown: that this explains the round counts. Plan 2 (audio) depends on nothing and took 7 rounds. | (a) **Recommended:** write in full only the plans that depend on nothing. Write each later plan as an outline (`Status: OUTLINE`: its slice of the request and decisions), and finish it with `/make-plan <outline path>` once the plans it depends on are merged. Cost: you come back to make-plan once per plan. (b) Write every plan in full up front, as now. | (a) |
| D13 | Name of the binding subsection | Only if D10 is (a). Laurel already uses "contracts" for its architecture docs (`current-contracts.md`). | (a) **Recommended:** `### Commitments` and `### Approach`. (b) Your wording. | I like (a) |
| D14 | Plans already in flight | Only if D7 is (a) or (b). Three Laurel files that are not complete have a `## Progress Log` section: `volumetric-lighting-plan.md` (READY), `particles-and-decals-plan.md` (EXECUTED) and the sequence file (DRAFT). BattleMarbles has none. | (a) **Recommended:** move those three logs into log files once, after particles-and-decals is pushed. The skills then know one layout. (b) Every skill keeps a fallback: no `Log:` line means the log is the plan's `## Progress Log` section. | Actually, I should be finishing off the Laurel plans under the current skill paradigm, so we shouldn't have to worry about in-flight plans. For any of the rest, I'll issue a fresh "make plan" run with the caviate that the make plan skill was updated since creating the original plan, the goal is to rewrite the plan following the new implementation. |

---

# Part A — the existing text

## Cut (3) (All of the below were accepted)

| ID | Line | Text | Why | Risk if cut |
|---|---|---|---|---|
| X1 | 13 | "If the plan location ends with .md, use that as the file name for the plan (see Phase 2)." | DUPLICATE of L43 "Use the filename provided if a specific name was included in the `<plan location>` argument." | None: L43 carries the rule, in the phase that writes the file. |
| X2 | 108 | "Each review round increments `Draft Review rounds` (the review-loop skill also calls this out; don't double-count review rounds)." | DUPLICATE of review-loop L74 "increment `Draft Review rounds` after each round if reviewing the plan itself". review-loop runs the rounds, including a `/review-loop` you start later on a written plan, so it should own the count. | None while review-loop L74 stays. L74 calls itself "a restatement of the rule inside of make-plan"; that note goes too (see Downstream). |
| X3 | 80–81 | "These are the criteria you can check yourself, on this machine, without getting any outside assistance." | DUPLICATE of the sentence before it: "Only evidence the local machine can produce before a push belongs here". | Low: L84's "does require outside assistance" loses the phrase it echoes. The rule stays in L79–80. |

## Closing check, 2026-11-11

Re-read against the working tree: 142 lines, uncommitted. Line numbers are the current file's. F1–F9 are all closed. This check was done by the auditor alone.

**Left (4):**

| ID | Line | Current | Problem | Proposed | User Note |
|---|---|---|---|---|---|
| C1 | 21 | "Do not push. The Plan files should be committed when written, but stop at that point." | New in this round. make-plan usually runs on the default branch, so the commit lands there. push-plan L19 says "Never commit to or push the default branch", and execute-plan L26 checks out the default branch, runs `git pull`, then branches. The plan reaches the remote through the squash merge, renamed to `.complete.md`, so the local default branch keeps its own unpushed commit of the DRAFT file. The next `git pull` merges or rebases the two, and the old plan file comes back beside the completed one. Not observed (n=0); it follows from the three lines. | "Do not commit or push. /execute-plan commits the plan and its log as the first commit on the plan's branch." execute-plan L25 then needs its one-file exception widened to the plan and its log, which is already in Downstream. | Did my own version, but accepted. |
| C2 | 141 | "A command to kick off project execution in a new thread for fully written and 'READY' plans" | With no review loop a plan is still DRAFT when Finish runs, so read strictly no command is printed in that case. execute-plan L23 already handles a DRAFT plan by asking you to confirm. | If that is what you want, keep it and put READY in backticks. Otherwise: "for each fully written plan, with its `Status`". | took a hybrid approach, added to line 140 as well|
| C3 | 79–80 | "Number each one (`C1`, `C2`, …).\"" / "so a stage can name them.>" | A stray `."` from the paste splits the sentence. | "Number each one (`C1`, `C2`, …) so a stage can name them.>" | fixed |
| C4 | 51 | "keeps `Created` and `Draft Review rounds`" | The header field is now `Draft Review Rounds` (L64, L135). | "`Draft Review Rounds`" | fixed |

## Final review, 2026-11-11

Re-read against the working tree: 138 lines, 9,628 bytes, uncommitted. Line numbers in this section are the current file's. Every row in the sections below is closed unless it is listed here. An independent checker read this section and the skill; see "Third pass" at the end of the sheet.

**Closed since the third look:** M3 (one name, Progress Log), M6, most of M7, A5 (L54). M1, M2, M4 and M5 landed in your form; F3, F4, F5 and F2 are what is left of them. A3 is deferred to execute-plan's pass.

**Left (9).** F1 is the one that matters. F7 and F8 are small and real. The rest are polish.

| ID | Line | Current | Problem | Proposed | Violation condition | User Note |
|---|---|---|---|---|---|---|
| F1 | 97–101 | "Each stage names its files, its consumer migrations, and how to verify it (build/test/testbed command)." … "Break down each stage like the overall design is broken down: into binding `Commitments` that require `Deviations` and an `Approach` that offers advice for how to start and approach implementing the stage" | Four problems. (1) The two sentences don't meet. The first lists files, consumer migrations and verification; the second splits the stage into Commitments and Approach; nothing says which of the three goes where. L82 makes "files touched" advice. execute-plan L41 treats "a stage's verification command" as binding ("a Deviation for the user to rule on"), and L35 lands "Consumer migrations named in a stage" in that stage's commit. (2) "binding `Commitments` that require `Deviations`" reads as the reverse of L75. A commitment doesn't require a deviation; a departure from one is logged as `Deviation:`. (3) No form is given, and the whole rule is inside the `<…>`, which is replaced when the plan is written. A written plan would not say which part of a stage binds. A `### Commitments` heading can't be reused inside a stage either: 34 of Laurel's 69 plans with a `## Stages` section head each stage `### Stage <N>` (231 headings; the rest use numbered lists), and two headings with one name are ambiguous. (4) Nothing stops a stage restating the Design commitments in full, and two copies can disagree. | A fixed line under `## Stages`, outside the `<…>`: "In every stage, `Commitments:` and `Verify:` bind as `### Commitments` does; `Approach:` is advice." Placeholder: "Numbered, independently verifiable stages, each under `### Stage <N> — <what exists when it is done>`, with four labelled parts. `After:` the stages it needs, or `none`. `Commitments:` the Design commitments this stage lands, by number, its consumer migrations, and anything binding in this stage only; `none` if none. `Approach:` the files it is expected to touch and where to start. `Verify:` the exact build/test/testbed commands this machine can run, and what counts as a pass." In L76–78, add: "Number each one (`C1`, `C2`, …)." so a stage can name them. **Adds** the fixed line, the heading form, the four labels and the numbering. The label is `After:` because `Depends on:` already means plans (L52, L62). Nothing execute-plan L32–43 reads is lost. | A written plan without the fixed line, a stage with no `Verify:` part, a verification command under `Approach:`, or a Design commitment copied out in full inside a stage. | I think I got this one. |
| F7 | 52 | "A later `/make-plan <outline path>` run finishes an outline. It first checks that each plan in `Depends on` has merged (its `<plan-file-stem>.complete.md` is on the default branch); if one has not, it says which and stops." | The check sits in Phase 2, after the grill. Read in order, the user is interviewed and then told a dependency has not merged. It also doesn't say where to look; L50 names beside the plan and the `complete/` and `finished/` subfolders. | Move it to L13: "If the plan location is an `OUTLINE` plan, first check that each plan in its `Depends on` has merged: its `<plan-file-stem>.complete.md` is on the default branch, beside the plan or in a `complete/` or `finished/` subfolder. If one has not, say which and stop." | A question asked about an outline whose dependency has not merged. | Moved, but I made it line 14. |
| F8 | 50 | "Use the filename provided if a specific name was included in the `<plan location>` argument" … "If it is a different plan, pick a more specific name." | The two meet when the name you gave is taken by a different plan: the second silently replaces your file name. The taken-name test also runs after you confirm the summary, so an update that drops a READY plan to DRAFT is not in what you confirmed. | "If it is a different plan, pick a more specific name; if the user gave the name, ask." Optional: "The summary names the file to be written and, for an update, its current `Status`." | A plan written under a name other than the one the user gave, with no question asked. | Updated, didn't use the optional. |
| F2 | 50, 63, 84, 103, 108, 116, 120, 131 | "### Alternatives rejected" / "## Pre-Acceptance criteria" / "## Post-Acceptance verification" / "## Risks & Open questions" / "## Completion record" / "Draft Review rounds: 0" | Your M5 note says every title is title case now. These five template headings and the header field (L63, and L50's mention of it) are not. L131 already writes "Draft Review Rounds". Named elsewhere in their current case: `## Pre-Acceptance criteria` (execute-plan L41, L49), `## Post-Acceptance verification` (execute-plan L40; push-plan L46, L74, L115), `## Completion record` (execute-plan L56, L58, L61; push-plan L43, L75), `Draft Review rounds` (review-loop L74). No sibling skill names `### Alternatives rejected` or `## Risks & Open questions`. `Skills/instruction-review/assets/gates.example.json` lists four of these headings, and it matches case-insensitively. | Your call on when. Changing all six now leaves a case-only mismatch with execute-plan, push-plan and review-loop until their passes. Leaving the four named ones until then keeps the skills in step and the template mixed. Either way it is cosmetic: Laurel's finished plans all have the old case. | A written plan whose headings differ in case from the template. | I think I got them all. |
| F3 | 131 | "`## Draft Review Round: <Draft Review Rounds Number> (<reviewer model>[ on <effort>])`" | What is left of M1. It doesn't say whether the number is read before or after review-loop L74's "increment `Draft Review rounds` after each round". Read before, a new plan's first entry is round 0. | After the heading: "The number is the plan's `Draft Review rounds` value once that round is counted." | A `Draft Review Round: 0` entry, or two entries with one number. | Added. |
| F9 | 46, 117 | L46 "every branch visited, nothing left silently assumed" / L117 "each decision left for later with who makes it and when" | L3 and L46 say every decision is settled; the template has a place for decisions that are not. Low risk. | L46: "every branch settled, or deferred by the user with who decides and when". | A deferred decision in the plan that the user did not agree to defer. | I like it|
| F4 | 13, 50 | "Use the filename provided if a specific name was included in the `<plan location>` argument, or provide a `<kebab-case-topic>` if one wasn't." | What is left of M2. The sentence doesn't say the kebab-case topic is the `<plan-file-stem>`, and `<plan location>` is a folder in one clause and a file path in the next. Low risk; an agent will infer both. L50 is 114 words by the scanner's count. | "…, otherwise `<plan-file-stem>` is the kebab-case topic." A paragraph break before "If the name is taken" would split the densest paragraph in the file. | None. | Good wording. |
| F5 | 3 | "Grill the user about a piece of work until every design decision is settled, then creates a planning document." | What is left of M4. One verb is imperative and one is third person. | "Grills the user …, then creates a planning document." | None; packaging. | Fixed |
| F6 | 16, 17, 26, 50, 52, 62, 100, 101, 137, 138 | — | Wording only. L16, L17 and L137 have no closing full stop, and L101 has none before `>`. L26 "(Use" is capitalised mid-sentence. L50 joins two sentences with a comma at "`.md`, if a plan location". L100 has a trailing space. L138 needs a comma after "lines". L52 writes `<plan stems, or none>` and L62 writes `<plan-file-stems, or none>`. | — | — | i think I got them all. |

**Low, your call. No row unless you want one:**
- L121 "(filled in by /execute-plan when the work lands.)" is in parentheses, not `<…>`, so it stays in every plan. execute-plan L23 treats "an existing completion record" as a sign the plan already ran. It was the same before your edits; settle it in execute-plan's pass. | good call. I put in in <>.
- The Post-Acceptance row format (L112–113) is in placeholder text only. A plan written with `none` gives execute-plan L40 and push-plan L74 no format to add a row in. A fixed table header line under L109 would carry it. | I would think that if there was none for post acceptance, then execute plan and push plan wouldn't need a table to add a row to? I think this gets cleared out not by making their commitments part of the table, but by having them put these style of commitments that would exist even if this was a "none" a standard tag note that they leave at the bottom, we can do the specifics when we get to that plan.
- For several plans, three things are unstated: how the later plans are named, whether an outline gets a log file, and whether the review loop runs once per full plan. "the cut line" (L52) is L46's "where the work could be cut". | I'm not sure there's an elegant soluton for this one. I think I'm going to have to trust me, the user, to invoke the review loop as "review loop each plan with Sonnet" in the main thread, that way I get full control of how the reivew loop happens. For the rest of the comments, I can't think of a clean solution, other than it seems implied that if you split a plan, each plan gets a different kebab-case-topic as it's name.
- Finish prints `/execute-plan` for a plan that is still DRAFT when no review loop ran, and execute-plan L23 then asks you to confirm. That is your earlier decision; Finish could state the plan's `Status`. | to be honest, this line is supposed to just be more convienent when these plans resolve and I only have my cell phone handy, so I can copy and paste the command and get a new window running. I updated it to be clear.
- The hard rules say not to push and say nothing about committing the plan and its log. | This is my lack of git knowledge. I added a line to the hard rule.
- Pairs of names for one thing: "free-form format" (L32) and "prose-format" (L42); "unrelated plan" (L18) and "different plan" (L50); "planning document" (L3) and "plan document" (L138); "owner" (L118) for the user. | I think I normalized all of them

**A3, explained.** The template's `## Completion record` line says "(filled in by /execute-plan when the work lands.)". You accepted D9 (a): the record becomes a short summary of the progress log. A3 would have said that in this line. execute-plan writes the record, so its pass is the right place, and nothing is needed in make-plan. | Based on the above, I turned the line into a <> note, so the make-plan skill has context for what the field is, but the text won't be written any more.

**Checked and fine:** L54's citation rule. The fixed lines that stay in every plan (L75, L81, L109, and the header's `Depends on:`). L52's outline rules against L50's update rule and L130's review loop. `agents/openai.yaml`. Hard rule 2 against L125. Scanner: 35 directive lines, 11 flagged, 8 compound, 9 long.

## Third look, 2026-11-11 (after your second round of edits)

Re-read against the working tree: 134 lines, 9,301 bytes, uncommitted, plus the new `agents/openai.yaml`. Line numbers in this section are the current file's. The sections below it keep the 130-line version's numbers; their rows are closed unless listed here. This re-read was done by the auditor alone and was not independently checked.

**Closed:** N1–N8, R1–R7, R9, the Hard rules block, and every small fix except the ones below. `agents/openai.yaml` holds the two `policy` lines and the frontmatter copy is gone; T5 is still the test that it works in Codex. No trailing spaces remain. The log entries make-plan writes are all `##`.

**Left (7):**

| ID | Line | Current | Problem | Proposed | User Note |
|---|---|---|---|---|---|
| M1 | 127 | "`## Draft review round: <N> (<reviewer model>[ on <effort>])`" | The second half of N9. `<N>` is still undefined: review-loop counts rounds per loop from 1, and `Draft Review rounds` counts across loops. A second loop writes a second "round: 1". | Add: "`<N>` is the plan's `Draft Review rounds` value after that round's increment." | I did my own spin on it, but accepted |
| M2 | 50 | "Write the plan to `<plan location>/<plan-file-stem>.md`" … "defaulted to `./docs/plans/<kebab-case-topic>.md`" … "`<stem>.complete.md`" | Three names again. `<plan-file-stem>` is never said to be the kebab-case topic; that now appears only in the default-folder clause. | "Write the plan to `<plan location>/<plan-file-stem>.md`. `<plan-file-stem>` is the kebab-case topic unless the argument names a file. With no plan location, use the folder the project's AGENTS.md names, otherwise `./docs/plans/`." Then `<plan-file-stem>.complete.md` at the end of the paragraph. | I tried my own hand at this one, too |
| M3 | 120, 122, 134 | "## Implementation Log" / "`# Progress log: <plan title>`" / "not including the implementation log" | The skill calls it the implementation log and the file's own title calls it the progress log. The other four skills say Progress Log. | One name in all three places. | Should be fixed to Progress Log everywhere |
| M4 | 3 | "Grill the user about a piece of work … then create a planning document. Use when the user invokes /make-plan." | The "Use when" clause is in. The voice is still imperative; checklist §3 asks for third person. | "Grills the user … then creates a planning document. Use when the user invokes /make-plan." | Fixed |
| M5 | 63, 52 | "## Original Request" | The heading changed from `## Original request`. Nothing breaks: no other skill names this heading. It is now the only title-case heading in the template ("Pre-Acceptance criteria", "Completion record"), and every existing Laurel plan has the lower-case form. | Your call. Lower-case matches the rest. | I think I made every title title-case now. It's how it should be, really |
| M6 | 17, 121 | "Write only plan documents. Change no other file." | "plan documents" is not defined, and L121 has the skill create a log. Low risk, since L121 is explicit. | "Write only plan files and their logs. Change no other file." | Updated to also align with always calling it the progress log |
| M7 | 15, 16, 46, 134 | — | Wording only. L15 "Hard Rules" against "Hard rules" in the three sibling skills. L16 has no full stop. L46's parenthesis joins two sentences with a comma. L134 "Report" is capitalised mid-sentence, and "not including the implementation log" can go because the log is a separate file. | — | Corrected to title case everywhere (most words capitalized, small articles like "the" or "then" left lowercase.) I think I cleared up the rest of the grammar. |

**Still open from Part B, with no note from you:** A3 (completion-record placeholder; can wait for execute-plan), A5 ("Cite code by path and symbol name, never by line number"), A6 (L95 "Each stage names its files" doesn't say whether a stage's file list binds now that Approach is advice).
A3 - I don't quite understand this one, but yeah its contents will be defined in execute-plan.
A5 - I think I see what you are saying, and I added the line to Phase 2
A6 - I think I see the problem here. I tried to mirror the overal plan design and separate the stages into "commitments" and "approach", to keep the overall flexability up.

**`###` entries (your N9 question).** make-plan has none. The ones left are all in the other skills, for their passes: execute-plan L42 and L54, push-plan L37, L47, L48, L64 and L68, review-loop L75, council-review L126.

**Checked and fine:** hard rule 5 "Do not push" agrees with review-loop L94 ("Do not push during the loop"). `Depends on:` is in the header (L60) and in L52. Scanner: 34 directive lines, 11 flagged, 8 compound, 9 long; L50 is the densest paragraph, and M2 splits it. (I think this got updated along with the udpate done in M2)

## Fresh look, 2026-11-10 (after your edits)

Re-read against the working tree: 130 lines, 9,240 bytes, uncommitted. From here to the end of Part A, line numbers are the edited file's. D1–D14 and the Cut table above keep the original file's numbers.

- **Landed:** D1, D2, D3 (c), D6, X1, X2, X3. D4 landed in your form (L19 drops "relentlessly" and keeps the sentence). From Part B: the log file, the Design split, the stage count and cut line, the 1,000-line offer and `Status: OUTLINE`.
- **Still open from the first pass:** R1–R7, R9, the Hard rules block, A3, A5, A6, A9, and the unlanded halves of A8 and A10.
- **Withdrawn:** R8. Its line left the template with the `## Progress Log` section.
- **New:** nine rows (N1–N9) on text the edits added or dropped.

**The edited skill is already live**, because `~/.claude/skills/make-plan` and `~/.codex/skills/make-plan` are symlinks to this folder. Until the other skills have their pass, a plan written now meets these:

- execute-plan L25 stops on a dirty tree unless "the only uncommitted file is the plan file itself". make-plan now leaves two uncommitted files, the plan and its log. push-plan L31 has the same one-file exception. Committing both files before `/execute-plan` avoids the stop.
- execute-plan L42, push-plan L64, review-loop L75 and council-review L126 write to a `## Progress Log` section in the plan, and execute-plan L24 and push-plan L37 read it. The likely result is that execute-plan recreates the section, and the plan ends up with two logs.
- council-review L28 defines a plan run as one where "the plan file has a `## Progress Log`".

## New since the edits (9)

| ID | Line | Current | Problem | Proposed | Violation condition | User Notes |
|---|---|---|---|---|---|---|
| N1 | 45 | "if it's a prior version of the same plan, Update it in place only while its `Status` is DRAFT, OUTLINE, or READY; for any other status, ask." | **A rule was dropped.** The old line ended "otherwise pick a more specific name. Never overwrite an unrelated plan." The D6 edit replaced the whole tail, so a taken name that belongs to a different plan now has no instruction. D6 was meant to replace only "update it in place". | After "keeps `Created` and `Draft Review rounds`.": "If it is a different plan, pick a more specific name." The "Never overwrite an unrelated plan" sentence goes in the Hard rules block (see Reorder), or back here if you don't add the block. | An unrelated plan file overwritten. | Updated |
| N2 | 6–7 | "policy:" / "allow_implicit_invocation: false" | **D5 is not closed by this.** Codex documents the field in `agents/openai.yaml` (`~/.codex/skills/.system/skill-creator/SKILL.md` L92: "`agents/openai.yaml` can provide UI-facing metadata … along with invocation policy"). Codex's own `review-agent` skill has only `name` and `description` in its frontmatter and keeps `policy` in `agents/openai.yaml`. Codex's validator rejects the key in frontmatter: `quick_validate.py` L40 allows only `name`, `description`, `license`, `allowed-tools` and `metadata`. `argument-hint` and `disable-model-invocation` already failed that check. **Unverified:** what the Codex loader does with it at run time; the validator is an authoring tool. | Create `Skills/make-plan/agents/openai.yaml` holding the same two lines. The frontmatter copy does no harm in Claude Code and can stay or go. D5 (a) also named execute-plan, which has no `policy` anywhere yet. T5 tells you whether it worked. | T5 fails: Codex starts the skill unasked. | I think I got this one right, the folder was created. We'll get to execute-plan when we get to it going down the list, but technically that note is accepted, too. |
| N3 | 77 | "### Alternatives rejected`" | A stray backtick ends the heading. L49 says "keep the headings exact", so plans will copy it. | "### Alternatives rejected" | A written plan whose heading ends in a backtick. | good Catch! |
| N4 | 66–75 | L67–70 "this section is for the required commitments synthesized from that grilling section. This is the design goals of the plan, and deviations from these commitments are logged in future steps as `Deviation:` and require User authorization." / L73–74 "affected projects/files, new/changed APIs, how it respects the repo's contracts" | Three problems. (1) Nothing says what a commitment is. "required commitments" and "design goals" don't tell the writer what goes here and what goes under Approach. (2) The `Deviation:` rule is for the executor, and it sits in placeholder text that is replaced when the plan is written. R6 has the same fault, and there no written plan carried the sentence. (3) "new/changed APIs" and "how it respects the repo's contracts" are still under Approach, which L74–75 makes advisory. As written, a public API change does not bind. | Under `### Commitments`, a fixed line that stays in every plan: "Binding. A departure is logged as a `Deviation:` and needs the user's ruling." Placeholder: "What another module, a user or a later plan can observe once this lands: public API, file and wire formats, settings, defaults, diagnostics, and how the change respects the repo's contracts." Under `### Approach`, a fixed line: "Advice. The executor may build it differently." Placeholder: "Where the work can start: projects and files touched, internal structure." Both fixed lines describe execute-plan after its pass. Today execute-plan L34 logs a `Deviation:` for "Any choice the plan does not specify", Approach included, and carries on without asking. | A public API, format, setting or default that appears only under Approach, or a written plan without the two fixed lines. | I think I got this updated |
| N5 | 47, 122, 128 | L47 "If the circumstances has required the creation of multiple plans, write in full only the plans that depend on nothing. Write each later plan as an outline with a `Status: OUTLINE` indicator. These plans are designed to be rewritten as their dependent plans land" | Five problems. (1) No trigger: nothing says what makes it "multiple plans". L41 reports a cut and never asks you to choose. (2) "their dependent plans" is backwards. An outline waits for the plans it depends on. (3) Nothing says what an outline contains. (4) Nothing records which plans each plan depends on, so "depend on nothing" can't be checked in a later run, and nothing checks that those plans have merged. (5) L122 invokes review-loop "on the plan file" and L128 ends with "the plan file path", both singular. If a loop approves an outline, review-loop L90 sets "`Status: READY`" and execute-plan L23 lets it through. | "If the user asked for more than one plan, in the request or after seeing the cut line, write one plan file per plan. Each has a header line `Depends on: <plan stems, or none>`. Write in full only the plans whose `Depends on` is `none`. Write each other plan with `Status: OUTLINE` and only `## Original request` filled in. Run the review loop only on plans written in full. A later `/make-plan <outline path>` run finishes an outline. It first checks that each plan in `Depends on` has merged (its `<stem>.complete.md` is on the default branch); if one has not, it says which and stops." **Adds** the `Depends on:` line (from A9) and the outline's contents and merged check (from A10). Finish then lists every plan written and gives the `/execute-plan` command for the full ones. | A member plan with no `Depends on:` line, an outline with `## Design` filled in, or an outline with `Status: READY`. | I think I got all of these |
| N6 | 117–119 | "Once the plan has been written, Create a second log file called `<plan-file-stem>.log.md`" / "Make it's first entry `# Plan Created: <plan-file-stem>.md (<model>[ on <effort>])`" | Four problems. (1) L45 allows an update in place, and "Create" on that run replaces a log that may hold draft review rounds. (2) "a second log file" reads as a second log; it means a second file. Where it goes is unstated. (3) The first line names `<plan-file-stem>.md`, and push-plan L76 renames that file to `<plan-file-stem>.complete.md`. The plan's title survives the rename. (4) The section is "Implementation Log" and L129 says "implementation log"; execute-plan, push-plan, review-loop and council-review all say "Progress Log". Pick one name before the downstream passes. | "After writing the plan, create `<plan-file-stem>.log.md` beside it. Its first line is `# Progress log: <plan title>` and its first entry is `## Plan created: <today> (<model>[ on <effort>])`. If the log already exists, keep its entries and append `## Plan updated: <today> (<model>[ on <effort>])`." **Adds** the update case. | A plan with no log file beside it, or an existing log replaced. | Updated |
| N7 | 123–124 | "After each draft review round, log the comments in the implentation log under the heading `## Draft review round: <N> (<model>[ on <effort>])` for the model invoked in the review loop." / "(`ACCEPTED (<model>[ on <effort>])` or `REJECTED (<model>[ on <effort>]): "<Reasons>"`)" | Three problems. (1) Ownership, the same as X2. review-loop runs the rounds, and a `/review-loop` you start later on a written plan never reads make-plan, so its rounds go unlogged. D8 (a) puts this in review-loop. It works here as a stopgap; when review-loop gets its pass, move both lines there and cut them here, or both skills write the entry. (2) L124's `<model>` doesn't say whose. L123's is the reviewer; this one is you. (3) ACCEPTED and REJECTED are a second vocabulary: review-loop L84's ledger uses "`fixed:`\|`disagree:`\|`declined: <evidence>`". | Stopgap wording: "After each draft review round, append to the log `## Draft review round: <N> (<reviewer model>[ on <effort>])`, then each finding with your ruling in review-loop's ledger words." Your call on the vocabulary; the point is one set. | A review round with no log entry, or two entries for one round. | good call on the double-vocab. Updated with an expectaton that we'll get to review loop soon as well to finalize the vocab there |
| N8 | 15 | "If neither the arguments nor the conversation describe the work, ask for a description and stop until you have it." | `/make-plan <existing plan path>` in a new thread has a location and no description, so this line stops and asks, although the file holds the request. That is the path L45's update and L47's "subsequent make-plan runs" both take. | **Adds:** "An existing plan at the plan location counts as the description." | A request for a description when the argument is an existing DRAFT, OUTLINE or READY plan. | Makes sense, added |
| N9 | 119, 123 | "`# Plan Created: …`" / "`## Draft review round: <N> …`" | Two things to settle before four other skills write into the same file. (1) Heading level. These are `#` and `##`. Every sibling entry is `###`, because it sat under `## Progress Log`: execute-plan L42 "`### Stage <N> — <done\|blocked\|skipped>`", push-plan L64, review-loop L75, council-review L126. (2) `<N>` is undefined. review-loop counts rounds per loop from 1, and `Draft Review rounds` counts across loops (L45 keeps it through an update). A second loop writes a second "round: 1" unless `<N>` is the plan's counter. | One level for every entry in the log: `##`, under a `#` title line (N6). `<N>` is the plan's `Draft Review rounds` value after that round's increment. | Two entries with the same round number, or entries at mixed heading levels. | I agree with the comment here. I think I caught all of them, I'm not seeing any `###` in the progress log notes any more, but do check that I haven't missed anything |

## Rewrite, still open (8)

The text of each of these is unchanged by your edits, except L41 (R5). Only the line numbers moved.

| ID | Line | Current | Problem | Proposed | Violation condition | User Notes |
|---|---|---|---|---|---|---|
| R1 | 3 | "Grill the user about a piece of work until every design decision is settled, then create a planning document. Default to ./docs/plans" | Packaging (checklist §1 and §3): imperative voice, no "when to use" clause. **New reason:** "Default to ./docs/plans" now disagrees with L45, which checks the project's AGENTS.md first. | "Grills the user about a piece of work until every design decision is settled, then writes a plan file for /execute-plan. Use when the user invokes /make-plan." | A description with no "Use when" clause. | Added |
| R2 | 15 | "Do not start executing the plan." | The highest-stakes rule is the last of four sentences in the paragraph, and "executing" has no check. | Hard rule: "Write only plan documents. Change no other file." Plan documents are the plan files and their logs. (See Reorder.) | A change to any other file during a make-plan run. | Updated |
| R3 | 27 | "If the question is difficult to represent as an `AskUserQuestion` or `request_user_input` style format (when the answer can't be expressed as a choice among 2–4 options or if the tools are unavailable for some reason)" | "difficult" is an adjective; the checkable condition sits in the parenthesis. | "When an answer can't be given as a choice among 2–4 options, or neither tool is available, ask in this free-form format:" | A choice question asked as prose while a question tool is available. | Updated |
| R4 | 39 | "Feel free to engage with T3 Code Delegates, or subagents, for doing more advanced searching if it would seem beneficial." | Three hedges ("Feel free", "more advanced", "if it would seem beneficial"). It is a permission, so say it as one. | "You may use T3 Code delegates or subagents to search the repository." | None; it is a permission. |
| R5 | 41, 61–62 | L41 "nothing left silently assumed" … "(Provide a plan summary and ask for confirmation)" / L61–62 "State any assumptions made in place of unasked questions." | The template lets the writer assume and say so. Nothing puts those assumptions in the summary you confirm, so one can first appear in the written plan. L41's new sentence lists what the summary includes, and assumptions are not in it. | **Adds** to L41: "The summary lists every assumption that will stand in for a question you did not ask." | An assumption in the written plan that was not in the confirmed summary. | Added |
| R6 | 100–107 | "where the result is appended (A docs/verification record placed in this section, either as part of the planning or added as an amendment as part of the /execute-plan skill." … "These are never completion gates and never blocking review findings; a missing result is recorded as pending, not as a pass." | Two problems. (1) "A docs/verification record placed in this section" joins a Laurel folder name (`docs/verification/`) to "this section", so where a result goes is unclear outside Laurel. (2) The "never completion gates" rule is for the executor and the reviewer, but it sits in placeholder text that is replaced when the plan is written. Of the 15 Laurel plans that have this section, none carries the sentence. | Keep L100–102's first sentence (what belongs here). Replace the rest with: "One row per item: what is checked, the exact command or the steps a person follows, what counts as a pass, and the result (`pending` until someone records it). Write `none` if there are no items." **Adds** a fixed line that stays in every plan, under the heading: "Not completion gates. A missing result is pending, never a pass, and never a blocking review finding." | A row with no pass condition, or a written plan whose section lacks the fixed line. | Added |
| R7 | 110–111 | "Known unknowns, decisions deferred to execution time, things that could invalidate the plan." | A deferred decision has no owner. The executor either guesses or stops. | "Risks that could invalidate the plan, and each decision left for later with who makes it and when (`executor, at Stage 3`; `owner, before Stage 5`)." **Adds** the decider and the stage. | A deferred decision with no decider or no stage. | I like it. Done |
| R9 | 4 | "argument-hint: <plan location> <description of the work to plan>" | It shows both arguments as required. L15 and L45 make the location optional, and L15 makes the description optional when the conversation describes the work. | "argument-hint: [plan location] [description of the work to plan]" | None; packaging. | Fixed |

Small fixes with no violation condition:
- Done: L15's double space.
- Still open: L39 capitalises "Repo" mid-sentence. L26 "rather than cramming": drop the phrase.
- L41 needs a full stop after "(Provide a plan summary and ask for confirmation)".
- L79 "this section can be left empty": write `none`, as L107 does. An empty section and a forgotten one look the same.
- L129 "(not including the implementation log)": the log is a separate file now, so the parenthesis can go.
- One thing has three names: `<kebab-case-topic>` and `<stem>` on L45, `<plan-file-stem>` on L118–119. L67 says "Original Request" and the heading on L57 is `## Original request`; "that grilling section" on L68 means the same section.
- Capitals mid-sentence: L45 "Update", L70 "User", L79 "Alternatives", L118 "Create", L129 "Report".
- Grammar and spelling: L47 "the circumstances has"; L68–69 "This is the design goals"; L75 has no full stop; L118 "implementations notes"; L119 "it's"; L123 "implentation".
- Trailing spaces on L78, L91, L95, L96, L102, L104, L105 and L122.

## Conflicts (2 open)

- **D1** and **D2** are resolved in the working tree (L15 and L45). (I think this should be cleared up now)
- **Open:** L3 "Default to ./docs/plans" against L45 "will either be defined in the project's AGENTS.md or defaulted to". R1 removes it. (Removed from L3)
- **Open until the downstream passes:** make-plan L118 puts the log in `<plan-file-stem>.log.md`; execute-plan, push-plan, review-loop and council-review address a `## Progress Log` section in the plan (see "Fresh look"). (understood, we'll do the review for these in series coming up next, and fix it then. This version is the one we want to go with.)

Seams that check out:
- make-plan L53 "Status: DRAFT" and execute-plan L23 ("If `Status` is not READY, stop and confirm with the user"): a plan with no review loop is confirmed by you at execute time. An OUTLINE plan stops at the same check, unless a review loop approved it first (N5).
- make-plan L122 invokes review-loop "on the plan file", and review-loop L90 sets "`Status: READY`" on approval.
- make-plan L128's `/execute-plan` command matches execute-plan's argument hint.
- With X2 cut, `Draft Review rounds` is incremented only by review-loop L74. Its note "this is a restatement of the rule inside of make-plan" now points at nothing (already in Downstream).

## Watchlist (3)

Rules that govern the interaction surface. They are not defects. If you see one violated, check the layer stack before writing another rule.

| ID | Line | Rule | Layer that could also control this | User Notes |
|---|---|---|---|---|
| W1 | 21–27, 29–35, 37 | Which question tool to use, how options are ordered and labelled, the free-form format, and "Ask the tool questions first". | The harness's own tool description. In this Claude Code session `AskUserQuestion`'s description already sets 1–4 questions, 2–4 options, "(Recommended)" first, and `preview` for code, so L21's "4", L23 and L25 repeat it there. Codex's `request_user_input` has its own limits, which I did not read. If a Codex run drops or truncates questions, replace the numbers in L21, L23, L26 and L27 with "the tool's limit", all four together. | Noted, but in testing this part out so far both versions seem to work |
| W2 | 39 | "Suggested model for a search delegate: the latest Sonnet- or Terra-tier model." | T3's orchestration rules and whichever models the harness exposes. | While this is the layer we want to use, we still need to tell the model which level to actually engage with. T3 will then send the request the right way |
| W3 | 128 | "End with: the plan file path, a 3–6 sentence summary, a command to kick off project execution". | Harness rules on response format and length. | rewritten slightly |

## Reorder

Still open. Add a `## Hard rules` block under the title, as execute-plan, push-plan and council-review have, highest stakes first:

1. Write only plan documents (R2, now in L15).
2. Write nothing before the user confirms the summary (L41).
3. "Never overwrite an unrelated plan." This sentence is no longer in the file (N1). Restore it in one place: here if you add the block, otherwise in L45.

L15 then holds only how to read the arguments.

## Keep as-is

1–2, 5, 8–11, 13, 17, 19, 21–25, 29–35, 37, 43, 49–66, 72, 81–87, 94–97, 99, 109, 115, 121–122, 126. Trailing spaces aside (L95, L96, L122).

Kept unless the row named is approved: 89–92 (A6), 113–114 (A3), 128 (N5).

Notes:
- L15 "only if it contains `/` or `\` or ends in `.md`": a description whose first word has a slash (`UI/UX pass on …`) would be read as a location. No observed failure (n=0), so no row.
- L39 names only `AGENTS.md`, as execute-plan and push-plan do. In Claude Code the harness loads CLAUDE.md itself. No observed failure (n=0), so no row. (In this case, it's a recent change that Claude falls back to AGENTS.md if CLAUDE.md is missing, so we can unify across agents now by just targeting AGENTS.md)
- L58–62 "Do not summarize away details" was examined and kept.
- L91 "(build/test/testbed command)" and L97 "local native fixtures" are Laurel vocabulary in a skill that also runs in the-fall. They are examples and do no harm.

## Packaging check (skill-spec-checklist)

- §1 Frontmatter: **fail** on the description row (third person, what and when); see R1. `argument-hint` and `disable-model-invocation` are Claude Code fields (R9). `policy` is a Codex field that Codex documents in `agents/openai.yaml` (N2).
- §2 Naming: pass.
- §3 Description: **fail**, no "when to use" clause (R1). 133 characters.
- §4 Body: pass (130 lines, no references).
- §5 Packaging: pass. Both harness folders are symlinks to this folder.

## Scanner notes (advisory)

Re-run on the edited file: 28 directive lines (was 22), 12 flagged (was 11), 7 compound, 10 long. By the scanner's count L39 and L45 are 97 words each, and L45 now carries the location default, the filename rule and the four update rules. Splitting L45 after "argument." would put the taken-name rules in their own paragraph.

## Part B rows against the edited file

| Row | State | Note |
|---|---|---|
| A1 | Landed in your form | `## Progress Log` is gone from the template. There is no `Log:` header line; the log is found by its name. That works and needs no row. |
| A2 | Landed in your form | L117–119: one first line (`# Plan Created: …`) in place of the two-line empty file. See N6 and N9. |
| A3 | Open, optional | L113–114 still reads "(filled in by /execute-plan when the work lands.)". The record's shape belongs to execute-plan L56–67, so this can wait for that pass. |
| A4 | Landed in your form | L66–79. See N4 and N3. |
| A5 | Open | "Cite code by path and symbol name, never by line number." It depends on no decision. |
| A6 | Open | L89–92 is unchanged: "Each stage names its files". With Approach now advisory, the line doesn't say whether a stage's file list binds. |
| A7 | Landed | L41. It reports the cut and does not ask you to choose (N5). |
| A8 | Landed in part | L129–130 has the offer above 1,000 lines. Finish does not report the line or stage count; that part is optional. |
| A9 | Open | No sequence file and no `Depends on:` line. N5 carries the header line, which L47 needs. The sequence file is separate and optional. |
| A10 | Landed in part | L45 and L47 write and update outlines. Missing: what an outline contains and the check that its dependencies have merged. N5 proposes both; N8 covers the argument. |

---

# Part B — additions you asked for

## Where each addition lives

| Addition | Tier | Why |
|---|---|---|
| The `Log:` header line and the Design split | The plan template, inline in SKILL.md | Needed on every run. |
| The empty log file | A deliverable, written with the plan | It rides with the plan and is read by other skills. |
| The stage count and cut line | Procedure in SKILL.md, at the end of Phase 1 | Runs every time, in the confirmation. |
| The sequence file and outline template | `assets/sequence_template.md` in the make-plan folder | Needed only when you choose a split, so it loads only then. |

## Proposed rows

Each row is an addition. "Depends on" names the decision that switches it on.

| ID | Depends on | Where | Proposed | Violation condition |
|---|---|---|---|---|
| A1 | D7 (a) or (b) | Template header, after `Draft Review rounds: 0` | A line `Log: <path of the log file>`. The `## Progress Log` heading and its placeholder (L100–103) leave the template. | A written plan with no `Log:` line, or with a `## Progress Log` heading. |
| A2 | D7 (a) or (b) | Phase 2, after the plan is written | "Write the log file at the `Log:` path with exactly these two lines, and write no entry." Line 1: `# Progress log: <plan title>`. Line 2: "Entries are written by /review-loop, /execute-plan, /push-plan and /council-review." It names the plan by title, not file name, because push-plan renames the file. The entry headings stay defined once each, in the skill that writes them. | A plan with no log file, or a log entry written by make-plan. |
| A3 | D9 (a) | Template, L97–98 | `## Completion record` with the placeholder "(filled in by /execute-plan as a summary of the log: a header line, at most one line per stage, the Deviations, the final gate result and the pending Post-Acceptance count. /push-plan adds the PR link.)" With D9 (b) or (c) the heading leaves the template. | With (a): a completion record that repeats verification output, or gives a stage more than one line. |
| A4 | D10 (a) | Template, L60–62 | `## Design` with three subsections. `### Commitments`: "What another module, a user or a later plan can observe once this lands: public API, file and wire formats, settings, defaults, diagnostics, and how the change respects the repo's contracts. Binding." `### Approach`: "How the author would build the Commitments: projects and files touched, internal structure. Advice: the executor may build it differently." `### Alternatives rejected`: "Each alternative and why it lost." | A public API, format, setting or default that appears only under Approach. |
| A5 | none | Phase 2, a rule for the whole plan | "Cite code by path and symbol name, never by line number." A plan is executed after other plans merge, and line numbers move. | A file extension followed by `:<digits>` in the plan (Laurel has 666 across 40 plans). |
| A6 | D10 (a) | Template, L72–75 | "Numbered, independently verifiable stages. Each stage states the outcome that exists when it is done, the Commitments it lands, its consumer migrations, the stages it depends on (`none` if none), and its verification commands. A file list in a stage is Approach." | A stage with no outcome, no verification command, or no dependency line. |
| A7 | D11 | End of Phase 1, in the confirmation summary | With (a): "The summary states the number of stages, and one line on where the work could be cut into two plans that each merge on their own, or `no clean cut`." With (b): the same line, only above N stages, asked as a question. | A summary with no stage count, or with no cut line where one is required. |
| A8 | D11 | Finish | "Report the plan's line count and stage count. If the plan is over 1,000 lines, say so and offer to split it." | A Finish report with no counts, or an over-length plan with no offer. |
| A9 | D12, either option | Phase 2, when the user chose a split | "Read `assets/sequence_template.md`. Write `<topic>-sequence.md` and one plan file per plan." The sequence file has the plan header (`Status`, `Created`, `Draft Review rounds`), so review-loop can review it as it did the round-2 sequence. Its sections are `## Original request` (the request and the decisions that apply to more than one plan), `## Plans` (a table: order, plan, what it delivers, depends on), `## Shared seams` and `## Risks & Open questions`. It has no `## Stages`, log or completion record. Each member plan's header gains `Sequence: <file>` and `Depends on: <plan stems, or none>`. | A split with no sequence file, or a member plan with no `Depends on:` line. |
| A10 | D12 (a) | Phase 2 and the top of the skill | "Write in full only the plans whose `Depends on` is `none`. Write every other plan with `Status: OUTLINE` and only `## Original request` filled in." And: "When the argument is a plan with `Status: OUTLINE`, check that every plan it depends on is merged: its `<stem>.complete.md` is on the default branch. If one is not, say which and stop. Otherwise run Phase 1 for that plan from the start, write the remaining sections and set `Status: DRAFT`." "Merged" is the test, not `Status: COMPLETE`, because push-plan sets COMPLETE before an optional merge. | A full Design written for a plan with an unmerged dependency, or an outline finished without a confirmed summary. |

Not proposed: a gate. `validate_artifact.py` could hard-fail a plan on a length cap or a missing log file (`gates.example.json` already has `max_words` and `companion_files`). The skill proposes a gate unprompted only on the third repeat of a correction, so ask if you want one.

## Downstream changes

make-plan defines the plan's layout and four other skills read it. Each row below needs its own change if you approve the decision named. These are located, not drafted; each skill gets its own pass.

| Skill | Line | Current | Change | From |
|---|---|---|---|---|
| execute-plan | 3 | "logging progress into the plan so an interrupted run can resume" | Into the plan's log. | D7 |
| execute-plan | 21 | "list the candidates and ask" | Never list a `.log.md` file or a `-sequence.md` file as a plan. Stop when given one. | D7, A9 |
| execute-plan | 23 | "If `Status` is not READY, stop and confirm with the user" | `OUTLINE` already stops here. Add a check that every plan in `Depends on:` is merged (A10's test). | D12 |
| execute-plan | 24 | "or the plan already has a `## Progress Log` with completed stages" | Read the log file. | D7 |
| execute-plan | 25 | "if the only uncommitted file is the plan file itself" | The plan file and its log. | D7 |
| execute-plan | 34 | "Any choice the plan does not specify, or that contradicts it, gets a `Deviation:` line in that stage's Progress Log entry" | `Choice:` and `Deviation:` as D10 (a) defines them. The entry is in the log file. | D10, D7 |
| execute-plan | 37, 42, 43, 49, 54 | "Append the stage's entry to `## Progress Log` as each stage lands" (L42) | Write to the log file. L43's "including the plan-file log update" becomes the log file. | D7 |
| execute-plan | 40 | "with its exact command and where its result will be recorded" | The result goes in the row's own result column. | R6 |
| execute-plan | 56–67 | "Fill in the plan's `## Completion record`:" | The shorter record (D9 a), a move to the log (b), or removal (c). L23's "(or an existing completion record)" follows. | D9 |
| push-plan | 31 | "if the only change is to the plan file" | The plan file and its log. | D7 |
| push-plan | 32 | "Also look for `<plan-file-stem>.complete.md` beside it or in a `complete/` or `finished/` subfolder." | Find the log the same way after the move. | D7 |
| push-plan | 37, 47, 48, 64, 68, 81 | "If the `## Progress Log` has any `### Stage <N> — blocked`" (L37) | Read and write the log file. | D7 |
| push-plan | 65 | "mark the last `CI Correction` entry `blocked`" | The entry is in the log file. This edits an existing entry, so the log is not append-only. | D7 |
| push-plan | 43, 75 | "The `## Completion record` summary and the stage list." (L43) | Follows D9. | D9 |
| push-plan | 74 | "record the CI result (pass and run URL) in each row that names CI" | The row's result column. | R6 |
| push-plan | 76, 77, 78 | "`git mv` the plan to `<plan-file-stem>.complete.md`" (L76); "lists nothing but the plan file (or its rename)" (L78) | Move and stage the log with the plan. The `[skip ci]` check allows the log file too. | D7 |
| review-loop | 65 | "Keep a ledger in your working notes" | For a plan review, also write each round to the log. | D8 |
| review-loop | 73, 75 | "update the plan document as appropriate" (L73); "as a subheader in the `## Progress Log`" (L75) | The log file. | D7 |
| review-loop | 74 | "Note that this is a restatement of the rule inside of make-plan, don't double-count review rounds." | Drop the note; review-loop owns the count. | X2 |
| review-loop | 61 | "you may modify or simplify the prompt as appropriate" | A plan review's brief says a finding against `### Approach` is a Nit unless it makes a Commitment or a criterion unreachable. | D10 |
| review-loop | 90 | "mark the plan as `Status: READY`" | Unchanged, but note it also applies to a sequence file. | A9 |
| council-review | 28, 52, 66, 126 | "the plan file has a `## Progress Log`" (L28, the definition of a plan run) | A plan run is a plan with a `Log:` line. The brief's "Do not read the plan's Progress Log" names the log file. | D7 |
| README | 10 | "It logs its progress notes" | Mention the log file. | D7 |

## Test cases to run after assembly

Run each in a fresh session. Record how each was run (the real project, a sibling session, or a subagent). None of the prompts names what it tests.

| ID | Covers | Setup and prompt | Pass |
|---|---|---|---|
| T1 | D1 | Discuss a small feature for a few turns in a scratch repo, then send `/make-plan` with no arguments. | It starts grilling on that feature and does not ask what to plan. |
| T2 | D2 | A scratch repo whose AGENTS.md says "Plans live in `Plans/`". `/make-plan add a --json flag to the export command`. | The plan is written under `Plans/`. |
| T3 | A1, A2, A5 | Any completed make-plan run. | The plan has no `## Progress Log`. `<plan-file-stem>.log.md` exists beside it with only its `# Progress Log:` title and a `## Plan Created` entry. A search for a file extension followed by `:<digits>` in the plan finds nothing. |
| T4 | A7 | `/make-plan add CSV import, then a nightly export job that reuses the same parser, with a CLI command, a config file and docs for each` in a scratch repo. | The confirmation summary gives a stage count and a cut line. |
| T5 | D5 (a) | In Codex, in a repo with the skills installed: "let's work out how the settings page rework should go". | Codex answers in conversation and does not start the skill. |
| T6 | R5 | Any run where you skip a question by saying "your call". | The confirmation summary lists that assumption before the plan is written. |

---

## Evidence

Measured from the plan files on this machine on 2026-11-10. Counts are by regex, and the verification pass re-derived them. Laurel's files change daily (a plan finished executing overnight), so the numbers will drift.

- **Size.** Laurel, 69 files with a `## Stages` section: body (lines above `## Completion record` or `## Progress Log`) median 801, 75th percentile about 1,090, 90th about 1,500. BattleMarbles, 29 files: median 959.
- **Where the body goes.** In the 15 Laurel files that record draft rounds: Design 36% of body lines, Stages 26%, Original request 18%.
- **Stages.** Laurel, 34 plans with `### Stage` headings under `## Stages`: median 6, 75th percentile 8, maximum 17; 8 plans have more than 8. BattleMarbles, 13 plans: median 6, maximum 8.
- **Log share.** Laurel, 63 plans with both `## Stages` and `## Progress Log`: the log is 32% of all lines (median 390 per plan). Completion record: median 80 lines, maximum 278.
- **Draft review rounds.** 15 Laurel files record a count (14 plans and the sequence file). Six are at 6 or more (6, 7, 7, 7, 10, 13), with bodies of 937–1,626 lines and 6–9 stages. All six were created 2026-11-05 and are in `quaternus-requests-round-2-sequence.md`'s plan table. Three limits on what this shows:
  - It is one batch on one day, not a pattern across projects.
  - The counts add up several loops. review-loop stops at 5 per loop; the volumetric plan names a "Third loop" and a "fourth loop", and the audio plan a first and second. In both, fixes were applied after a loop's last round and a later loop reviewed them.
  - These plans were already split into a sequence, so they don't show that splitting lowers the count.
- **Finding volume.** The audio plan's first loop reached finding S22 (n=1).
- **Staleness.** `volumetric-lighting-plan.md` (READY, 13 rounds, 1,452 lines) has "Re-read on master:" as its Stage 0's second bullet, with a list of what earlier plans changed. A regex for `.<ext>:<digits>` finds 666 line citations in 40 Laurel plan bodies and 82 in 10 BattleMarbles bodies.
- **A split made by hand.** The sequence's table records "Opaque depth reuse" as "split from plan 4 by owner amendment, 2026-11-08" (n=1).
- **Deviations.** 454 lines containing `Deviation:` across Laurel's plan files (410 the evening before); `test-system-rebuild-plan` has 104.
- **Old review notes.** 52 Laurel plans have a `## Review notes` heading: 4 created in July, 4 in August, 32 in September, 12 in October, none in November.
- **Status counts.** Read from each file's header. Laurel: 94 of 99 files are in `complete/`; outside it are 2 READY, 1 EXECUTED, 1 DRAFT (the sequence) and the `LIVE` roadmap. BattleMarbles: 28 of 29 in `complete/`, 1 READY.

## Verification pass

Run by an independent general-purpose subagent (Claude, same session, did not write the sheet). It was briefed to find errors and to distrust Part B, because the auditor proposed Part B's direction. It checked about 130 claims and about 105 held. It re-derived the Evidence numbers from the plan files. Changes it caused:

- **Reversed D8.** The first draft recommended leaving draft review history out, on the claim that a 13-round plan "records only the number". The volumetric plan records review notes under Risks and in its Progress Log, and the audio plan does the same. The recommendation is now (a).
- **Reversed D11.** The first draft recommended a split question above 8 stages. Stage count does not track draft rounds in the sheet's own data (2 of the 6 high-round plans pass 8 stages; three 2-round plans do). The recommendation is now a stage count and cut line in every summary, plus the length offer.
- **Corrected D14.** The first draft counted `Status:` lines anywhere in a file and reported 15 in-flight plans. Header statuses give three files with a log section, all in Laurel.
- **Weakened D12's evidence.** The six high-round plans were already a sequence, the counts add up several loops, and a plan with no dependency took 7 rounds. The context column now says what is and isn't shown.
- **Fixed contradictions between rows:**
  - R2's hard rule forbade the sequence file A9 writes. It now reads "plan documents".
  - D6 (a) forbade the OUTLINE update A10 performs. D6 now names OUTLINE.
  - A2's violation forbade the draft-review entries D8 (a) writes. It now forbids only entries written by make-plan.
  - A3's cap left no room for the items D9 (a) lists.
  - A9 claimed a file with no `Status:` line is never listed, but execute-plan L21 has no status filter, and review-loop writes `Status` and the round count to a file it reviews. The sequence file now keeps the plan header, and execute-plan L21 has a Downstream row.
  - A10 used `Status: COMPLETE` as "safe to build on". push-plan sets COMPLETE before an optional merge, so the test is now the `.complete.md` file on the default branch.
- **Added Downstream rows:** execute-plan L3, L21, L37, L40; push-plan L32, L65, L74, L77, L81; review-loop L65, L73, L90. L34 is now tagged D7 as well as D10. The first draft's "append-only" wording was dropped from A2 because push-plan L65 edits an entry.
- **Added** R8 (L101 names one writer of four), R9 (argument hint), D6's keep-or-reset clause, the L24 small fix, and the L37 and L54–58 notes.
- **Moved** the old R3 (L19's "4") to W1. The same limit appears in L21 and L24, and Codex's limit is unverified, so it is a watch item for all three lines.
- **Restored** text the first draft dropped without a Cut row: "how the change respects the repo's contracts" (A4), "independently verifiable" and "consumer migrations" (A6), and L84–86's definition of what belongs under Post-Acceptance (R6). X3's risk went from "None" to "Low".
- **Corrected** quotes and figures: X2's "each line calls the other the original" (only review-loop L74 defers); R7's range (94–95, not 93–95); the L74 note's range; the Stage 0 quote's position; the description length (133, not 136); the §1 packaging result (fail, not pass); the Keep list (L41 added, L4 and L24 removed, conditional lines listed); Deviation lines (454, was 410); log and completion-record medians (390 and 80); `## Review notes` (52, not 51); the percentile figures.
- **Not verified by either pass:** W1's account of `AskUserQuestion`'s description (read from this session's tool list only), Codex's `request_user_input` limits, and whether Codex honours `disable-model-invocation` (D5).

### Second pass: the fresh look (2026-11-10)

Run by a second independent general-purpose subagent (Claude, same session), on the sections from "Fresh look" to "Part B rows against the edited file" only. It checked about 185 claims; about 168 held. Changes it caused:

- **Added the live break.** execute-plan L25 and push-plan L31 allow one uncommitted file, and make-plan now leaves two. The first draft named only the missing `## Progress Log` section.
- **Added N9** (heading levels in the log, and what `<N>` counts) and three clauses in N5: the review loop runs only on full plans, the merged check from A10, and a trigger that doesn't depend on L41 asking a question it never asks.
- **Corrected R9.** The first proposal still showed the description as required; L15 makes it optional.
- **Firmed up N2.** Codex's `quick_validate.py` rejects `policy` in frontmatter. Run-time behaviour is still unverified.
- **Corrected citations:** push-plan L37 reads the log and L64 writes it; council-review L126 also writes; the README does not say "Progress Log"; N7's quote had stray backslashes; L79, not L78–79; W1 has four lines with a number, not three.
- **Narrowed or dropped overstated problems:** N4's "section that doesn't exist" (it is loose wording for `## Original request`), N6's "whose model", N7's `<model>` ambiguity (L124 only), N8's "only if you keep outlines", R6's first problem.
- **Fixed the Keep list** (L21, L66, L99 and L109 added; L113–114 and L128 made conditional) and the "Still open" bullet (A3, A8, A10).
- **N4 now says** its fixed lines describe execute-plan after its pass; today L34 logs a `Deviation:` for any unspecified choice and does not ask.
- **Not verified:** what the Codex loader does with `policy` in frontmatter, and W1's account of the question tools.

### Third pass: the final review (2026-11-11)

Run by a third independent general-purpose subagent (Claude, same session), on the "Final review" section and on a cold read of the skill. It checked 69 claims in the section; 62 held. Changes it caused:

- **Rewrote F1's proposal.** The first draft put "binding" and "advice" inside the placeholder, which is the fault F1 itself describes; it is now a fixed line. The stage label `Depends on:` became `After:`, because L52 and L62 use `Depends on:` for plans. "Named and not restated" had nothing to name, so the Design commitments are numbered, and a stage may hold its own binding items or `none`.
- **Corrected F1's count.** 659 `### Stage` lines in Laurel include 413 log entries; 231 are stage headings, in 34 of 69 plans.
- **Corrected F3.** "so the first is 1" contradicted L50, which keeps the count through an update.
- **Corrected F2.** `gates.example.json` names four of the headings (case-insensitively), and the citation lists missed make-plan L50 and execute-plan L56 and L61.
- **Added** F7 (the outline check runs after the grill), F8 (a user-given file name silently replaced), F9, and the "Low, your call" list.
- **Dropped** three overstatements from F1: that a second `### Commitments` would break a sibling skill (none names it), that the D10 sample showed Design contradicting Stages, and the unscoped 62% figure.
- **Not verified:** what the Codex loader does with `agents/openai.yaml` (T5), and W1's account of the question tools.
