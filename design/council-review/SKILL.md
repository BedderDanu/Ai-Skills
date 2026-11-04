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
- **Plan run:** the work is on a plan's branch and the plan file has a `## Progress Log`.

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

Start a fresh delegate for each member in each round, all in parallel. In T3 Code, use `delegate_task`. Elsewhere, use the harness's subagent tool. Never use a forked subagent, or any subagent that inherits this conversation: a member starts from its brief alone. Every brief carries all of this:

```
Review only. Do not edit, commit, push, comment on PRs, or start subagents beyond fact-finding. Save any captures outside the repository.
If Access names a running instance, use it. Do not start your own build or server.
Do not read the plan's Progress Log or the pull request description.
Work: <what it is, and the user's request without the target>
Access: <paths | URL | file | running instance>
Review the whole work, not only what changed. This work is going through review rounds. This is round <N>.
Dimensions: <list>
Your earlier findings: <finding> — changed | declined: <reason>
Collect whatever evidence you need to judge the work: browser captures, screenshots, frames, the source.
Reply:
OBSERVED: <what you looked at, and how you captured it>
<dimension>: <n>/10
  - <a change that would raise your score in this dimension>
```

Filling in the brief:
- **The Progress Log line:** leave it out when the work under review is the plan file itself.
- **"Your earlier findings":** leave the line out in round 1. From round 2 on, it lists only that member's own findings from earlier rounds. It never includes any member's scores, or another member's findings.
- **Decline reasons:** a reason never names another member, quotes another member's finding, or mentions the target.
- **The score line:** members may score in steps of one decimal place, such as 8, 8.5 or 9.5.

## 3. Each round

1. If a running instance is in `Access`, reload, rebuild or restart it so it serves the current state. Wait until the refresh has finished.
2. In a git repository, take a snapshot:
   - `git rev-parse HEAD`;
   - `git status --porcelain --untracked-files=all`;
   - `{ git diff HEAD; git ls-files -o --exclude-standard -z | xargs -0 sha256sum; } | sha256sum` (use `shasum -a 256` on macOS).

   Outside git, skip the snapshot and step 5, and say so in the report.
3. Brief every member (§2). Wait until every member has replied or failed.
4. Re-brief a member once, with a fresh delegate, if it:
   - failed;
   - left a dimension unscored; or
   - gave no `OBSERVED:` line.

   If the second attempt falls short in any of these ways, write `no score` for that member this round, tell the user, and continue. Never invent a score.
5. Take the step 2 snapshot again. If it differs, and you can't trace every difference to a path your running instance writes (build output, caches, logs), stop, tell the user what changed and which members ran this round, and go to §5.
6. Check §4. If a stop condition holds, tell the user this round's scores and go to §5.
7. Tell the user, with one line per member: its scores, the findings you'll apply, the findings you're declining and why, and any finding on which two members disagree. Apply the findings you accept. In a plan run, commit them as `Plan: <plan-file-stem> Council round <N>: <summary>`. Start the next round.

## 4. Stop

Council members may have conflicting ideas on how to move forward. Your job is to plot the way forward towards improvement, not to simply satisfy all council member comments in a given review round.

- **No target:** stop after round 1, without applying changes.
- **Target met:** in one round, every member scores at or above the target on every dimension. A round with a `no score` member can't meet the target.
- **Member can't review:** a member has `no score` in two rounds in a row. Stop and report which member, and why.
- **Early:** Stop early when it is clear that the members, or a member and your own decisions, cannot align in a way that lets every member reach the target, or when scores have stopped rising and you can't name a change you'd accept that would raise them. Report the final table, and name the findings in conflict and the rounds where each appeared.

## 5. Report

If you started a running instance, stop it.

If no round ran, report why and stop. Otherwise end with a report to the user that contains this table:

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
- Below the table, list each member's final score on every dimension.
- Then give the stop reason (§4 or §3 step 5), and the target if there was one.
- If the run stopped early on a conflict, name the findings in conflict and the rounds where each appeared.
- If it stopped on a plateau, show the scores of the rounds that didn't rise. A plateau may have no conflict to name.

**Pull request.** Find an open pull request for the current branch with `gh pr list --head <branch> --state open`. If there is one, edit its description: add the table and the final per-dimension scores before the closing model and harness line, or at the end if there is no such line. Never put the target in a pull request. Don't post the table as a comment. If there is no pull request, put the table in the final reply.

**Progress Log.** In a plan run, after the last round, add one `### Council round: <N>` entry per round to the `## Progress Log`. Skip this when the work under review is the plan file itself. Each entry gives:
- each member as `<resolved model> (<effort>)`;
- its score on every dimension, or `no score`;
- the findings you applied and declined.

The last entry also gives the dimensions and the stop reason, but never the target. Commit the entries as `Plan: <plan-file-stem> Council review`.
