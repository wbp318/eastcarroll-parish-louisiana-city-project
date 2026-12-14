#!/usr/bin/env python3
"""Mirror this repo's Markdown into the Obsidian vault, then commit (and push) just those notes.

Runs automatically from .githooks/pre-push on every push to main, or by hand:

    python tools/obsidian_sync.py            # mirror + commit + push the vault
    python tools/obsidian_sync.py --no-push  # mirror + commit only
    python tools/obsidian_sync.py --dry-run  # say what would happen

It delegates the actual copying to the vault's own engine (.brain/sync_repo.py), so this repo
follows the same rules as every other mirrored project. Rules: docs/obsidian-sync.md.

Settings (environment variables, all optional):
    OBSIDIAN_VAULT       vault folder        (default: ~/Documents/second_brain)
    OBSIDIAN_SYNC_PUSH   0 = never push the vault (default 1)
    OBSIDIAN_SYNC        0 = turn the hook off entirely
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
NAME = "eastcarroll-parish-louisiana-city-project"
AREA = "Ventures"
VAULT = Path(os.environ.get("OBSIDIAN_VAULT") or Path.home() / "Documents" / "second_brain")
MIRROR = f"_repos/{NAME}"
NOTE = f"Projects/{AREA}/{NAME}.md"


# Git exports repo-pinning variables (GIT_DIR, GIT_INDEX_FILE, ...) into hooks. Left in place,
# "git -C <vault> commit" would act on THIS repo instead of the vault, so strip them.
CLEAN_ENV = {k: v for k, v in os.environ.items()
             if not (k.startswith("GIT_") and k not in ("GIT_SSH", "GIT_SSH_COMMAND", "GIT_ASKPASS"))}


def git(*args, cwd, check=True, timeout=60, env=None):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", check=check, timeout=timeout,
                          env=env or CLEAN_ENV)


def log(msg):
    print(f"[obsidian-sync] {msg}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-push", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if os.environ.get("OBSIDIAN_SYNC") == "0":
        log("disabled (OBSIDIAN_SYNC=0)")
        return
    engine = VAULT / ".brain" / "sync_repo.py"
    if not engine.exists():
        log(f"no vault engine at {engine}; skipping (set OBSIDIAN_VAULT if the vault moved)")
        return

    # The mirror copies the working tree. Warn if docs differ from what's committed.
    dirty = git("status", "--porcelain", "--", "*.md", cwd=REPO).stdout.strip()
    if dirty:
        log("warning: uncommitted .md changes; the vault will get the working-tree version:")
        for line in dirty.splitlines():
            print("    " + line)

    if args.dry_run:
        log(f"would run {engine.name} for {REPO} -> {VAULT / MIRROR}")
        return

    env = dict(CLEAN_ENV, PYTHONUTF8="1")
    r = subprocess.run([sys.executable, str(engine), str(REPO), NAME, AREA],
                       capture_output=True, text=True, encoding="utf-8", env=env)
    out = (r.stdout + r.stderr).strip()
    if r.returncode != 0:
        log(f"vault engine failed (push continues):\n{out}")
        return
    log(out.splitlines()[-1] if out else "mirrored")

    # Commit ONLY this project's paths, so unrelated work in the vault is never swept in.
    paths = [MIRROR, NOTE]
    git("add", "-A", "--", *paths, cwd=VAULT)
    staged = git("diff", "--cached", "--quiet", "--", *paths, cwd=VAULT, check=False)
    if staged.returncode == 0:
        log("vault already up to date")
        return
    sha = git("rev-parse", "--short", "HEAD", cwd=REPO).stdout.strip()
    subject = git("log", "-1", "--format=%s", cwd=REPO).stdout.strip()
    git("commit", "-m", f"{NAME}: mirror {sha} ({subject})", "--", *paths, cwd=VAULT)
    log(f"vault commit: {NAME} @ {sha}")

    if args.no_push or os.environ.get("OBSIDIAN_SYNC_PUSH") == "0":
        log("not pushing the vault (it'll go out with the next vault push)")
        return
    try:
        p = git("push", cwd=VAULT, check=False, timeout=90,
                env=dict(CLEAN_ENV, GIT_TERMINAL_PROMPT="0"))
    except subprocess.TimeoutExpired:
        log("vault push timed out; the commit is safe locally. Run `git push` in the vault later.")
        return
    if p.returncode == 0:
        log("vault pushed")
    else:
        log("vault push failed; the commit is safe locally. In the vault run: git pull --rebase && git push")
        print("    " + (p.stderr.strip().splitlines() or ["?"])[-1])


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # never block a push because of the mirror
        log(f"error (push continues): {e}")
    sys.exit(0)
