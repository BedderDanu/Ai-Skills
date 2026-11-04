# Audit: Skills/council-review/SKILL.md

Lines: 37 | Distinct directives: ~22 | Est. tokens: ~600 (2,368 bytes)
Audited 2026-11-03 against the working tree. Cross-checked against review-loop and push-plan in the same tree, and against the upstream it derives from: tstack's `skills/council/SKILL.md` (fetched 2026-11-03, 56 lines).
No failure history: the skill is untracked and not yet symlinked into `~/.claude/skills` or `~/.codex/skills`, so every finding comes from reading the files.
Audit mode normally only removes and rewrites. This skill is an unrun draft, and its loop has no rule for some cases it will hit on its first run. The sheet proposes additions for those cases, and each one is marked **[ADD]**.
Every line citation carries a verbatim quote. If the file changes, check the quote before trusting the line number.

## Intent (revision 2, from your message of 2026-11-03)

The skill is a **hill climb against reviewers**. Where there is no metric, as with a design, the council's scores stand in for one. The user names a target score, and the coordinator keeps applying feedback and re-reviewing until every member's score reaches it. Nits are the fuel, so the loop is expected to run several rounds. The coordinator, not the council, decides what changes and how, so the result stays consistent. Members can be named at any level: "council Sol, Terra, Claude, Sonnet".

Two things follow from this intent, and they change the first revision's recommendations:
- **review-loop is the wrong base.** Its goal runs the other way. L13: "stop when you either agree, the changes are all nits, or the review budget ends." L19: "Stop early if a round returns only nits." D7 now recommends a self-contained skill.
- **The score is now the stop rule, so it has to be stable from round to round.** A T3 delegate starts with no history (review-loop L49), so round 3's "Sonnet" is a new instance of the model, not the reviewer from round 1. D6, D8 and D12 are about keeping that metric from drifting.

## Needs user decision (0 open · 15 resolved · 3 D15 conditions to confirm)

Revision 4 (2026-11-04): every question is answered. Struck-through text is the question as posed, and the last column is the outcome. D15 is resolved your way, with three conditions in "D15 follow-up" below the table for you to confirm. They're already in the draft.

