#!/usr/bin/env python3
"""Read-only forge helper for /push-plan.

It answers two questions the same way on GitHub and on Gitea, as JSON on stdout:

  plan_forge.py status [--remote NAME] [--branch NAME] [--settle SECONDS]
      Which forge, repository and default branch the remote points at, and the
      pull requests whose head is the branch. With --settle the script rereads an open
      pull request for up to that many seconds while the forge is still working out
      whether it can merge (mergeable is not true, or GitHub's merge state is UNKNOWN).

  plan_forge.py checks --pr N [--remote NAME] [--wait MINUTES] [--interval SECONDS]
      The state of every check on the pull request's head commit, the checks the base
      branch requires, and one verdict in "result":
        green          every check passed or was skipped
        failed         at least one check failed or was cancelled. With --wait it is reported
                       once the failed run's other jobs have finished, without waiting for
                       other runs.
        pending        checks are still running and none has failed
        skipped        the head commit's subject carries a skip token, and no check ran
        no_checks      no check ran, and the head commit carries no skip token
        head_mismatch  the pull request's head is not the commit given by --head
      Gitea reports a cancelled job as a failure. With --wait the script polls until nothing
      is pending or the time is up, and gives the forge two minutes to see a push and start
      CI before it reports head_mismatch, no_checks or skipped.

It never writes: no push, no pull request edit, no merge, no rerun.
It holds no host, account or repository name; everything comes from the git remote.

GitHub is reached through `gh`. Gitea is reached through the REST API by way of
`gt api`. Sign-in stays with the CLI; this script never sees a token and writes no file.

Exit code 0 means the JSON holds an answer. Any other exit code comes with {"error": ...}.
Run as: python -I -X utf8 plan_forge.py ...   (python3 on Linux and macOS)
"""
import argparse
import fnmatch
import json
import os
import re
import shutil
import subprocess
import sys
import time

PASS, FAIL, CANCEL, SKIP, PENDING = "pass", "fail", "cancel", "skip", "pending"
CI_CONFIG_PATHS = (".github/workflows", ".gitea/workflows", ".forgejo/workflows",
                   ".woodpecker", ".woodpecker.yml", ".woodpecker.yaml")


class ForgeError(Exception):
    pass


def run(cmd, check=True):
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and proc.returncode != 0:
        raise ForgeError("%s failed (exit %d): %s" % (" ".join(cmd[:3]), proc.returncode,
                                                      (proc.stderr or proc.stdout).strip()[:400]))
    return proc


def git(*args, check=True):
    return run(["git", *args], check=check).stdout.strip()


def parse_remote(url):
    """Return (host, owner, repo) from an ssh or http(s) remote URL."""
    url = url.strip()
    m = re.match(r"^[\w.+-]+://(?:[^@/]+@)?([^/]+)/(.+)$", url)       # scheme://[user@]host[:port]/path
    if not m:
        m = re.match(r"^(?:[^@/]+@)?([^:/]+):(.+)$", url)             # [user@]host:path
    if not m:
        raise ForgeError("cannot read the remote URL")
    host, path = m.group(1), m.group(2)
    parts = [p for p in path.split("/") if p]
    if len(parts) < 2:
        raise ForgeError("the remote URL has no owner/repository path")
    repo = parts[-1][:-4] if parts[-1].endswith(".git") else parts[-1]
    return host, parts[-2], repo


