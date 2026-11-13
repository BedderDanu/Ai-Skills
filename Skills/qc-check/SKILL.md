---
name: qc-check
description: Checks an executed plan on another machine. Pushes the plan's branch as a draft pull request, starts an agent on a linked machine to build the branch and run the plan's verifications there, records the results in the plan's log and on the pull request, and can have a failure fixed there through execute-plan's Follow-up. Use when the user invokes /qc-check with a plan and a machine, before /push-plan.
argument-hint: "[plan file] on <environment> [with <model>] [correct with <model>] [review loop corrections with <model>]"
disable-model-invocation: true
metadata:
  harness: [codex, claude]
  requires: "T3 Code with the other machine linked, or some other way to start an agent on that machine from the running harness; the push-plan skill installed beside this one, for its script; git; gh for a GitHub remote, gt 1.2 or later for a Gitea remote; Python 3. On the other machine: git and the project's clone, and for a correction the execute-plan skill."
---

# /qc-check - Check an Executed Plan on Another Machine

You coordinate. An agent on the other machine, the **checker**, builds the plan's branch there and runs its verifications. You record what it reports. When a check fails and the user named a model to correct with, a second agent there, the **corrector**, fixes it through execute-plan's Follow-up, and a third, the **pusher**, pushes the fix.

- `<plan-file-stem>` is the plan's file name without `.md` and without a `.complete` suffix. Use it unchanged in the branch name and in every commit subject.
- The **log** is `<plan-file-stem>.log.md`, beside the plan. Every entry in the log is a `##` heading.
- `<remote>` is `origin`, unless the project's AGENTS.md names another remote for plan pull requests.
- `<forge>` stands for `python3 -I -X utf8 <this skill's folder>/../push-plan/scripts/plan_forge.py` (`python` on Windows). It prints JSON and changes nothing. If the file is not there, tell the user the push-plan skill must be installed beside this one, and stop. If the JSON has an `error` key, report the message and stop.
- `<environment>` is the other machine's name as the harness reports it, not as the user typed it. `with <model>` names the checker's model; without it, the checker uses the model this thread runs on. `correct with <model>` names the corrector's model; without it, make no correction. `review loop corrections with <model>` is passed to the corrector; without it, a correction gets no review loop.
- Take `<N>` once, when a check begins: one more than the highest number among the log's `## QC Check` entries that end in `pass` or `fail`. The check's `started` entry, its result entry and its commits share it.
- The tool names below are T3 Code's. On another harness, use its way of starting an agent on the environment with a named model. If it has none, say so and stop.

## Hard Rules
1. Never delete, skip or loosen a test, change its expected value, or reduce what a check covers, to get a pass. A correction that needs one of those stops and goes to the user.
2. The checker and the pusher edit no file and make no commit.
3. You do not fix code. A correction is made only by the corrector, only when the request has `correct with`, only once per run, and only through execute-plan's Follow-up.
4. Use the environment and the models the user named. If one cannot be reached or matched, say which and stop. Never substitute. Preflight item 5 says what counts as a match for the environment.
5. Push only `plan/<plan-file-stem>`. You push only to `<remote>`; the pusher pushes only to the same repository. Never force-push. Never commit to or push the default branch.
6. Do not mark the pull request ready, merge it, set `Status: COMPLETE` or move the plan. /push-plan does those.
7. Start only when the user's own message in this session invokes /qc-check for this plan.

## 0. Preflight

