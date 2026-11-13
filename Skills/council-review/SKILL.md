---
name: council-review
description: Hill-climbs subjective work against a council of delegated reviewer models. Each member rates the work out of 10 on shared dimensions, and the calling thread applies the feedback it accepts and re-reviews until every member reaches the user's target score, for a set number of rounds, or without end. With no target, no round limit and no request for unlimited rounds, it runs one review and reports. Use when the user asks for a council review, to submit something to the council, or to keep iterating until reviewers rate it N/10.
argument-hint: "<members...> [rate on <dimensions>] [until <n>/10] [max <n> rounds | unlimited]"
disable-model-invocation: false
metadata:
  harness: [codex, claude]
  requires: "T3 Code delegation, or another way to start the named models as subagents from the running harness."
---

# /council-review - Provide Rated Feedback, Comments, and Summarized Score Table X/10

You are responsible for coordinating the council's review of a given topic.

## Hard Rules

1. Council members only review and rate. Every brief opens with the read-only line in section 2.
2. You give no score and put no row in the table. You decide which findings to apply and how, and you record a one-line reason for every finding you decline.
3. A brief never states the target score, the round limit, or that the run ends when scores reach a threshold. A brief may say that the work is going through review rounds.
4. Decline any finding that adds a feature, page or content the request didn't ask for, and record the reason. Polishing what already exists is in scope.

## Terms

- **Member:** one model on the council.
- **Round:** one review by every member. Round 1 is the first review; each review after changes is the next round.
- **Dimensions:** the named categories every member scores, such as appearance, layout, usability and overall quality.
- **Target:** the score in the user's request (for example "until 9.5/10"). Every member must reach it on every dimension, unless the request sets a different score for named dimensions. Those scores are part of the target.
- **Round limit:** the number of rounds the request allows (for example "max 3 rounds").
- **Unlimited:** the request asks for rounds without end (for example "unlimited rounds"). An unlimited run needs no target.
- **Plan run:** the work is on `plan/<plan-file-stem>`, where `<plan-file-stem>` is the plan's file name without `.md` and without a `.complete` suffix. The plan's log is `<plan-file-stem>.log.md`, beside the plan or elsewhere in the folder that holds the project's plans.

## 1. Set Up

1. **Members.** Resolve each name the user gave:
   - A family name (Sol, Terra, Opus, Sonnet) resolves to that family's latest model.
   - A vendor or product-line name (Claude, GPT, Gemini) resolves to that line's latest flagship.
   - With no names, use Claude Opus and GPT Sol.
   - In T3 Code, resolve names with `orchestrator_capabilities`. Elsewhere, use the harness's own model list. Don't hardcode a model ID.
   - If a name matches nothing, or two names resolve to the same model, ask the user before round 1.
   - If a member can't be reached, report it and stop before starting any member. Never substitute another model.
   - Request high reasoning effort unless the user names one. Record the effort used, or `effort not exposed`.
2. **Dimensions.** Use the dimensions the user named. If they named none, choose 3 to 5 that fit the work. Every member scores the same list. If the user changes the list during the run, use the new list from the next round on, and say so in the report.
3. **Target.** Take the target, any score for named dimensions, and any round limit from the request. With no target, no round limit and no request for unlimited rounds, run round 1, report it, and stop without changing any tracked file other than the plan's log. In that case, a defect you find in the tools that produce the evidence goes in the report and is not fixed.
4. **Access.** The brief's `Access:` field lists how a member reaches the whole work: paths, a URL, a file to open, or a running instance. If the work has to be running to be seen (a dev server, a game build), start one instance yourself and put its address in `Access:`. Apart from the work itself, `Access:` lists no file that holds scores, findings or a target from an earlier round or an earlier run.
5. Before round 1, tell the user in one line: the resolved members and their effort, the dimensions, the target, and the round limit if the request gave one, or `unlimited` if it asked for that. Then start round 1 without waiting.

## 2. Brief

Start a fresh delegate for each member in each round, all in parallel. In T3 Code, use `delegate_task` with `role: "review"`, and do not send `mode: "wait"`. Elsewhere, use the harness's subagent tool. Never use a forked subagent, or any subagent that inherits this conversation: a member starts from its brief alone. Every brief carries all of this:

```
Review only. Do not edit, commit, push, comment on PRs, or start subagents beyond fact-finding. Save any captures outside the repository.
If Access names a running instance, use it. Do not start your own build or server.
Do not read the pull request description, or these files: <paths>
Work: <what it is, and the user's request without the target or the round limit>
Access: <paths | URL | file | running instance>
Review the whole work, not only what changed. This work is going through review rounds. This is round <N>.
Dimensions: <list>
Your earlier findings: <finding> - changed | declined: <reason>
Collect whatever evidence you need to judge the work: browser captures, screenshots, frames, the source.
Reply:
OBSERVED: <what you looked at, and how you captured it>
<dimension>: <n>/10
  - <a change that would raise your score in this dimension>
```