class Forge:
    def __init__(self, remote):
        self.remote = remote
        url = git("remote", "get-url", remote, check=False)
        if not url:
            raise ForgeError("no git remote named %r" % remote)
        self.host, self.owner, self.repo = parse_remote(url)
        self.slug = "%s/%s" % (self.owner, self.repo)
        self.gh_repo = self.slug          # gh -R argument; a GitHub Enterprise host is prefixed below
        hostname = self.host.split(":")[0].lower()
        if hostname == "github.com" or hostname.endswith(".github.com"):
            self.kind, self.cli = "github", "gh"
        elif shutil.which("gh") and run(["gh", "auth", "status", "--hostname", hostname], check=False).returncode == 0:
            self.kind, self.cli = "github", "gh"          # GitHub Enterprise: gh is signed in to this host
            self.gh_repo = "%s/%s" % (hostname, self.slug)
        elif shutil.which("gt"):
            self.kind, self.cli = "gitea", "gt"
        else:
            raise ForgeError("the remote is not on GitHub and the Gitea CLI (gt) is not installed")
        if not shutil.which(self.cli):
            raise ForgeError("%s is not installed" % self.cli)

    # --- transport -------------------------------------------------------
    def api(self, path):
        """GET a REST path under the repository and return parsed JSON."""
        full = "repos/%s/%s" % (self.slug, path) if path else "repos/%s" % self.slug
        if self.cli == "gh":
            cmd = ["gh", "api", full]
            if self.host.lower() != "github.com":
                cmd += ["--hostname", self.host.split(":")[0]]
        else:
            cmd = ["gt", "api", "--remote", self.remote, full]
        out = run(cmd).stdout
        try:
            return json.loads(out)
        except ValueError:
            raise ForgeError("%s api returned something that is not JSON for %s" % (self.cli, path))

    # --- repository and pull requests -------------------------------------
    def default_branch(self):
        return self.api("").get("default_branch")

    def _norm_pr(self, p):
        merged = bool(p.get("merged") or p.get("merged_at"))
        return {
            "number": p.get("number"),
            "title": p.get("title"),
            "url": p.get("html_url") or p.get("url"),
            "state": "merged" if merged else p.get("state"),
            "head_sha": (p.get("head") or {}).get("sha"),
            "base": (p.get("base") or {}).get("ref"),
            "mergeable": p.get("mergeable"),
            "draft": bool(p.get("draft")),
            "merge_commit": p.get("merge_commit_sha") if merged else None,
            "updated_at": p.get("updated_at"),
        }

    def prs_for(self, branch):
        if self.kind == "github":
            raw = self.api("pulls?state=all&per_page=100&head=%s:%s" % (self.owner, branch))
        else:
            raw, page = [], 1
            while page <= 10:                                   # 500 most recently updated
                chunk = self.api("pulls?state=all&sort=recentupdate&limit=50&page=%d" % page)
                # Once the head branch is deleted Gitea reports ref as refs/pull/N/head; label keeps the name.
                raw += [p for p in chunk
                        if branch in ((p.get("head") or {}).get("ref"), (p.get("head") or {}).get("label"))]
                if len(chunk) < 50:
                    break
                page += 1
        prs = [self._norm_pr(p) for p in raw]
        prs.sort(key=lambda p: p["number"] or 0, reverse=True)
        if prs and prs[0]["state"] == "open":
            prs[0] = self.open_pr(prs[0]["number"])          # GitHub lists carry no mergeable value
        return prs

    def open_pr(self, number):
        pr = self.pr(number)
        pr.update(self.review_state(number))
        return pr

    def review_state(self, number):
        """Review decision of an open pull request, and GitHub's merge state. None where unknown."""
        out = {"review": None, "merge_state": None}
        if self.cli == "gh":
            proc = run(["gh", "pr", "view", str(number), "-R", self.gh_repo,
                        "--json", "reviewDecision,mergeStateStatus"], check=False)
            if proc.returncode == 0 and proc.stdout.strip():
                data = json.loads(proc.stdout)
                out["review"] = (data.get("reviewDecision") or "none").lower()
                out["merge_state"] = data.get("mergeStateStatus")
        elif self.cli == "gt":
            proc = run(["gt", "pr", "view", str(number), "--remote", self.remote,
                        "--json", "review_decision"], check=False)
            if proc.returncode == 0 and proc.stdout.strip():
                out["review"] = json.loads(proc.stdout).get("review_decision") or "none"
        return out

    def pr(self, number):
        return self._norm_pr(self.api("pulls/%d" % number))

    # --- checks -----------------------------------------------------------
    def checks(self, number, sha):
        if self.kind == "github":
            proc = run(["gh", "pr", "checks", str(number), "-R", self.gh_repo,
                        "--json", "name,bucket,state,link"], check=False)
            text = (proc.stdout or "").strip()
            if not text:
                if "no checks reported" in (proc.stderr or ""):
                    return []
                raise ForgeError("gh pr checks failed: %s" % (proc.stderr or "").strip()[:300])
            rows = json.loads(text)
            return [{"name": r.get("name"),
                     "state": {"pass": PASS, "fail": FAIL, "cancel": CANCEL,
                               "skipping": SKIP, "pending": PENDING}.get(r.get("bucket"), PENDING),
                     "raw": r.get("state"), "url": r.get("link")} for r in rows]
        combined = self.api("commits/%s/status" % sha)
        rows = combined.get("statuses") or []
        table = {"success": PASS, "pending": PENDING, "failure": FAIL, "error": FAIL,
                 "warning": FAIL, "skipped": SKIP}
        return [{"name": r.get("context"),
                 "state": table.get((r.get("status") or r.get("state") or "").lower(), PENDING),
                 "raw": r.get("status") or r.get("state"),
                 "url": self._absolute(r.get("target_url"), combined.get("repository"))} for r in rows]

    def required_checks(self, number, base):
        """Names of the checks the base branch requires, [] for none, None when it cannot be read."""
        if self.kind == "github":
            proc = run(["gh", "pr", "checks", str(number), "-R", self.gh_repo, "--required", "--json", "name"],
                       check=False)
            if (proc.stdout or "").strip():
                return sorted({r.get("name") for r in json.loads(proc.stdout)})
            err = proc.stderr or ""
            return [] if ("no required checks reported" in err or "no checks reported" in err) else None
        try:
            rules = self.api("branch_protections")
        except ForgeError:
            return None
        names = set()
        for rule in rules:
            pattern = rule.get("rule_name") or rule.get("branch_name") or ""
            if rule.get("enable_status_check") and fnmatch.fnmatch(base or "", pattern):
                names.update(rule.get("status_check_contexts") or ["*"])   # no names listed: every check
        return sorted(names)

    @staticmethod
    def _absolute(url, repository):
        """Gitea gives check links as paths; prefix the instance address taken from the repository URL."""
        if not url or not url.startswith("/"):
            return url
        m = re.match(r"^(\w+://[^/]+)", (repository or {}).get("html_url") or "")
        return m.group(1) + url if m else url