| ID | Line | Current | Problem | Options | User Decision |
|---|---|---|---|---|---|
| D1 | 21, 27 vs 15 | L21 "usually for review or feedback" / L27 "For review or feedback, keep their work read-only." / L15 "A council member never changes anything." | ~~**Scope gap.** L15 is unconditional, but L21 and L27 suggest the council has other uses, and nothing names them.~~ | ~~(a) Review and rating only. (b) Name the other uses.~~ | **Resolved (a).** The council only reviews and rates. Delete both qualifiers and keep L15 (R1). ("we don't want the council being 'in charge'") |
| D2 | 16 vs 27 | L16 "you take their feedback and apply it." / L27 "If you agree with their recommendations, incorporate any changes" | ~~**Conflict.** L16 says to apply the feedback. L27 says to apply it only if you agree.~~ | ~~(a) The coordinator decides what to apply. (b) The coordinator applies everything.~~ | **Resolved (a).** The calling thread decides what changes and how, "so that the feedback is incorporated consistently". Declined findings get a one-line reason (R2). |
| D3 | 27 | "incorporate any changes into the work you are doing and then request a fresh review after." | ~~With a target, the loop is the point. Still undecided: what happens when the user says "council review this" **with no target**, or wants feedback only on work that isn't in this checkout?~~ | ~~(a) **Recommended:** with no target, run one round, report the scores and findings, and ask whether to climb, and to what score. (b) With no target, loop until every member says it has nothing left above a nit (tstack L51–53, "until all delegates are satisfied"), capped by D4.~~ | modified A. without asking for a climb, we just do the one review pass and report the results. We don't need to ask to start a climb |
| D4 | 27 | "Continue this process until all delegates are satisfied with the outcome" | ~~**[ADD]** With a target, the stop rule is clear: every member is at or above it. You've accepted that the climb can diverge, but nothing stops a run that does. A member that keeps marking down a finding the coordinator declined will hold its score below the target indefinitely.~~ | ~~(a) **Recommended:** a plateau rule plus a ceiling. If the lowest member score hasn't risen for 2 rounds in a row, stop and report. Hard stop at 10 rounds whatever happens. You pick both numbers. (b) Ceiling only. (c) No guard: it runs until the target is reached or you interrupt it.~~ | i don't think this skill deserves a hard stop. instead, I think the out needs to be a subjective judgement. Something to the effect of "Council members may have conflicting ideas on how to move forward. Your job is to plot the way forward towards improvement, not to simply satisfy all council member comments in a given review round. If it becomes subjectively clear that the council members cannot align in a way that allows each council member to reach the targeted number, you may stop early, report the final state of the table, and describe the internal conflict preventing progress." |
| D5 | 4, 27 | L27 "until a requested minimum score is returned across all council members" | ~~Partly resolved by your example ("Go until each council member's rating is at least 9.5/10"): the target comes from the request, and every member has to reach it. Still open: `argument-hint` (L4) takes only model families, and nothing says whether a member may score in decimals.~~ | ~~(a) **Recommended:** `argument-hint` becomes `<members...> [rate on <dimensions>] [until <n>/10]`. Scores may use one decimal place. (b) Whole numbers only, and a target like 9.5 rounds up to 10.~~ | Partly resolved (target from the request, every member). I like how you did (a). I think a 1-10 scale with scores like 9.5, 8, 7.5, etc... is a common enough review trope that most models will understand it pretty well. |
| D6 | 27 | "Ask each delegate for a score out of 10." | ~~Nothing anchors the scale. In a hill climb, an unanchored score drifts from round to round as much as the work improves, so the climb measures noise.~~ | ~~(a) **Recommended:** the brief defines the ends of the scale for every dimension: "10: you'd change nothing in this dimension. Each point below 10 is a change you'd still ask for." Each score comes with the findings that cost points. (b) No anchor. Members use their own scale.~~ | we need to do a hybrid, based on D12. We want each delegate to use the same internal rating categories, so those need to be provided by the orchestrator. but each council member will rate them subjectively on a 1-10 scale, based on its review notes. The subjectivity is, unfortunately, the point. We're going to be pointing this at, say, an enemy design in a video game and iterate on how "good" its walk cycle looks until each model agrees it's a 9.0/10 at least. Maybe the comments need to be reframed less as a "code review" style comment, and more of a "these are the changes that could be made in order to improve my subjective score" sort of way. |
| D7 | whole file | — | ~~**Structural, revised.** Revision 1 recommended reusing review-loop. Its stop-on-nits rule (L13, L19) defeats the climb, so reuse would need more overrides than it saves.~~ | ~~(a) **Recommended:** self-contained. Take only the delegation mechanics: a fresh `delegate_task` each round, and a brief that carries the history because the delegate has none. (b) Reuse review-loop with overrides, as in revision 1.~~ | (a) here. review loop is a lot more about code review and correctness. The council is more about subjective "feel", so to speak. |
| D8 | 17 | "Do not share with the council members if a specific target goal is trying to be reached." | ~~Your example implies "target goal" means the score target. Telling a member "we stop at 9.5" invites it to give 9.5. **Please confirm that reading.** Still open: what a member sees from earlier rounds.~~ | ~~(a) **Recommended:** briefs never state the target or that the loop stops at a score. From round 2 on, each member sees its own earlier findings and what happened to each one (`changed` / `declined: <reason>`), **but not its earlier scores**, so it re-scores the work and doesn't nudge last round's number up. (b) As (a), plus the member's own earlier scores: smoother climbs, but anchored. (c) As (a), plus other members' findings.~~ | Yup, you caught the problem. A council member can know it's going through review rounds for improving the work, but it can't know a target otherwise it starts effecting the results. |
| D9 | 23 | "If you cannot reach the providers, or a named member is unavailable, report it instead of substituting." | ~~It says to report, then nothing more: does the council stop, or run without that member? A member that fails partway through, or replies with no score, isn't covered. tstack L47 already has a rule for that last case: "If a delegate gives no score, write `no score`. Do not invent one."~~ | ~~(a) **Recommended:** before round 1, resolve every member. If any can't be resolved, report it and stop before starting anyone. If a member fails mid-run, re-brief it once. If it fails again, write `no score` for that round, tell the user, and continue. A round with a `no score` member can't meet the target. (b) Run with whoever is reachable from the start.~~ | Yeah, this seems correct. Lets do (a) |
| D10 | 29 | "If the work ends in a pull request, put the results at the end the PR description" | ~~**[ADD]** With no PR, the results go nowhere. tstack covers this at L48–49: "If the PR is open, edit the description. Do not post a comment for this. If there is no PR, put the same results in the final reply only." Separately, push-plan rebuilds the PR body from the plan (L42–47, and again at L80), which would overwrite a table added by hand.~~ | ~~(a) **Recommended:** adopt tstack L48–49. Also always end with a report that contains the table. Under a plan, add a `### Council round: <N>` Progress Log entry, and change push-plan L47 and L80 to carry those entries into the body. (b) Adopt tstack L48–49 only, and leave push-plan alone.~~ | woops, I missed this. Yeah we're doing option (a) |
| D11 | 4, 21 | L21 "Use the latest version of the model families requested in the list" | ~~**[ADD]** "Sol, Terra, Claude, Sonnet" mixes levels. Sol, Terra and Sonnet are families. "Claude" is a vendor, which could be Opus, Fable, or whichever model is newest. Two names can also resolve to the same model ("Claude, Opus").~~ | ~~(a) **Recommended:** a family name resolves to that family's latest model. A vendor name resolves to that vendor's latest flagship, read from `orchestrator_capabilities`. Before round 1, state the resolved roster in one line. If two names resolve to the same model, or a name matches nothing, ask. (b) Accept family names only, and ask about any other name.~~ | This seems correct. I did mean "Sol, Terra, *Opus*, Sonnet" when I wrote my list. But your ruling here is what I want to happen. |
| D12 | 27 | "Ask each delegate for a score out of 10." | ~~**[ADD]** Your example asks for ratings "on appearance, layout, usability, and overall quality". The skill has one score per member, and nothing says which score has to reach the target when there are several.~~ | ~~(a) **Recommended:** the user names the dimensions, and each member scores each one. The target applies to every dimension, so the climb can't trade usability for appearance. Without named dimensions there is one overall score. (b) The target applies to the overall score only, and the dimensions are diagnostic.~~ | (a) is how this has to work. As part of the work being discussed, the user provides a list of review "dimentions". Those are shared with the council, and the council subjectively rates each dimention 1-10.|
| D13 | — | (tstack L55–56: "Do not let repeated reviews result in scope creep. It is your job to fight to keep scope limited.") | ~~**[ADD]** Your version dropped this line, and a hill climb is where scope creep happens: the cheapest way to raise a design score can be to add features. This may be deliberate, since you want nitpicks.~~ | ~~(a) **Recommended:** keep a narrow guard: "Decline a finding that adds a feature, page or content the request didn't ask for, and give the reason." Polish of what exists is always in scope. (b) No guard. Rely on the coordinator's judgment (D2).~~ | Yeah, (a). That is a good inclusion. |
| D14 | — | — | ~~**[ADD]** Your D12 answer says the user provides the dimensions. Your D6 answer says the orchestrator provides them. Those match when the user names some. When the user names none ("council review my walk cycle until 9/10"), nothing says which dimensions are used.~~ | ~~(a) **Recommended:** the orchestrator proposes 3–5 dimensions that fit the work, states them in the roster line before round 1, and keeps them fixed for the whole run. The user can override them. (b) Ask the user for dimensions before round 1. (c) Use one `overall` dimension.~~ | (a) is the correct action here. |
| D15 | — | — | ~~**[ADD]** Your examples (a website layout, a walk cycle) are visual, but a delegate sees only what its brief points to. A member reading source code is rating the code, not the walk cycle. The current state also has to be shown again after each round of changes.~~ | ~~(a) **Recommended:** for visual work, the orchestrator renders the current state each round (screenshots, or a frame sequence or video for motion) into a scratch folder, and passes the paths in the brief. Every member sees the same renders. A member whose replies show it couldn't open them counts as `no score` (D9). If the work can't be rendered, stop before round 1 and say so. (b) Members review the source only.~~ | I'm using visual because these are the hard problems to handle inside the review loop. I am expecting to use this on, say, a webpage output captured through the internal browser tools, or screen shots, or other ways. I am kind of trusting that the council members can access their own tooling to collect the appropriate data that they need to perform the review. |

