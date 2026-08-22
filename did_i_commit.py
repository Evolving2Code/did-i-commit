#!/usr/bin/env python3
"""did-i-commit — guilt-trip your uncommitted changes."""

import argparse
import os
import subprocess
import sys
import time
from datetime import datetime

GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
RESET = "\033[0m"

CLEAN_MESSAGE = "Fully committed. Suspiciously responsible of you."
FRIDAY_MESSAGE = "It's Friday. Sir. Commit."

TIER_MESSAGES = [
    (3600, "You have uncommitted changes. Totally normal."),
    (6 * 3600, "Still uncommitted. It's fine. Everything is fine."),
    (24 * 3600, "It's been a day. Your laptop could die right now."),
    (3 * 86400, "Three days. This is now a personality trait."),
    (7 * 86400, "A WEEK. Are you even going to remember what this code does?"),
]


def run_git(args):
    return subprocess.run(
        ["git"] + args,
        capture_output=True,
        text=True,
        check=False,
    )


def is_git_repo():
    result = run_git(["rev-parse", "--is-inside-work-tree"])
    return result.returncode == 0 and result.stdout.strip() == "true"


def has_uncommitted_changes():
    result = run_git(["status", "--porcelain"])
    return result.returncode == 0 and result.stdout.strip() != ""


def get_changed_files():
    files = set()
    for git_args in (
        ["diff", "--name-only"],
        ["diff", "--cached", "--name-only"],
        ["ls-files", "--others", "--exclude-standard"],
    ):
        result = run_git(git_args)
        if result.returncode == 0 and result.stdout.strip():
            files.update(result.stdout.strip().splitlines())
    return sorted(files)


def oldest_file_mtime(files):
    mtimes = [os.path.getmtime(path) for path in files if os.path.exists(path)]
    return min(mtimes) if mtimes else None


def last_commit_timestamp():
    result = run_git(["log", "-1", "--format=%ct"])
    if result.returncode == 0 and result.stdout.strip():
        return float(result.stdout.strip())
    return None


def dirty_seconds():
    oldest = oldest_file_mtime(get_changed_files())
    if oldest is None:
        oldest = last_commit_timestamp()
    if oldest is None:
        return 0.0
    return max(0.0, time.time() - oldest)


def tier_message(seconds):
    for threshold, message in TIER_MESSAGES:
        if seconds < threshold:
            return message
    return "This is no longer 'in progress.' This is a hostage situation."


def tier_color(seconds):
    if seconds < 6 * 3600:
        return GREEN
    if seconds < 3 * 86400:
        return YELLOW
    return RED


def colorize(text, color, use_color):
    if not use_color:
        return text
    return f"{color}{text}{RESET}"


def main():
    parser = argparse.ArgumentParser(
        prog="did-i-commit",
        description="Check whether you have uncommitted changes and how long they've been dirty.",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Plain message only; no ANSI colors.",
    )
    args = parser.parse_args()

    if not is_git_repo():
        print("Error: current directory is not inside a git repository.", file=sys.stderr)
        sys.exit(1)

    use_color = not args.quiet and sys.stdout.isatty()

    if not has_uncommitted_changes():
        print(colorize(CLEAN_MESSAGE, GREEN, use_color))
        sys.exit(0)

    seconds = dirty_seconds()
    if datetime.now().weekday() == 4:
        message = FRIDAY_MESSAGE
        color = RED
    else:
        message = tier_message(seconds)
        color = tier_color(seconds)

    print(colorize(message, color, use_color))
    sys.exit(1)


if __name__ == "__main__":
    main()