def ci_configured():
    top = git("rev-parse", "--show-toplevel")
    return [p for p in CI_CONFIG_PATHS if os.path.exists(os.path.join(top, p))]


def run_id(url):
    m = re.search(r"/actions/runs/(\d+)", url or "")
    return int(m.group(1)) if m else None


def cmd_status(args):
    forge = Forge(args.remote)
    branch = args.branch or git("rev-parse", "--abbrev-ref", "HEAD")
    local = git("rev-parse", "--verify", "--quiet", "refs/heads/" + branch, check=False) or None
    remote_line = git("ls-remote", "--heads", args.remote, branch, check=False)
    prs = forge.prs_for(branch)
    deadline = time.monotonic() + args.settle
    while (prs and prs[0]["state"] == "open" and time.monotonic() < deadline
           and (prs[0]["mergeable"] is not True or prs[0].get("merge_state") == "UNKNOWN")):
        time.sleep(5)
        prs[0] = forge.open_pr(prs[0]["number"])
    return {
        "forge": forge.kind, "cli": forge.cli, "remote": args.remote, "repo": forge.gh_repo,
        "default_branch": forge.default_branch(),
        "branch": branch, "local_head": local,
        "remote_head": remote_line.split()[0] if remote_line else None,
        "ci_config": ci_configured(),
        "pr": prs[0] if prs else None,
        "other_prs": prs[1:],
    }