1. Derive `<plan-file-stem>` from the request. With no plan named, use the current branch if it is `plan/<stem>`; otherwise list the local `plan/*` branches and ask. A request with `review loop corrections with` and no `correct with` has nothing to review: tell the user and stop.
2. Run `<forge> status --remote <remote> --branch plan/<plan-file-stem>`. Keep `repo`, `forge`, `default_branch`, `ci_config`, `remote_head` and `pr`. If `pr.state` is `merged` or `closed`, tell the user and stop.
3. Run `git fetch <remote>`. If `git worktree list` shows `plan/<plan-file-stem>` checked out in another worktree, work in that worktree. Otherwise check the branch out here. `git status --porcelain -uall` may list plan files and their logs in the plan folder, and nothing else; if it lists anything else, tell the user what is there and stop. If the remote branch has commits the local branch lacks, run `git pull --ff-only <remote> plan/<plan-file-stem>`; if that fails, report it and stop.
4. Find the plan file: `<plan-file-stem>.md` in the plan folder, or `<plan-file-stem>.complete.md` there or in its `complete/` or `finished/` subfolder. Read the plan and its log fully. `Status` must be `EXECUTED` or `COMPLETE`. Anything else: stop and tell the user. The plan has not finished /execute-plan.
5. Find the environment with `t3_environment_links`. Match the name the user typed without regard to letter case. If no name matches and exactly one differs from it by a letter or two, use that one and say so in your report. If several could fit, ask. If none fits, or the one that fits does not answer, say so and stop.
6. Find the project on the environment with `t3_project_list`: the one whose repository name is this repository's, without regard to letter case. With none, tell the user the environment has no clone of this repository, and stop. With several, ask which.
7. Match each model with `orchestrator_capabilities` for the environment; search its catalog when the short list omits the name. A general name matches the latest version of that model. Do not hardcode a model ID. Pass an effort only when the user named one. Record the provider and model of each.

## 1. Draft Pull Request

Do this step once per run. The check after a correction starts at step 2.

1. Take `<N>`. Append `## QC Check <N> - started` to the log, with `<environment>` and the checker's model, and commit it as `Plan: <plan-file-stem> QC Check <N>: start [skip ci]`. The token keeps CI from starting on a push whose code is about to be checked. Skip this item when `ci_config` is empty, when `remote_head` equals `git rev-parse HEAD`, or when the log already has `## QC Check <N> - started`.
2. `git push -u <remote> plan/<plan-file-stem>`. If the push is rejected, stop and report.
3. With no open PR, open one as a draft. Its title is the plan's `#` heading. Its body, written to a temporary file outside the repo, holds the `## Completion Record` copied as it stands, the plan file path, and every `## Post-Acceptance Verification` row still `pending`. Then run preflight item 2's status command again and record `pr.number`. With an open PR, leave its title, body and draft state as they are.

## 2. Check

1. Set `<sha>` to `git rev-parse HEAD`.
2. Start the checker with `delegate_task`: the environment, the project and the checker's model as the target, and the Checker Brief below as the task, with every placeholder filled in. The checker has none of this conversation.
3. Wait for its report as your harness directs. Do not poll. If the checker stops on a question or an approval request, do not answer for the user: the check is `not run`, and the request goes in your report.
4. Read the report from its first line that starts with `VERDICT:`. The report counts only if that line continues with `PASS`, `FAIL` or `NOT RUN`, and the `Commit:` line names `<sha>`. Anything else is `not run`.

