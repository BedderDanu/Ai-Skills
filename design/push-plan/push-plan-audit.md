# Audit: Skills/push-plan/SKILL.md

Lines: 97 | Directive-bearing lines: 58 (scanner), roughly 65 distinct directives | Est. tokens: ~2,000 (8,185 bytes)
Audited 2026-10-31 against the working tree, cross-checked against execute-plan, make-plan and review-loop (same tree).
No failure history: the skill is new and has not run against a real PR. Every finding comes from reading the files plus gh 2.102.1's help and source.
The auditor also wrote this skill. Audit mode normally only removes and rewrites (audit.md, "Do not add anything"). This skill is an unrun draft you asked to have cleaned up, so the sheet also proposes additions. Each is marked as one of the findings below.
Each issue appears once. Line citations carry a verbatim quote, so recheck the quote if the file has changed since.

## Needs user decision (10)

| ID | Line | Current | Problem | Options | User Decision |
|---|---|---|---|---|---|
| D1 | 65 | "`git mv` the plan into it, renamed `<plan-file-stem>.complete.md`" | After the rename, the stem is `<stem>.complete`. The L66 commit subject (`Plan: <plan-file-stem> Complete`), every `plan/<plan-file-stem>` in cleanup (L82–85), and a resumed run would all use the wrong name. | (a) **Recommended:** define the term once near the top: "`<plan-file-stem>` is the plan's file name without `.md` and without a `.complete` suffix." (b) Move the plan without renaming it. | My choice is (a). we want the .complete.md in the name because that way you can see a plan has been completed by both it's folder location and file name, without having to open the file and look further. That should simplify doing searching. Not that this reasoning needs to be noted in the skill. |
| D2 | 41 | "`review-loop: <N> rounds with <model>`, with the model as the log records it" | execute-plan's round entries (L54, "include the findings and your assessments") don't record the model. review-loop L95 also adds "` on <effort>` only if the effort level is known", which L41 leaves out. | (a) Copy review-loop's format and omit any part the log doesn't record. (b) Change execute-plan and review-loop so the heading reads `### Review round: <N> (<model>[ on <effort>])`. | I think (b) is actually the correct part here. I've also updated those skills in response. |
| D3 | 83 | "In the main checkout: `git checkout <default-branch> && git pull`." | If the main checkout is on another branch with your own work, this switches it. When the local default branch has diverged, git ≥2.33 with no `pull.*` setting refuses the pull, and with `pull.rebase=false` it makes a merge commit on the default branch, which breaks Hard rule 2. | "If the main checkout is on `plan/<plan-file-stem>`, check out `<default-branch>` and `git pull --ff-only`. Otherwise leave it." | this seems correct |
| D4 | 50 | "the `link` URL holds the run ID after `/runs/`" | Checks from outside GitHub Actions (CircleCI, Vercel and similar) have links that `gh run view` and `gh run rerun` can't open. | "If a failing check's link is not a GitHub Actions run, report the check and link to the user and stop." | That seems reasonable. |
| D5 | 47 | "exit 0 means every check passed, exit 1 means at least one failed." | Wrong in three ways (from gh's source): (1) with no checks, gh errors out immediately even with `--watch` (exit 1, "no checks reported"), which reads as a failure; (2) cancelled checks don't count as failed, so a cancelled run exits 0 and the skill would mark the plan COMPLETE; (3) a required check that never starts (`EXPECTED`) counts as pending, so `--watch` never returns. The open-ended "check again" has no limit either. | **Recommended:** don't use the exit code. After the watch ends, read `gh pr checks <n> --json name,bucket,state,link`: green only if every bucket is `pass` or `skipping`; any `fail` or `cancel` goes to "On a failure". "No checks reported" plus no CI configuration means no PR CI. With CI configuration, check once more after a minute, then report that CI didn't start and stop. Put a limit on the watch: you pick the limit and how to enforce it (e.g. `timeout 60m gh pr checks …`, or the harness's watch tool). On timeout, report the pending checks and stop. | Unfortunately, you know git and gh better than me, so I trust your recommendation |
| D6 | 57 vs review-loop 29 | L57 "Its base is the PR head SHA from before the first CI Correction" / review-loop L29 "Base: `git merge-base HEAD origin/<baseRefName>`" | **Conflict.** review-loop computes its own base for a PR and takes none from its caller, so it would re-review the whole PR, not just the corrections. | (a) **Recommended:** review-loop step 1 gets "If the invoking skill names a base, use it." The base can be recovered as the parent of the `CI Correction 1` commit (subject fixed by L53), so nothing needs recording. (b) Accept a whole-PR review: simpler, but it repeats execute-plan's review. | I went with (a) and added the line to step 1 |
| D7 | 26–29, 68 | L28 "`COMPLETE`: an earlier run reached step 3." / L68 "let CI run on this commit and wait for it." | If the Complete commit's CI fails, there's no path: Status is already COMPLETE and pushed, and a rerun goes straight to step 4, which stops on `BLOCKED`/`UNSTABLE`. The L28 jump also skips items 3–5, so `<default-branch>` is never resolved for cleanup. | **Recommended:** the `COMPLETE` entry runs items 3–5, then goes to step 2 if the head's checks aren't all green, step 4 if merge was requested, otherwise reports and stops. | Sure. In theory, since this is just the "mark as complete" step, and CI had to already pass, I don't see this situation coming up all that much in the grand scheme of things. But it's better to handle it just in case. |
| D8 | 32 | "A merged one means there is nothing to do: report and stop." | A run interrupted after merging, or a PR merged in the web UI or by a merge queue, can never get cleaned up. | **Recommended:** a merged PR goes to step 5 (cleanup), then the report. | Sounds reasonable |
| D9 | 25–32 | — | Under execute-plan L34, stages can be blocked or skipped and the plan still reaches EXECUTED. push-plan would open, and squash-merge, partial work without telling you. | (a) **Recommended:** if the Progress Log has any `blocked` or `skipped` stage, list them and confirm before step 1, and include them in the PR body. (b) Treat the user's push request as acceptance. | Oh, good catch. (a) is correct, but fall back to (b) if the user insists after being notified via (a). |
| D10 | 5, 17 | `disable-model-invocation: false` / "Never chain into push-plan from another skill." | A packaging choice, not a wording one. `false` allows exactly the chaining Hard rule 1 forbids; make-plan and execute-plan use `true`. But the description's plain-language trigger ("push the plan") needs `false`. | (a) Keep `false`. The trigger phrases work, and Hard rule 1 is a soft guard. (b) `true`, like the siblings: only `/push-plan` starts it, so the description's trigger phrases stop mattering. | My bad, this was supposed to be "true" so that i could make final adjustments like "As a last step, lets correct that final nit and then push the plan and merge" and it would still work. Corrected by me. |

## Cut (1)

| ID | Line | Text | Why | Risk if cut |
|---|---|---|---|---|
| X1 | 36 | "stop and report; do not force." | DUPLICATE of Hard rule 3 (L19 "Never force-push."). Keep "stop and report". | None: L19 carries the rule. |

## Rewrite (12)

| ID | Line | Current | Problem | Proposed | Violation condition |
|---|---|---|---|---|---|
| R1 | 66–67 | "Add ` [skip ci]` to the subject only when" … "`git show --stat HEAD` lists nothing but the plan file" | Wrong order: `git show HEAD` inspects the commit after it's made, but the subject has to be chosen first. | "`git diff --cached --stat` lists nothing but the plan file (or its rename)", checked before committing. | A `[skip ci]` commit touching a non-plan file, or an amend done only to add the token. |
| R2 | 82 | "a worktree your harness created should be removed with the harness's own tool. Name either kind in the report and leave it." | Ambiguous: it can read as "remove it" or "leave it". | "Leave the worktree this session runs in and any worktree your harness created; name them in the report." | A harness-owned worktree removed, or one left unreported. |
| R3 | 82 | "`git worktree list`. For each worktree on `plan/<plan-file-stem>`" | The list includes the main working tree, which `git worktree remove` refuses ("is a main working tree"). | "…each worktree other than the first (main) entry…" | `git worktree remove` attempted on the main working tree. |
| R4 | 84 | "`git branch -D plan/<plan-file-stem>`." | Fails while any remaining worktree, including those R2 leaves, has the branch checked out. | Add: "Skip when a remaining worktree has it checked out; say so in the report." | A failed `branch -D` reported as cleanup done. |
| R5 | 43 | "Check `gh pr view <n> --json mergeable -q .mergeable`." | GitHub computes mergeability lazily, so right after `gh pr create` it often returns `UNKNOWN`. | Add: "`UNKNOWN` means GitHub is still computing; check once more, and if it's still `UNKNOWN`, continue (step 4 checks again)." | Treating `UNKNOWN` as clean or as a conflict. |
| R6 | 39, 41, 76 | "The plan file path." / review-loop line / "the plan path" | The PR body goes stale at step 3: the `git mv` changes the path, push-plan's own review rounds change the count, and pending Post-Acceptance rows change. | Step 3, after the push: rebuild the body and run `gh pr edit <n> --body-file <pr-body-file>`. The merge body uses the new path. | A PR body or merge commit naming the old path or the wrong round count. |
| R7 | 57 | "Review fixes are committed on the plan branch and pushed" | review-loop's Progress Log rule covers only "work that landed from execute-plan", so push-plan's rounds may go unlogged. The push timing is also unclear: review-loop says "Do not push during the loop". | "Log each round as `### Review round: <N>` in the `## Progress Log`, continuing the numbering. Push the review fixes after the loop ends, then watch CI again (step 2)." | Review rounds missing from the log, or a push mid-loop. |
| R8 | 73 | "Offer `gh pr merge --auto` only if the user wants it to merge once requirements are met." | Circular: you can't know the user wants it without offering. A bare "may offer" would be a hedge. | "When the state is `BLOCKED` or `BEHIND` only because a required review or check is pending, offer `--auto`; run it only on the user's yes." | `--auto` enabled without a yes in the session. |
| R9 | 77 | "Confirm with `gh pr view <n> --json state,mergeCommit` that `state` is `MERGED`" | On a merge-queue branch with checks passed, `gh pr merge` adds the PR to the queue instead of merging it. | Add: "If gh reports the PR was added to a merge queue, report it as queued and stop. Rerun push-plan after it merges to clean up (D8)." | A queued PR reported as merged or as a failure. |
| R10 | 25, 30 | "Resolve the plan file the same way /execute-plan does, and read it fully." / "Check out `plan/<plan-file-stem>` if it is not current." | The plan is read (item 1) and its Status checked (item 2) before the plan branch is checked out (item 3). In a fresh session on another branch, the file is missing or out of date, so item 2 wrongly stops. | Item order: derive the stem from the argument, check out `plan/<plan-file-stem>` (requiring a clean tree), then resolve and read the plan, also looking in the `complete/` or `finished/` subfolder (D1). | A Status read from a branch other than `plan/<plan-file-stem>`. |
| R11 | 51 | "rerun once with `gh run rerun <run-id> --failed`" | Once per what? And nothing says to watch again after the rerun. | "…rerun that run once, then watch again. A second failure of the same run is a real failure." | Two reruns of one run, or a rerun with no watch afterwards. |
| R12 | 54 | "After three CI Corrections without a green run" | After a `blocked` stop, the next session finds corrections 1–3 already in the log, so it's unclear whether it gets three more. | "After three CI Corrections since the last `blocked` entry…" | A fourth correction without an intervening `blocked`. |

Small fix with no violation condition: L42 `"<plan # Title>"` → `"<the plan's # heading>"`, and L75's `<tmpfile>` → `<merge-body-file>` so it doesn't collide with the PR-body file.

## Conflicts (1)

D6 (push-plan L57 vs review-loop L29). No other line contradicts another once R2 is fixed. Seams that check out:
- execute-plan L69 ("Do **not** mark the plan as complete or move it to a `complete` or `finished` folder"): push-plan step 3 does both.
- execute-plan L73 ("Next steps: `/push-plan <path>`"): matches Hard rule 1.

## Watchlist (2)

Rules governing the interaction surface. Not defects. If you ever see one violated, check the layer stack before writing another rule.

| Line | Rule | Layer that could also control this |
|---|---|---|
| 47 | "If your harness offers a PR-watching tool, use it." | The harness system prompt (T3 and Claude Code have their own rules on watching versus polling). |
| 53, 66 | Commit formats `Plan: <plan-file-stem> CI Correction <N>: …` / `… Complete` | Harness commit attribution trailers and user-level git hooks. The subject prefix is safe; the body isn't yours alone. |

## Reorder

Only R10 (preflight items 1–3). The hard rules already come first.

## Keep as-is

13–14, 18–21, 31, 37–38, 40, 49, 52–53, 56, 61–64, 69, 74, 79–81, 85–97.

Notes:
- L52 "or change its expected value" also stops for a test that legitimately expects the plan's new behaviour. That's conservative but matches your "poorly designed CI tests → propose" rule.
- L68 `gh pr checks --required` with no required checks exits 1 ("no required checks reported"). That still counts as "lists no required checks". Don't read the exit code as a failure.

## Packaging check (skill-spec-checklist)

- §1 Frontmatter: pass (D10 is a design choice, not a spec failure).
- §2 Naming: pass.
- §3 Description: pass. Third person with a "when to use" clause, 252 characters.
- §4 Body: pass (97 lines, no references).
- §5 Packaging: pass.

## Scanner notes (advisory)

The scanner flagged 15 lines. L30 "clean" is defined by `git status --porcelain`, so that flag is a false positive. Of the long lines, L47 (72 words) and L57 (58 words) carry several directives, and D5, D6 and R7 split them.

## Verification pass

Run by an independent general-purpose subagent (Claude, same session, didn't write the sheet), briefed to find errors and misses because the auditor also wrote the skill. It checked about 48 claims, about 36 held, and it read gh's source for the `pr checks` and `pr merge` behaviour. The auditor re-checked its line-number corrections and the git config claim. Changes it caused:

- **Corrected** execute-plan citations: the "mark the plan as complete" line is L69 (it was cited as L70, without its bold markup), and the review-round line is L54 (cited as L55).
- **Added** D6. "Conflicts (0)" was wrong: review-loop computes its own PR base and takes none from its caller.
- **Rewrote** D5. The first draft only bounded the "check again". The exit-code reading was wrong in three ways (no checks, cancelled, `EXPECTED` hangs).
- **Added** D7 (CI failing after COMPLETE, absorbing the old R7 jump), D8 (merged but never cleaned up), D9 (partial plans), R3 (main working tree), R9 (merge queue, replacing the "right outcome" note), R10 (preflight order), R11 (rerun scope), R12 (correction count across sessions), and D1's extension to the L66 commit subject.
- **Moved** the L17 watchlist row to decision D10. Invocation rights are a packaging choice, not an interaction surface.
- **Corrected** D3's reasoning: git ≥2.33 refuses a diverged pull unless `pull.rebase=false` or similar is set. `--ff-only` is still the fix.
- **Corrected** the old R5 (now D6a): the base SHA can be recovered as the parent of the `CI Correction 1` commit, so no recording step is needed.
- **Softened** R2 from "self-contradiction" to "ambiguous". **Fixed** R8's hedge ("may offer") with a condition. **Bounded** R5's recheck.
- **Added** D2's missing `on <effort>` part, and R6's stale path and Post-Acceptance list.
- **Added** the note on audit mode adding text. **Corrected** the Keep-as-is list: L26 and other lines that findings cite are now out.

## Round 2 — applied and re-reviewed (2026-10-31)

All rows were applied as decided. D10: the `disable-model-invocation` key was removed, so the skill defaults to model-invocable and "…then push the plan and merge" triggers it. (The D10 cell above says "true"; the file is what counts.)

A second independent review (general-purpose subagent, briefed to find problems) confirmed 24/24 rows applied. It then found 1 Blocker, 8 Shoulds and 18 Nits in the new text. Fixed:

- **Blocker:** a resumed `COMPLETE` run whose head was a `[skip ci]` commit found no checks and stopped, so "push now, merge later" never merged. A `Complete [skip ci]` head now counts as green, since step 3 only runs after green.
- **Should:**
  - A `COMPLETE` resume with an unpushed `Complete` commit now continues at step 3 item 6.
  - Checks are read only after the PR head matches the local HEAD.
  - The 60-minute wait now handles shells that cap a command's run time, and applies to harness watch tools too.
  - A call with no argument now has a path.
  - A plan branch that's checked out in another worktree is used where it is.
  - A step 3 interrupted with only the plan file dirty continues instead of stopping.
  - `--auto` reuses the merge command's flags and stops after enabling.
  - Review fixes get a commit format, the loop runs only once per round of corrections (now checkable from the Progress Log), and a stuck loop stops.
- **Nits taken:**
  - Hard rule 1 wording and Hard rule 5 synced with step 2.
  - Most recent PR when there are several.
  - `gh auth status --hostname github.com`.
  - Every failing check is handled, and a `cancel` is rerun.
  - The rerun count is read from the run's `attempt`.
  - The deny outcome is specified.
  - "Last entry" is now "last `CI Correction` entry", with a commit format for the blocked mark.
  - The `git log --grep` is scoped to this plan and branch.
  - Step 3 says where to go next.
  - The `BLOCKED` reason is checkable.
  - A failed `--ff-only` is handled.
  - `branch -D` only runs when the local branch equals the merged head (data-loss guard).
- **Nits declined:**
  - Recording the D9 confirmation, so a resumed run doesn't ask again: asking again is safe.
  - One blurb per review model: rare.
  - "Each row that names CI" wording, and the no-PR-CI Post-Acceptance case: low impact.
  - L12 role sentence: kept as a summary line.
- **Resolved after round 2:** a plan with no `complete/` or `finished/` subfolder is renamed to `.complete.md` in place (user decision). Preflight also looks for the renamed file beside the original path.