### D4 follow-up (resolved: proposed full text accepted)

Your wording replaces the ceiling with a judgement call, and I've kept it that way: there is no hard stop. Two gaps, each with a proposed fix:
- **Nothing to check.** As written, nothing distinguishes a correct early stop from quitting early, because "subjectively clear" has no evidence behind it. Proposed: keep your text, but require the stop report to name the evidence, meaning the specific findings that pull in opposite directions and the rounds in which each appeared.
- **Two kinds of stall it doesn't cover.**
  - A member marking down a finding the orchestrator declined (D2, D13). That is a conflict between a member and the orchestrator, not between members.
  - Scores that stay flat with no conflict at all: every member keeps asking for small things, and no score rises.

  Proposed: extend "the council members cannot align" to "the council members, or a member and your decisions, cannot align", and add: "or the scores have stopped rising and you can't name a change you'd accept that would raise them."

Proposed full text: "Council members may have conflicting ideas on how to move forward. Your job is to plot the way forward towards improvement, not to simply satisfy all council member comments in a given review round. Stop early when it is clear that the members, or a member and your own decisions, cannot align in a way that lets every member reach the target, or when scores have stopped rising and you can't name a change you'd accept that would raise them. Report the final table, and name the findings in conflict and the rounds where each appeared."

Decision: accept the proposed text / keep yours as written / edit: Oh I like this proposed full text. Good job!