### Checker Brief

    Check one commit on this machine and report. Edit no tracked file, and never commit, push, stash, reset or force anything. Start no other agent. You may create one git worktree and build inside it.

    Repository: <repository name>, this project's clone. Branch: plan/<plan-file-stem>. Commit: <sha>. Plan file: <plan path>.

    1. Fetch every remote. If <sha> is on none of them, reply "VERDICT: NOT RUN - <sha> is on no remote here" and stop.
    2. Work in the folder `<repository folder>-qc-<plan-file-stem>`, beside the repository folder, with plan/<plan-file-stem> checked out there at <sha>.
       - Run `git worktree prune` first.
       - If the folder does not exist, create it: `git worktree add <folder> plan/<plan-file-stem>` when that local branch exists, otherwise `git worktree add -b plan/<plan-file-stem> <folder> <sha>`.
       - If the folder exists, an earlier check made it. Use it only when `git status --porcelain` there prints nothing.
       - Run `git merge --ff-only <sha>` there. If the repository uses Git LFS, run `git lfs pull` there.
       If a command fails, the folder holds changes, or `git rev-parse HEAD` there is not <sha>, reply "VERDICT: NOT RUN - <what you found>" and stop. Touch no other worktree.
    3. Read AGENTS.md and the plan file.
    4. Run each row of "Post-Acceptance Verification" whose result is `pending`, or starts with `pass - qc` or `fail - qc`, and that this machine can run without a person.
    5. If no row failed, run the full gates: the checks AGENTS.md names for a finished change, or, where it names none, the commands the plan's "Pre-Acceptance Criteria" cite.
    6. You may reword a command for this machine's shell or paths without changing what it checks. Fix nothing. Rerun a failed command once, to see whether it fails the same way.
    7. A gate that fails and that the plan's "Completion Record" lists under "Criteria not passed" is `known`: report it, and do not count it.
    8. Reply in this form:

    VERDICT: PASS | FAIL | NOT RUN - <why>
    Machine: <operating system and version>; <versions of the toolchain the checks used>
    Commit: <sha>   Worktree: <path>
    Tree: clean | <what `git status --porcelain` prints in the worktree after the run>
    R<n> <the row, in the plan's words> - pass | fail | not run: <why>
    G<n> <command as run> - exit <code>[, known] - <result line>      (or one line "G - not run: a row failed")
    F<n> <the R or G it belongs to> - <the first error lines; file and line where known; whether the rerun failed the same way>

    PASS means no R line is `fail`, the gates ran, and no G line failed except `known` ones.

## 3. Record

1. On `not run`, record nothing: go to Finish. Otherwise append `## QC Check <N> - <pass|fail>` to the log: `<environment>`, the report's `Machine:` line, the checker's model, `<sha>`, and the report's R, G and F lines as given.
2. In the plan's `## Post-Acceptance Verification`, set the result of each row the checker ran to `pass - qc <environment> <sha>` or `fail - qc <environment> <sha>`. A row it did not run keeps its result.
3. Commit the plan and its log as `Plan: <plan-file-stem> QC Check <N>: <pass|fail> on <environment>`, and push.
4. Comment on the PR with the verdict, the `Machine:` and `Commit:` lines, and the R, G and F lines.
5. On `fail`, go to step 4 if the request has `correct with`, this run has made no correction, and the report's `Tree:` line says `clean`. Otherwise go to Finish.

## 4. Correct

1. Set `<head>` to `git rev-parse HEAD`: step 3's commit, which the corrector builds on.
2. Start the corrector with `t3_thread_launch`: a title, the environment and the project, the corrector's model, the checker's worktree as an existing worktree, and the Corrector Message below as the first message. If the harness refuses the worktree, launch on the project without it. A launched thread takes the leading `/execute-plan` as a typed command; a delegate does not.
3. Wait for that run with `t3_thread_wait`: pass the environment, the thread, the run the launch returned, and the option to wait for its delegated work. If the wait times out, read the thread with `t3_thread_read`, and wait again only while a run is active and no request is pending. A pending request is a question or an approval: do not answer it for the user. The correction is blocked, and the request goes in your report.
4. Read the thread's last message in full with `t3_thread_read`, paging when the text is cut. Go to Finish if it has no line `RESULT: FIXED`, or if a review loop was asked for and its `Review:` line does not say the loop ended agreed. Nothing is pushed. Report the reason and what was left behind; for a review loop that did not end `agreed`, give the corrector's `Review:` line and the open findings and unreviewed fixes its report lists.
5. Start the pusher with `delegate_task`: the environment, the project and the checker's model, and the Pusher Brief below. If its reply does not start with `PUSH: DONE`, go to Finish and report its reply.
6. Run `git pull --ff-only <remote> plan/<plan-file-stem>`. If the pull fails or brings no commit, go to Finish.
7. Go to step 2 and take a new `<N>`. That check is the run's last.

