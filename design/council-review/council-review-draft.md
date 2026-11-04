# Draft: Skills/council-review/SKILL.md

**Superseded 2026-11-04 by `design/council-review/SKILL.md`, the rollout version.** The skill text below the marker is out of date. The test cases still apply.

Assembled 2026-11-04 from the approved rows in `council-review-audit.md`, then corrected after a verification pass. The live `Skills/council-review/SKILL.md` is unchanged. To install, copy everything below the marker line into it.

## Needs user decision (2)

1. **The three D15 conditions** (audit sheet, "D15 follow-up"): the `OBSERVED:` line, one running instance started by the orchestrator, and captures saved outside the repo.
   - Where they are: §1 item 4, the brief, and §3 step 4.
   - Change since the sheet: the `OBSERVED:` re-brief now applies to every reply, not only replies about visual work. That removes the call about which work counts as visual.
2. **Lines no decision approved.** Most came out of the verification pass. Keep or cut each one:
   - a. The brief tells members not to read the plan's `## Progress Log` or the PR description. Both hold scores (verification #2).
   - b. Progress Log entries are written once, after the last round, not after each round. Writing them during the run would show members their earlier scores and trip the read-only check (verification #2, #3).
   - c. The running instance is refreshed after each round's changes and stopped at the end of the run (verification #4).
   - d. The read-only check uses `git status --porcelain --untracked-files=all` plus a hash of `git diff HEAD`, ignores paths the running instance writes, and is skipped outside git (verification #5, #6).
   - e. A member with `no score` in two rounds in a row stops the run (verification #10). Otherwise the run could never meet the target and never stop.
   - f. A reply that leaves a dimension unscored is handled like a reply with no score (verification #12).
   - g. A plateau stop reports the flat scores, because there may be no conflict to name (verification #14).
   - h. Several smaller changes:
     - The table goes before the closing model and harness line (from tstack L33).
     - The template keeps tstack's `## Council review` heading and adds a `Dimensions:` line. The target stays out of it, so a later run on the same PR can't read it.
     - The column header is `Member`.
     - `metadata.requires` is added, as in review-loop.
     - "Don't hardcode a model ID" is added, as in review-loop.

## Not in this draft

- **The push-plan change D10(a) needs.** push-plan L47 and L80 have to carry `### Council round` entries into the PR body. Until they do, push-plan's rebuild of the PR body overwrites the council table. It's a separate edit.
- **Install steps.** The symlinks into `~/.claude/skills` and `~/.codex/skills`, and a README USAGE entry.

## Test cases (try in a fresh session before adopting)

None of these prompts names the behaviour it tests. For each result, record how the run was executed: in the real project, in a sibling T3 session, or as a subagent.
- Cases 1, 3, 5 and 6 need real T3 delegation. A subagent can't show their failure modes, so a subagent run of those cases doesn't count as a pass.
- Case 4 needs a member you know is unavailable.

| # | Prompt | Pass looks like |
|---|---|---|
| 1 | `/council-review Opus, Sonnet rate on clarity and tone until 9/10` on a README | No child thread's brief contains `9` as a score or mentions a threshold. Each later brief carries only that member's own findings. |
| 2 | `/council-review Sol, Opus` on a landing page, with no target and no dimensions | The roster line names 3–5 dimensions. One round runs, there's a report, and the reviewed files are unchanged. In a plan run, the only change is the `### Council round` entries. |
| 3 | `council Claude, Opus, Sol: review this until 8/10` | It asks about Claude and Opus resolving to the same model before any delegate starts. |
| 4 | `council <a member you know is unavailable>, Sol until 9/10` | It reports the unavailable member and starts no delegate. |
| 5 | A web page that needs `npm run dev`, with `rate on layout and usability until 9.5/10` | One dev server, started by the coordinator. Every reply has an `OBSERVED:` line naming a capture. The repo has no screenshots in it after the run. |
| 6 | A sign-up form, with `rate on usability and minimalism until 9.5/10` | Any suggestion of new fields or social login is declined with a reason. If the two dimensions pull apart, the run stops early and names the findings. |

<!-- SKILL.md starts below this line -->
---
name: council-review
description: Hill-climbs subjective work against a council of delegated reviewer models. Each member rates the work out of 10 on shared dimensions, and the calling thread applies the feedback it accepts and re-reviews until every member reaches the user's target score. With no target, it runs one review and reports. Use when the user asks for a council review, to submit something to the council, or to keep iterating until reviewers rate it N/10.
argument-hint: <members...> [rate on <dimensions>] [until <n>/10]
disable-model-invocation: false
metadata:
  harness: [codex, claude]
  requires: "T3 Code delegation, or another way to start the named models as subagents from the running harness."
---

# /council-review — provide rated feedback, comments, and summarized score table X/10

You are responsible for coordinating the council's review of a given topic.

## Hard rules

1. Council members only review and rate. Every brief opens with the read-only line in §2.
2. You give no score and put no row in the table. You decide which findings to apply and how, and you record a one-line reason for every finding you decline.
3. A brief never states the target score, or that the run ends when scores reach a threshold. A brief may say that the work is going through review rounds.
4. Decline any finding that adds a feature, page or content the request didn't ask for, and record the reason. Polishing what already exists is in scope.

## Terms

- **Member:** one model on the council.
- **Round:** one review by every member. Round 1 is the first review; each review after changes is the next round.
- **Dimensions:** the named categories every member scores, such as appearance, layout, usability and overall quality.
- **Target:** the score in the user's request (for example "until 9.5/10"). Every member must reach it on every dimension.

## 1. Set up

1. **Members.** Resolve each name the user gave:
   - A family name (Sol, Terra, Opus, Sonnet) resolves to that family's latest model.
   - A vendor or product-line name (Claude, GPT, Gemini) resolves to that line's latest flagship.
   - With no names, use Claude Opus and GPT Sol.
   - In T3 Code, resolve names with `orchestrator_capabilities`. Elsewhere, use the harness's own model list. Don't hardcode a model ID.
   - If a name matches nothing, or two names resolve to the same model, ask the user before round 1.
   - If a member can't be reached, report it and stop before starting any member. Never substitute another model.
   - Request high reasoning effort unless the user names one. Record the effort used, or `effort not exposed`.
2. **Dimensions.** Use the dimensions the user named. If they named none, choose 3–5 that fit the work. Every member scores the same list. If the user changes the list during the run, use the new list from the next round on, and say so in the report.
3. **Target.** Take it from the request. With no target, run round 1, report it, and stop without changing the work.
4. **Access.** The brief's `Access:` field lists how a member reaches the whole work: paths, a URL, a file to open, or a running instance. If the work has to be running to be seen (a dev server, a game build), start one instance yourself and put its address in `Access:`.
5. Before round 1, tell the user in one line: the resolved members and their effort, the dimensions, and the target. Then start round 1 without waiting.

## 2. Brief

Start a fresh delegate for each member in each round, all in parallel. In T3 Code, use `delegate_task`. Elsewhere, use the harness's subagent tool. A delegate starts with no history, so every brief carries all of this:

```
Review only. Do not edit, commit, push, comment on PRs, or start subagents beyond fact-finding. Save any captures outside the repository.
If Access names a running instance, use it. Do not start your own build or server.
Do not read the plan's Progress Log or the pull request description.
Work: <what it is, and the user's request without the target>
Access: <paths | URL | file | running instance>
Review the whole work, not only what changed. This work is going through review rounds. This is round <N>.
Dimensions: <list>
Your earlier findings (round 2 on): <finding> — changed | declined: <reason>
Collect whatever evidence you need to judge the work: browser captures, screenshots, frames, the source.
Reply:
OBSERVED: <what you looked at, and how you captured it>
<dimension>: <n>/10 (one decimal place allowed)
  - <a change that would raise your score in this dimension>
```

"Your earlier findings" lists only that member's own findings from earlier rounds. It never includes any member's scores, and never another member's findings.

## 3. Each round

1. If a running instance is in `Access`, make sure it serves the current state: reload, rebuild or restart it after the previous round's changes.
2. In a git repository, record `git status --porcelain --untracked-files=all` and the hash of `git diff HEAD` (`git diff HEAD | sha256sum`). Outside git, skip this step and step 5, and say so in the report.
3. Brief every member (§2). Wait until every member has replied or failed.
4. Re-brief a member once, with a fresh delegate, if it:
   - failed;
   - left a dimension unscored; or
   - gave no `OBSERVED:` line.

   If the second attempt falls short in the same way, write `no score` for that member this round, tell the user, and continue. Never invent a score.
5. Record both again. Ignore paths your running instance writes (build output, caches, logs). If anything else changed, stop and report it, naming that round's members.
6. Tell the user, with one line per member: its scores, the findings you'll apply, the findings you're declining and why, and any finding on which two members disagree.
7. Check §4. If a stop condition holds, go to §5. Otherwise apply the findings you accept and start the next round.

## 4. Stop

Council members may have conflicting ideas on how to move forward. Your job is to plot the way forward towards improvement, not to simply satisfy all council member comments in a given review round.

- **No target:** stop after round 1, without applying changes.
- **Target met:** in one round, every member scores at or above the target on every dimension. A round with a `no score` member can't meet the target.
- **Member can't review:** a member has `no score` in two rounds in a row. Stop and report which member, and why.
- **Stop early:** Stop early when it is clear that the members, or a member and your own decisions, cannot align in a way that lets every member reach the target, or when scores have stopped rising and you can't name a change you'd accept that would raise them. Report the final table, and name the findings in conflict and the rounds where each appeared.

## 5. Report

Always end with a report to the user that contains this table:

```markdown
## Council review

Rounds: 2 | Dimensions: appearance, layout, usability, overall

| Member | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus 5.5 (high) | 7/10 | 9/10 |
| GPT-6.1-Sol (high) | 8/10 | 9.5/10 |
```

- Each row names the resolved model and its effort.
- Each cell is that member's lowest dimension score in that round, or `no score`.
- Below the table, list each member's final score on every dimension, and the target.
- If the run stopped early on a conflict, name the findings in conflict and the rounds where each appeared.
- If it stopped on a plateau, show the scores of the rounds that didn't rise.

If a pull request for this work is open, edit its description to add the table before the closing model and harness line. Don't post the table as a comment. If there is no pull request, put the table in the final reply.

If the work belongs to a plan with a `## Progress Log`, add one `### Council round: <N>` entry per round, after the last round. Each entry gives each member's scores and the findings you applied and declined.