### D15 follow-up (resolved your way, 3 conditions to confirm)

Members collect their own evidence with their own tools: browser captures, screenshots, frames, or the source. That works, but three failures would be silent without a rule, so the draft adds one line for each:
1. **A member that couldn't see the work still returns a score.** A Codex delegate with no browser tool rates the source and replies as normal, and you'd never know. The draft therefore requires an `OBSERVED:` line saying what the member looked at and how. For work that has to be seen, a reply without one is re-briefed once, then counts as `no score` (D9).
2. **Parallel members collide.** Four members in one shared checkout, each starting a dev server or a game build, fight over ports and build output. The draft has the orchestrator start one running instance and give its address. Members capture from it and don't launch their own.
3. **Captures land in the repo.** A screenshot saved into the working tree trips the read-only check (R1) and looks like the member changed something. The brief says to save captures outside the repository.

Confirm: keep all three / drop some (which):

## Cut (2)

| ID | Line | Text | Why | Risk if cut |
|---|---|---|---|---|
| X1 | 27 | "For review or feedback, keep their work read-only." | DUPLICATE of Hard rule 1 (L15 "A council member never changes anything."). Its qualifier is the D1 scope gap, now resolved. | None. L15 carries the rule. |
| X2 | 29 | "A fresh review after fixes starts a new round." | Merged into R11. The previous sentence already defines a round. | None: R11 keeps both meanings. |

## Rewrite (12)

Rows marked "Per D7(a)" assume the self-contained recommendation.