### Corrector Message

    /execute-plan <plan path> - a fix after the run, asked for through /qc-check: make the commands below pass on this machine.<only when the request has `review loop corrections with`: " Review loop with <model>.">

    <the F lines of the failed check, each with its R or G line>

    Work in the worktree <worktree path>, which has plan/<plan-file-stem> checked out. Before anything else, run `git fetch --all` and `git merge --ff-only <head>` there. If `git rev-parse HEAD` is then not <head>, change nothing and report `RESULT: BLOCKED`. The default branch is <default-branch>.
    No user is watching this thread: where a step says to ask or tell the user and stop, stop and report `RESULT: BLOCKED`.
    Fix only what stops those commands from building or running here. Add no feature. If the only fix deletes, skips or loosens a test, changes its expected value, or reduces what a check covers, change nothing and report `RESULT: BLOCKED`.
    If the text of the execute-plan skill did not arrive with this message, open its SKILL.md in your skills folder and follow its section "Follow-up - a Fix After the Run". If the skill has no section by that name, change nothing and report `RESULT: BLOCKED - execute-plan here is out of date`.
    A review loop that was asked for and did not end agreed is `RESULT: BLOCKED`.
    Begin your final report with these lines:
    RESULT: FIXED | BLOCKED - <why>
    Head: <the last commit>
    Deviations: <each Deviation line, or none>
    Review: <the ending, rounds and model, as review-loop's `Review:` line gives them, or none>
    Left behind: <each uncommitted file, or none>

### Pusher Brief

    Push one branch from this machine. Edit no file and make no commit. Start no other agent.

    Repository: <host>/<owner>/<repo>. Branch: plan/<plan-file-stem>, in the worktree <worktree path>. The repository's copy of the branch is at <head>.

    1. If `git status --porcelain` in the worktree prints anything, reply "PUSH: NOT DONE - <what is there>" and stop.
    2. Find the remote here whose URL points at the repository above. With none, reply "PUSH: NOT DONE - no remote here points at it" and stop.
    3. Fetch that remote. If its plan/<plan-file-stem> is not at <head>, or the worktree's HEAD is not a descendant of <head> with at least one new commit, reply "PUSH: NOT DONE - <what you found>" and stop.
    4. Run `git push <that remote> plan/<plan-file-stem>` in the worktree. Never force.
    5. Reply "PUSH: DONE <the pushed commit>", or "PUSH: NOT DONE - <git's message>".

## Finish

Report:
- Each check: `<environment>`, model, verdict, and every F line of a failed one. For `not run`, the reason.
- The correction, if one was made: its commits, Deviations and review rounds, or why it was blocked and what it left on the environment. Commits left there are not on the forge: the user pushes them from that worktree, or removes the worktree with `git worktree remove`.
- The PR URL, and whether it is a draft.
- The worktree left on the environment.
- Every `## Post-Acceptance Verification` row that is `pending` or `fail`.
- The next step. After a pass: `/push-plan <plan path>`, in a new thread. After a fail: what is still failing. After `not run`: what to put right before running /qc-check again.

## Forge Commands

Add `-R <repo>` to every gh command and `--remote <remote>` to every gt command. `<repo>` is the `repo` field of `<forge> status`.

| Action | GitHub (`gh`) | Gitea (`gt`) |
|---|---|---|
| Open a draft PR | `gh pr create --draft --base <default-branch> --head plan/<plan-file-stem> --title "<title>" --body-file <pr-body-file>` | `gt pr create --draft --base <default-branch> --head plan/<plan-file-stem> --title "<title>" --body-file <pr-body-file>` |
| Comment on the PR | `gh pr comment <n> --body-file <comment-file>` | `gt pr comment <n> --body-file <comment-file>` |
