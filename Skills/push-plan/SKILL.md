---
name: push-plan
description: Pushes an executed plan's branch, opens its pull request, drives CI to green, marks the plan COMPLETE, and squash-merges only when asked. Use when the user asks to "push the plan" or "push the plan and merge", or invokes /push-plan after /execute-plan.
argument-hint: "[plan file] [merge]"
metadata:
  harness: [codex, claude]
  requires: "git; gh for a GitHub remote, gt 2.0 or later for a Gitea remote; Python 3"
---

# /push-plan - Publish an Executed Plan

You are responsible for getting an executed plan's branch merge-ready on the project's forge (GitHub or Gitea), and merging it when asked.

- `<plan-file-stem>` is the plan's file name without `.md` and without a `.complete` suffix. It stays the same after step 3 renames the file. Use it unchanged in the branch name and in every commit subject, even when it ends in `-plan`.
- The **log** is `<plan-file-stem>.log.md`, beside the plan. Every entry in the log is a `##` heading. If the log is not beside the plan, look in the plan folder.
- `<remote>` is `origin`, unless the project's AGENTS.md names another remote for plan pull requests. Push commits to no other remote.
- `<forge>` stands for `python3 -I -X utf8 <this skill's folder>/scripts/plan_forge.py` (`python` on Windows). It reads the forge and prints JSON; it never changes anything. If the JSON has an `error` key, report the message and stop. Do not replace the script with commands of your own choosing.
- The commands that change something on the forge are in the Forge Commands table at the end. The `forge` field of `<forge> status` says which column to use.

## Hard Rules
1. Do not edit CI configuration, or delete, skip or loosen a test, change its expected value, or reduce what a check covers (fewer cases, iterations or frames), without the user's approval (see step 2).
2. Merge only when the request says merge. Never use an administrator override (`--admin` in gh or gt, `force_merge` in the Gitea API), and never bypass a required review or check.
3. Start only when the user's own message in this session asks to push this plan. Never start it because another skill's instructions say to.
4. Push only `plan/<plan-file-stem>`, and only to `<remote>`. Never commit to or push the default branch.
5. Never force-push.

## 0. Preflight

1. Derive `<plan-file-stem>` from the argument. With no argument, use the current branch if it is `plan/<stem>`; otherwise list the local `plan/*` branches and ask.
2. Run `<forge> status --remote <remote> --branch plan/<plan-file-stem>`. Keep `forge`, `repo`, `default_branch`, `local_head`, `remote_head` and `ci_config`. `pr` is the newest pull request whose head is the branch, or `null`. Read `pr.state`:
   - `merged`: go to step 5, then Finish.
   - `closed`: ask the user before opening another.
   - `open`: record its number; step 1 reuses it.
3. Run `git fetch <remote>`. If `git worktree list` shows `plan/<plan-file-stem>` checked out in another worktree, work in that worktree. Otherwise check the branch out here. Before a checkout and in the tree you work in, `git status --porcelain -uall` may list plan files and their logs in the plan folder, and nothing else. If it lists anything else, tell the user what is there and stop. Other plans' files are left alone and are never staged.
4. If `remote_head` is not `null` and differs from `local_head`, run `git pull --ff-only <remote> plan/<plan-file-stem>`: another machine may have pushed to the branch. If the pull fails, the two have diverged: report it and stop.
5. Resolve the plan file the same way /execute-plan does: `<plan-file-stem>.md` in the plan folder, or `<plan-file-stem>.complete.md` there or in its `complete/` or `finished/` subfolder. Read the plan and its log fully. An uncommitted change to this plan or its log is left from a run that stopped before its commit. Keep it; it goes in this run's next commit.
6. `Status` must be `EXECUTED` or `COMPLETE`. Anything else: stop and tell the user. The plan has not finished /execute-plan.
7. Read the `## Completion Record`. List every open Deviation, every criterion not passed, every stage that is not `done`, every `## Post-Acceptance Verification` row whose result starts with `fail`, and the log's last `## QC Check` entry when it ends in `fail`, leaving out each item that a `## Rulings` entry in the log already answers. If the list is empty, continue. Otherwise show the user the whole list once and ask for `accept` or `fix` on each item.
   - If at least one item was accepted, append `## Rulings: <today>` to the log, with one line per accepted item: the item and the user's words. In the record, lower the open Deviation count and delete the line of each accepted Deviation. Commit the plan and its log as `Plan: <plan-file-stem> Rulings`.
   - If any item's answer is `fix`, stop here. Print the command for the user to run in a new thread: `/execute-plan <plan path> <the fix, in the user's words>`.
8. Go to step 1. With `COMPLETE`, an earlier run reached step 3, or a Follow-up landed after it: steps 1 and 2 still apply as written, and step 3 says which of its items are left.

## 1. Create the PR

1. `git push -u <remote> plan/<plan-file-stem>`. If the push is rejected, stop and report.
2. Write the PR body to `<pr-body-file>`, a temporary file outside the repo (`mktemp`), built from the plan:
   - The `## Completion Record`, copied as it stands.
   - The plan file path.
   - The items the user accepted, from the log's `## Rulings` entries.
   - Every `## Post-Acceptance Verification` row still `pending`.
   - If the log has an entry whose heading starts with `## Review Round`: `review-loop: <N> rounds with <model>[ on <effort>]`, using the model and effort in those headings.