Filling in the brief:
- **The "Do not read" line:** in a plan run, list the plan file and its log. List every file you know holds scores, findings or a target from an earlier round or an earlier run, such as a report document or a state file. Leave the plan file out when the work under review is the plan file itself. With no file to list, end the line after "description".
- **"Your earlier findings":** leave the line out in round 1, or when the member has none. From round 2 on, it lists only that member's own findings from earlier rounds. It never includes any member's scores, or another member's findings.
- **Decline reasons:** a reason never names another member, quotes another member's finding, or mentions the target.
- **The score line:** members may score in steps of one decimal place, such as 8, 8.5 or 9.5.

## 3. Each Round

1. If a running instance is in `Access`, reload, rebuild or restart it so it serves the current state. Wait until the refresh has finished.
2. Brief every member (section 2). Wait until every member has replied or failed. While any member is out, change nothing in the repository and start no build or test run.
3. Re-brief a member once, with a fresh delegate, if it:
   - failed;
   - left a dimension unscored; or
   - gave no `OBSERVED:` line.

   If the second attempt falls short in any of these ways, write `no score` for that member this round, tell the user, and continue. Never invent a score.
4. Check section 4. If a stop condition holds, tell the user this round's scores and go to section 5.
5. Tell the user, with one line per member: its scores, the findings you'll apply, the findings you're declining and why, and any finding on which two members disagree. Apply the findings you accept. In a plan run, commit them as `Plan: <plan-file-stem> Council round <N>: <summary>`. Start the next round.

## 4. Stop

Council members may have conflicting ideas on how to move forward. Your job is to plot the way forward towards improvement, not to simply satisfy all council member comments in a given review round.

- **No target:** the request gave no target and no round limit, and did not ask for unlimited rounds. Stop after round 1, without applying changes.
- **Target met:** in one round, every member scores at or above the target for each dimension. A round with a `no score` member can't meet the target.
- **Round limit:** the request gave a round limit, the round with that number has run, and the target, if there is one, is not met.
- **Member can't review:** a member has `no score` in two rounds in a row. Stop and report which member, and why.
- **Early:** Stop early when it is clear that the members, or a member and your own decisions, cannot align in a way that lets every member reach the target, or when scores have stopped rising and you can't name a change you'd accept that would raise them. Report the final table, and name the findings in conflict and the rounds where each appeared.
- **User stop:** the user tells you to stop. Drop a round whose members have not all replied, finish and commit the findings you had started to apply, start no further round, and go to section 5.

When more than one rule holds, give the first in this list as the stop reason. A round that meets no other rule and leaves no finding you accept is an `Early` stop. A run with no target that goes past round 1 ends on `Round limit` if the request gave one, on `Member can't review`, on `Early`, or on `User stop`.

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
- Below the table, give each member's final score on every dimension, or name the file or chart that holds them.
- Then give the stop reason (section 4), and the target if there was one.
- If the run stopped early on a conflict, name the findings in conflict and the rounds where each appeared.
- If it stopped on a plateau, show the scores of the rounds that didn't rise. A plateau may have no conflict to name.
- If it stopped because a round left no finding you accepted, list the findings you declined with their reasons, or say the members gave none.

**Pull request.** In a plan run, do not look for or edit a pull request: this report, and the log entries when there are any, are the record. Otherwise, find an open pull request for the current branch with `gh pr list --head <branch> --state open` on GitHub, or `gt pr list --head <branch> --state open` on Gitea. If there is one, edit its description: add the table and the final per-dimension scores before the closing model and harness line, or at the end if there is no such line. Never put the target in a pull request. Don't post the table as a comment. If there is no pull request, put the table in the final reply.

**Plan log.** In a plan run, after the last round, append one `## Council Round: <N>` entry per round to the plan's log. If the plan has no log file, create it beside the plan with the first line `# Progress Log: <plan-file-stem>.md`. Skip this when the work under review is the plan file itself. Each entry gives:
- each member as `<resolved model> (<effort>)`;
- its score on every dimension, or `no score`;
- the findings you applied and declined.

The last entry also gives the dimensions and the stop reason, but never the target. Write a round-limit stop as `round limit reached`, and a user stop as `stopped by the user`. Commit the entries as `Plan: <plan-file-stem> Council review`.