| ID | Line | Current | Problem | Proposed | Violation condition |
|---|---|---|---|---|---|
| R1 | 15 | "The council acts as read only. A council member never changes anything." | The rule is about the delegates, who never read this file. It only takes effect if it reaches their brief, and nothing checks it. | "Every brief opens with: `Review only. Do not edit, commit, push, comment on PRs, or start subagents beyond fact-finding.` After each round, compare `git status --short` with its output before the round. If it changed, stop and report it, with that round's members." | A brief without the line, or a round that changed the tree without the coordinator stopping. |
| R2 | 16 | "As coordinator, you don't judge alongside the council, you take their feedback and apply it." | D2 is resolved, but L16 still says the opposite. | "The coordinator gives no score of its own and puts no row in the table. It decides which findings to apply, and how. It records a one-line reason for each finding it declines." | A coordinator row or score in the table, or a declined finding with no reason. |
| R3 | 17 | "Do not share with the council members if a specific target goal is trying to be reached." | Ambiguous (D8). | Per D8 (resolved): "Briefs may say the work is going through review rounds. They never state the target score, or that the loop ends when scores reach a threshold." | A brief that contains the target, or says the loop ends at a score. |
| R4 | 21 | "to help with the user's request, usually for review or feedback." | Hedge (`usually`). D1 is resolved. | Delete the clause. L21 starts "Start one delegate per council member." | — |
| R5 | 21 | "at high reasoning effort." | It doesn't say what to do when a provider exposes no effort setting, or when the user names an effort. | "Request high reasoning effort unless the user names one. Record the effort used, or `effort not exposed`." | A member started at another effort with no user request, or a table without the effort. |
| R6 | 27 | "Give each delegate the request and relevant context." | VIRTUE: `relevant`. Nothing says what the brief contains. | Per D7(a), the brief has these fields: the read-only line (R1); what to review (paths, a URL, or a diff command with its base); the request, without the target (R3); the dimensions (D12, D14), the same list for every member and every round; from round 2, that member's own findings and what happened to each, without its scores (D8); the renders, for visual work (D15); and the reply format: `<dimension>: <n>/10` lines, where `n` may use one decimal place (D5), each followed by "the changes that would raise my score" rather than code-review findings (D6). | A brief missing any field. |
| R7 | 27 | "Collect their responses and summarize the useful findings, disagreements, and recommended next steps." | VIRTUE: `useful`. It doesn't say who gets the summary or when. | "After each round, give the user one line per member with its scores, the findings you'll apply, the findings you're declining and why, and any finding two members disagree on." | A round with no summary, or a declined finding left out of it. |
| R8 | 27 | "Ask each delegate for a score out of 10." | Order: it comes after "Collect their responses", but the score has to be requested in the brief. | Move it into the brief (R6). A reply with no score is handled by D9. | A brief without the score request. |
| R9 | 27 | "Wait for each model to get back to you with its results." | Fine as an intent, but it doesn't say when a round counts as finished. | "Summarize a round only after every member has replied or been marked `no score` (D9)." | A summary sent while a member's task is still running. |
| R10 | 27 | "then request a fresh review after." | "It depends": a whole new review, or only the changes? The delegate starts with no history, so a brief without it gets a review that ignores what was declined and why. | Per D7(a): "Every round reviews the whole work. Start a fresh delegate per member with the full brief (R6), including that member's history (D8)." | A round 2+ brief without that member's history. |
| R11 | 29 | "Count each full review pass as one round. A fresh review after fixes starts a new round." | Two sentences, one definition. | "A round is one review by every member. Round 1 is the first review; each review after changes is the next round." | — |
| R12 | 29, 35–36 | "at the end the PR description" / "\| Claude Opus \| 7/10 \| 9/10 \|" | Typo ("end the"). The table shows family names, not the resolved models, and it has one score per round where D12(a) gives several. | "at the end of the PR description". Rows show the resolved model and effort, e.g. `Claude Opus 5.5 (high)`. With dimensions, a cell shows the member's lowest dimension score, and the final report also gives each member's last scores for every dimension. | A row naming only a family. |

Small fix with no violation condition: L19 "## Phase 1 - Initalization" → "## Phase 1 — Initialization" (typo; L25 uses an em dash).

## Conflicts (0 open)