3. With no open PR, open one; its title is the plan's `#` heading. Never open it as a draft. With an open PR, edit its body, and if `pr.draft` is `true`, mark it ready. Record the PR number, URL and title.
4. Run preflight item 2's status command again with `--settle 60` added, and read `pr.mergeable`. The script rereads for up to 60 seconds while the forge is still computing.
   - `true`: continue.
   - `null`: the forge has not finished. Continue; step 4 checks again.
   - `false`: the default branch moved underneath the plan. Stop, and print the command for the user to run in a new thread: `/execute-plan <plan path> <default-branch> has moved since this plan ran. Merge <remote>/<default-branch> into plan/<plan-file-stem>, resolve the conflicts and rerun the gates the merge touched.` Do not merge or rebase the branch yourself.

## 2. Review CI

After a push, run `<forge> checks --remote <remote> --pr <n> --wait 60`. It waits for the pull request to show your push and for its checks to finish, for at most 60 minutes. If your harness offers a PR-watching tool, wait with that tool, then run the command with no `--wait`. If your shell limits a command's run time, pass a shorter `--wait` and repeat until 60 minutes have passed. Take the verdict from `result`, never from a watch tool's summary or an exit code:
- `green`: CI is green. Go to the Review-Loop subsection, then step 3.
- `failed`: go to "On a Failure".
- `pending`: checks are still running after 60 minutes in total. Report them and stop.
- `skipped`: no check ran, and the head commit carries a skip token. If its subject is `Plan: <plan-file-stem> Complete [skip ci]`, CI was green before that commit, and this counts as green. On any other head, CI has not run: report it and stop.
- `no_checks`: if `ci_config` is empty, the project has no PR CI; note that for the report and go to step 3. Otherwise run the command once more with `--wait 2`. If the result is still `no_checks`, read `pr.mergeable` as step 1 item 4 does: on `false`, stop as that item says. Otherwise tell the user CI did not start and stop.
- `head_mismatch`: the pull request does not have your last push. Report it and stop.

### On a Failure

A fix for anything other than a failed check is not made here: stop, and print `/execute-plan <plan path> <the fix>` for the user to run in a new thread.