SKIP_TOKENS = ("[skip ci]", "[ci skip]", "[no ci]", "[skip actions]", "[actions skip]")


def has_skip_token(sha):
    subject = git("log", "-1", "--format=%s", sha, check=False).lower()
    return any(token in subject for token in SKIP_TOKENS)


def verdict(checks, sha=None):
    states = {c["state"] for c in checks}
    if not checks:
        return "skipped" if sha and has_skip_token(sha) else "no_checks"
    if FAIL in states or CANCEL in states:
        return "failed"
    if PENDING in states:
        return "pending"
    return "green"


def failed_run_still_going(checks):
    """True while a job is pending in the same run as a failed or cancelled job."""
    failed_runs = {run_id(c["url"]) for c in checks if c["state"] in (FAIL, CANCEL)} - {None}
    return any(c["state"] == PENDING and run_id(c["url"]) in failed_runs for c in checks)


def cmd_checks(args):
    forge = Forge(args.remote)
    deadline = time.monotonic() + args.wait * 60
    local = git("rev-parse", args.head)
    started = time.monotonic()
    grace = started + min(args.wait * 60, 120)        # time for the forge to see the push and start CI
    last = None
    while True:
        pr = forge.pr(args.pr)
        head_ok = pr["head_sha"] == local
        checks = forge.checks(args.pr, pr["head_sha"]) if head_ok else []
        result = verdict(checks, pr["head_sha"]) if head_ok else "head_mismatch"
        if result != last:
            print("[plan_forge] %s" % result, file=sys.stderr, flush=True)
            last = result
        now = time.monotonic()
        waiting = (result == "pending"
                   or (result == "failed" and failed_run_still_going(checks))
                   or (result == "head_mismatch" and now < grace)
                   or (result in ("no_checks", "skipped") and ci_configured() and now < grace))
        if not waiting or now >= deadline:
            for c in checks:
                c["run_id"] = run_id(c["url"])
            return {"result": result, "forge": forge.kind, "pr": pr["number"], "url": pr["url"],
                    "pr_state": pr["state"], "head_sha": pr["head_sha"], "local_head": local,
                    "ci_config": ci_configured(), "waited_seconds": int(now - started),
                    "required_checks": forge.required_checks(pr["number"], pr["base"]),
                    "checks": checks}
        time.sleep(max(5, args.interval))


def main():
    parser = argparse.ArgumentParser(description="Read-only forge state for /push-plan.")
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("status")
    s.add_argument("--remote", default="origin")
    s.add_argument("--branch")
    s.add_argument("--settle", type=float, default=0,
                   help="seconds to keep rereading an open pull request the forge has not finished checking")
    s.set_defaults(func=cmd_status)
    c = sub.add_parser("checks")
    c.add_argument("--remote", default="origin")
    c.add_argument("--pr", type=int, required=True)
    c.add_argument("--head", default="HEAD", help="commit the pull request head must equal (default: HEAD)")
    c.add_argument("--wait", type=float, default=0, help="minutes to wait for pending checks (default 0: report now)")
    c.add_argument("--interval", type=int, default=30, help="seconds between polls")
    c.set_defaults(func=cmd_checks)
    try:
        args = parser.parse_args()
        print(json.dumps(args.func(args), indent=2))
    except SystemExit as exc:                       # argparse: bad or missing arguments
        if exc.code not in (0, None):
            print(json.dumps({"error": "bad arguments; see the usage text above"}, indent=2))
        raise
    except ForgeError as exc:
        print(json.dumps({"error": str(exc)}, indent=2))
        sys.exit(2)
    except Exception as exc:                        # anything unforeseen still answers in JSON
        print(json.dumps({"error": "%s: %s" % (type(exc).__name__, exc)}, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