- D2 was the only conflict between two lines, and it's resolved. The skill still contradicts itself until R2 is applied.
- With D7(a), revision 1's interface notes about review-loop no longer apply. One interface remains: D10(a) needs matching changes to push-plan L47 and L80.

## Watchlist (4)

These rules govern the interaction surface. A watchlist row flags exposure, not a defect, and a row can have a wording fix too (R5, R9). If you ever see one violated, check the layer stack before writing another rule.

| Line | Rule | Layer that could also control this |
|---|---|---|
| 23 | "use orchestrator_capabilities to resolve the models, then delegate_task" | The T3 harness prompt, which has its own rules on when to use `delegate_task` versus native subagents, and on calling `orchestrator_capabilities`. |
| 27 | "Wait for each model to get back to you" | The T3 harness's rules on waiting for delegates (following `next`, no polling). |
| 21 | "at high reasoning effort" | Provider defaults and the delegate `target.options` layer. The effort applied may not be the effort requested. |
| 29 | "put the results at the end the PR description" | push-plan's PR body builder (push-plan L42–47, rebuilt at L80) and harness PR attribution rules. |

## Reorder

Proposed order:
1. Hard rules: read-only (R1), the coordinator decides (R2), the target stays hidden (R3), the round ceiling (D4).
2. Phase 1: resolve the roster (D11, D9).
3. Phase 2, each round:
   1. Brief (R6).
   2. Wait (R9).
   3. Summarize (R7).
   4. Apply or decline (R2, D13).
   5. Check the stop rule (D4, D5, D12).
4. Report (D10).

## Keep as-is

1–2, 5–8, 10, 12, 14, 21 (the last sentence: "default to Claude Opus and GPT Sol"), 23 (first two sentences; watchlisted), 25, 30–34, 37.

## Packaging check (skill-spec-checklist)

- §1 Frontmatter: pass. `argument-hint` and `disable-model-invocation` are Claude Code fields. `false` fits a plain-language trigger.
- §2 Naming: pass. `council-review` matches its folder.
- §3 Description: **fail.**
  - "Trigger a collection…" is imperative, not third person.
  - The grammar breaks partway through.
  - It doesn't say the skill climbs to a target.
  - Proposed, pending D3, D5 and D12: "Hill-climbs work against a council of delegated reviewer models. Each member rates the work out of 10. The calling thread applies the feedback it accepts and re-reviews until every member reaches the user's target score. Use when the user asks for a council review, to submit something to the council, or to iterate until reviewers rate it N/10."
- §4 Body and references: pass. 37 lines, no references.
- §5 Packaging: pass. `SKILL.md` is at the folder root.
- Not spec failures:
  - Unlike its siblings, the skill isn't symlinked into `~/.claude/skills` or `~/.codex/skills`.
  - README USAGE doesn't list it.
  - review-loop declares `metadata.requires` for delegation (L8). council-review has the same dependency and doesn't declare it.

## Verification pass

**Revision 1.** A general-purpose subagent that didn't write the sheet checked every quote, line number and file claim against SKILL.md, review-loop and push-plan, briefed to find errors. All 34 quotes were verbatim and on the cited lines. It raised 14 errors, and all 14 were accepted and fixed:
- **Withdrawn:** the "overall score versus per-member scores" conflict.
- **Downgraded:** D1 to a scope gap, D3 to an "it depends" gap, and D2 narrowed to "apply it" versus "if you agree".
- **Corrected:**
  - D10's account of push-plan (built from the plan, rebuilt at L80).
  - D4's citation of review-loop's conditional extension.
  - D7(b)'s drift claim.
  - R1's trace-to-member claim and its clash with review-loop L51.
  - R8: a history-less delegate can't be asked for "its score".
  - R11 and R2 wording.
- **Added:** D7(a)'s overrides, and L1, L8 and L25 to Keep-as-is.