1. A failed check is one in `checks` whose `state` is `fail` or `cancel`. Each has a `url` and a `run_id`. If a `run_id` is `null`, the check is not an Actions run: report the check and its `url` to the user and stop. Otherwise read the run's failed log. The log and a rerun need a finished run: if another check of the same run is still `pending` in the output, run the command again until that run finishes or 60 minutes have passed in total; then report it and stop.
2. If the log points at nothing the branch changed (a network timeout, runner error, or registry outage), or the check was cancelled, rerun the run's failed jobs once, then wait again. Append `## CI Rerun` to the log: the run URL, and why the failure was not the branch's. The entry goes in the next commit; do not push a commit for it alone. A run whose attempt is above 1 has already been rerun. A rerun is not a correction. A second failure of the same run is a real failure.
3. If the fix would edit CI configuration (the paths in `ci_config`, or the repo's equivalent), or delete, skip or loosen a test, change its expected value, or reduce what a check covers, stop. Show the user the failing log excerpt and the proposed change, and wait for approve or deny. On deny, tell the user what is still failing and stop. On approve, the entry in item 4 carries the line `Approval: <the user's words>`.
4. Fix the code. Append `## CI Correction <N> - done` to the log: the failing check and run URL, the cause, the fix, the files touched, and the `Approval:` line if item 3 applied. The heading is exactly `## CI Correction <N> - <status>`, where the status is `done` or `blocked`, with nothing after the status. A fix made because a check failed is a CI Correction, whatever else it is. Commit the fix and the log entry together as `Plan: <plan-file-stem> CI Correction <N>: <summary>`, push, and wait again.
5. After three CI Corrections since the last `blocked` entry without a green run, or when a failure can't be fixed, change the last `CI Correction` entry's status to `blocked`, or append `## CI Correction <N> - blocked` when this failure has no entry. Commit it as `Plan: <plan-file-stem> CI Correction <N>: blocked`, push, tell the user what is failing, and stop.

### Review-Loop
Run this only if the user asked for a review loop, at least one CI Correction landed, and no log entry whose heading starts with `## Review Round` follows the latest `CI Correction` entry. Once CI is green, invoke the `review-loop` skill and name its base: the parent of the first `CI Correction` commit since the last review round. That is `<sha>^`, where `<sha>` comes from `git log --format=%H --fixed-strings --grep='Plan: <plan-file-stem> CI Correction <N>:' <remote>/<default-branch>..HEAD`. review-loop writes each round's log entry. Commit review fixes together with their log entries as `Plan: <plan-file-stem> Review round <N>: <summary>`. If the loop ends `agreed`, push and wait for CI again (step 2). If it does not, stop and let the user decide, as review-loop says.

## 3. Final PR Update

Once CI is green on the current head, or the project has no PR CI, do each item below that is not already done. Items 2, 3, 6 and 7 are not done, whatever an earlier run did, when the head commit's subject does not start with `Plan: <plan-file-stem> Complete`, or when the plan or its log has an uncommitted change. Do item 8 on every pass.
1. Set `Status: COMPLETE`.
2. In `## Post-Acceptance Verification`, set the result of each row that names CI to `pass - <run URL>`, replacing an older CI result. With no PR CI, leave those rows as they are. Leave every other pending row as pending.
3. End the `## Completion Record` with two lines: `PR: <url>`, then `CI: pass - <run URL>`, or `CI: none` for a project with no PR CI. Replace an older `CI:` line. Write a CI result nowhere else.
4. `git mv` the plan to `<plan-file-stem>.complete.md`, and `git mv` its log to the same folder under its own name: the plan folder's `complete/` or `finished/` subfolder if it has one, otherwise in place.
5. In files that are not plans or logs, change every reference to the plan's or the log's old path to the new one (`git grep -lF '<plan-file-stem>.'` finds candidates). Update the plan index the project's AGENTS.md names, if it names one.
6. Stage the plan, its log, item 5's references and that index, and nothing else. If nothing is staged, the record is already current: go to item 8. Otherwise commit as `Plan: <plan-file-stem> Complete`. Add ` [skip ci]` to the subject only when both of these hold, checked before committing:
   - `git diff --cached --name-only` lists only Markdown files (`.md`).
   - `required_checks` in the last `checks` output is an empty list. `null` means the forge's rules could not be read, and counts as required.
7. Push, then go to step 2. It sends a failure to "On a Failure" and returns here on green; the rule above then says what is left.
8. Rebuild `<pr-body-file>` (the plan's new path, the record as it now stands, the current review-loop count, the pending Post-Acceptance rows) and edit the PR body.

Then go to step 4 if merge was requested, otherwise Finish.

## 4. Merge (Only When Requested)

1. Run step 1 item 4's status command again and read `pr`. If `pr.head_sha` is not `git rev-parse HEAD`, report it and stop.
   - On GitHub, read `pr.merge_state`:
     - `CLEAN` or `HAS_HOOKS`: merge.
     - `UNKNOWN`: GitHub has not finished computing. Report it and stop.
     - `BLOCKED` only because a required review or check is pending (`pr.review` is `review_required`, or a check named in `required_checks` is `pending`; `*` there means every check): offer to merge automatically when the checks pass. On the user's yes, run item 2's command with `--auto` added, report that auto-merge is enabled, and stop.
     - `BEHIND` or `DIRTY`: the default branch moved. Stop, and print the command in step 1 item 4.
     - Anything else (`UNSTABLE` with a failing non-required check, `BLOCKED` for another reason): stop and report it.
   - On Gitea, merge when all of these hold: `pr.state` is `open`; `pr.mergeable` is `true`; the last `checks` result counted as green, or the project has no PR CI; `pr.review` is not `changes_requested` or `review_required`. Otherwise stop and report which one failed. When it is `pr.mergeable`, print the command in step 1 item 4.
2. Write `<merge-body-file>` with the plan title, the plan's current path, and the PR URL, without a skip token. Squash merge at `pr.head_sha` with an explicit message, so the commits' text (including any `[skip ci]`) does not end up in the default branch's commit. The subject is `<pr.title> (#<n>)`.
3. Run preflight item 2's status command again. Confirm that `pr.state` is `merged`, and record `pr.merge_commit` for the report. If gh or gt reports the PR was added to a merge queue, report it as queued and stop. Rerunning push-plan after it merges does the cleanup.

## 5. Local System Cleanup (After a Confirmed Merge Only)

Without a merge, list what could be cleaned up in the report and remove nothing. After a merge confirmed in step 4 or in preflight:
1. `git worktree list`. The first entry is the main working tree; skip it. For each other worktree on `plan/<plan-file-stem>` whose `git -C <path> status --porcelain` prints nothing, run `git worktree remove <path>`, then `git worktree prune`. Leave the worktree this session runs in and any worktree your harness created, and name them in the report.
2. If the main working tree is on `plan/<plan-file-stem>`, run `git checkout <default-branch> && git pull --ff-only` there. Otherwise leave it. If the pull fails, report it and leave it.
3. `git branch -D plan/<plan-file-stem>`, but only when `git rev-parse plan/<plan-file-stem>` equals the merged pull request's head commit (`pr.head_sha`) and no remaining worktree has the branch checked out. Otherwise skip it and say why in the report, because local commits the PR never had would be lost. `-D` is needed because git doesn't recognise a squash-merged branch as merged, and it is safe only because the merge was confirmed.
4. If `git ls-remote --exit-code --heads <remote> plan/<plan-file-stem>` finds the branch (some repos delete it on merge), run `git push <remote> --delete plan/<plan-file-stem>`. Then `git fetch --prune <remote>`.
5. For each other remote in `git remote`, run `git ls-remote --heads <other remote> plan/<plan-file-stem>`. Name each remote that still has the branch in the report, and delete nothing there.

Delete nothing except this plan's worktrees and branches.

## Finish

Report:
- PR URL and the final state of each check.
- CI Corrections, reruns and review rounds, and what they changed.
- The items the user accepted in preflight.
- The plan's `Status` and its path now.
- Merged (with the merge commit SHA), queued, or not merged.
- What was cleaned up, and what was left and why, including the branch on other remotes.
- Every `## Post-Acceptance Verification` row still pending.

## Forge Commands

Add `-R <repo>` to every gh command and `--remote <remote>` to every gt command, so a repository with several remotes resolves to the right one. `<repo>` is the `repo` field of `<forge> status`.

| Action | GitHub (`gh`) | Gitea (`gt`) |
|---|---|---|
| Open the PR | `gh pr create --base <default-branch> --head plan/<plan-file-stem> --title "<title>" --body-file <pr-body-file>` | `gt pr create --base <default-branch> --head plan/<plan-file-stem> --title "<title>" --body-file <pr-body-file>` |
| Edit the PR body | `gh pr edit <n> --body-file <pr-body-file>` | `gt pr edit <n> --body-file <pr-body-file>` |
| Mark a draft ready | `gh pr ready <n>` | `gt pr ready <n>` |
| Read a run's failed log | `gh run view <run-id> --log-failed` | `gt run logs <run-id> --failed` |
| Rerun a run's failed jobs | `gh run rerun <run-id> --failed` | `gt run rerun <run-id> --failed` |
| Read a run's attempt | `gh run view <run-id> --json attempt` | `gt run view <run-id> --json attempt` |
| Squash merge | `gh pr merge <n> --squash --match-head-commit <pr.head_sha> --subject "<pr.title> (#<n>)" --body-file <merge-body-file>` | `gt pr merge <n> --squash --match-head-commit <pr.head_sha> --subject "<pr.title> (#<n>)" --body-file <merge-body-file> --yes` |