**Revision 2 (your intent message).** You've read this sheet and are iterating on it, so instruction-review doesn't require a fresh-agent pass. I checked each new citation myself against the file: review-loop L13, L19 and L51, and tstack L47, L48–49, L51–53 and L55–56.
- **Resolved from your words:** D1 and D2.
- **Partly resolved:** D5.
- **Reversed:** the D7 recommendation.
- **Revised:** D3, D4, D6, D8, D9, D10, R1, R2, R6, R7, R10 and R12.
- **Added:** D11 (name resolution), D12 (dimensions) and D13 (scope guard).
- **Not resolved:** D8's reading of "target goal". I inferred it from your example, so it still needs your confirmation.

**Revision 3 (your answers, 2026-11-04).** No fresh-agent pass, since you're iterating on the sheet. I checked the new rows against your answers, not against the source files, because no file claims changed.
- **Resolved:** D3, D5, D6, D7, D8, D9, D10, D11, D12 and D13. D8's reading of "target goal" is confirmed.
- **Still open:** D4. Your wording is kept, with a proposed tightening.
- **Added:** D14 (dimensions when none are named) and D15 (how members see visual work), both found while checking your answers to D6 and D12 against each other.
- **Revised:** R3 (members may know there are rounds) and R6 (the reply format now asks for changes that would raise the score).
- **Follow-on outside this file:** D10(a) needs push-plan L47 and L80 to carry `### Council round` entries into the PR body. That's a separate edit to push-plan.

**Revision 4 (2026-11-04).**
- **Resolved:** D4 (proposed text accepted), D14 (a), and D15 (members collect their own evidence, with three conditions to confirm).
- **Draft:** assembled at `design/council-review/council-review-draft.md`.
- **Draft verification:** a general-purpose subagent that didn't write the draft checked it against D1–D15, R1–R12 and X1–X2, briefed to find errors. It raised 19, and all 19 were accepted.
  - **Serious:**
    - With no target, the round loop applied changes before stopping.
    - Per-round Progress Log entries were readable by members, and showed their earlier scores.
    - The running instance went stale after edits.
    - The dev server's own writes tripped the read-only check, and `git status` alone missed edits to files that were already modified.
    - The brief didn't tell members not to start their own server, and R10's "whole work" was missing.
    - A permanently `no score` member could keep the run going forever.
  - **Wording:** D4's accepted text is now verbatim. The original L10 and L12 are restored, as Keep-as-is says. "Final reply only" no longer contradicts the Progress Log. The description now covers the no-target mode.
  - **Additions:** the lines no decision approved are listed for confirmation at the top of the draft.

**Revision 5: rollout (2026-11-04).**
- **Confirmed:** the user approved the D15 conditions and draft items 2a–2h.
- **Rollout check:** a second fresh-agent pass on the final file found 8 blockers and 13 nits. Fixed in `design/council-review/SKILL.md`:
  - **Commits in a plan run:** fixes are committed each round, and log entries at the end. Uncommitted changes would otherwise send push-plan's preflight down the "interrupted step 3" path.
  - **Progress Log entries** now carry the model, effort and every dimension score, so push-plan can rebuild the table.
  - **The read-only snapshot** now catches a member that commits (`git rev-parse HEAD`) and edits to untracked files (content hash). Tested in a throwaway repo: a member commit and an untracked edit are both detected, and a clean round is stable.
  - **No forked subagents:** a fork inherits the target and earlier scores.
  - **The running instance is stopped** at the end of the run.
  - **The plan file under review** is exempt from log entries and from the Progress Log line in the brief.
  - **The §4 check moved ahead of the user summary**, so a stopped round doesn't announce fixes it won't apply.
  - **The read-only stop and the setup stop** now say how to report.
  - **Decline reasons** can't name another member or the target.
  - **The target never goes into a PR.**
  - "Falls short in any of these ways", the snapshot commands named in full, the template annotations moved out of the code block, a PR lookup command, and a fallback for when there is no harness line.
- **Left as approved:** the plateau clause in D4's accepted text has no round count. That was flagged, not changed.
- **Outside this file:** push-plan L48 (as edited by the user) and L81 need the edits listed in the rollout report.

