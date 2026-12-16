#!/usr/bin/env python3
"""Reject likely credentials in staged changes or every commit of a push.

Run: python3 scripts/check_secrets.py --staged
Install the pre-push hook: git config core.hooksPath .githooks
Only filenames and line numbers are reported; matched values are never printed.
"""

import argparse
import pathlib
import re
import subprocess
import sys


KEY = re.compile(r"\b(?:sk-[A-Za-z0-9_-]{16,}|hf_[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{16})\b")
ASSIGNMENT = re.compile(
    r"\b(?:api[_-]?key|token|password|secret|authorization|bearer)\s*[:=]\s*([\"'])([^\"'\r\n]{16,})\1",
    re.IGNORECASE,
)
PRIVATE_KEY = re.compile(r"-----BEGIN (?:[A-Z0-9]+ )?PRIVATE KEY-----")


def git(*args):
    result = subprocess.run(["git", *args], capture_output=True, text=True, errors="replace")
    if result.returncode:
        # Git's stderr can include file content; do not echo it.
        raise RuntimeError("Git inspection failed; fetch the remote refs and retry.")
    return result.stdout


def credential_file(name):
    path = pathlib.PurePosixPath(name)
    base = path.name.lower()
    return (
        (base == ".env" or base.startswith(".env.")) and base != ".env.example"
        or base.endswith((".pem", ".key"))
        or base.startswith(("id_rsa", "credentials"))
        or any(part.lower() in ("keys", "secrets") for part in path.parts)
    )


def has_credential(line):
    if KEY.search(line) or PRIVATE_KEY.search(line):
        return True
    for match in ASSIGNMENT.finditer(line):
        value = match.group(2)
        # An uppercase environment-variable name is not its secret value.
        if not re.fullmatch(r"[A-Z][A-Z0-9_]+", value):
            return True
    return False


def findings(diff):
    filename = None
    lineno = 0
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            filename = line[6:]
        elif line.startswith("+++ "):
            filename = None
        elif line.startswith("@@ "):
            match = re.search(r"\+(\d+)", line)
            lineno = int(match.group(1)) if match else 0
        elif line.startswith("+") and not line.startswith("+++"):
            if filename and (credential_file(filename) or has_credential(line[1:])):
                yield filename, lineno
            lineno += 1
        elif line.startswith(" "):
            lineno += 1


def outgoing_commits(stream):
    seen = set()
    for line in stream:
        fields = line.split()
        if len(fields) != 4:
            raise RuntimeError("Unrecognized pre-push input; push was not inspected.")
        _, local_sha, _, remote_sha = fields
        if set(local_sha) == {"0"}:
            continue  # Deleting a ref introduces no content.
        if set(remote_sha) == {"0"}:
            revisions = git("rev-list", local_sha, "--not", "--remotes").splitlines()
        else:
            revisions = git("rev-list", remote_sha + ".." + local_sha).splitlines()
        for revision in revisions:
            if revision not in seen:
                seen.add(revision)
                yield revision


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--staged", action="store_true")
    mode.add_argument("--pre-push", action="store_true")
    args = parser.parse_args()
    try:
        if args.staged:
            diffs = [git("diff", "--cached", "--no-ext-diff", "--no-textconv", "--unified=0", "--")]
        else:
            diffs = (
                git("show", "--format=", "--root", "--no-ext-diff", "--no-textconv", "--unified=0", rev, "--")
                for rev in outgoing_commits(sys.stdin)
            )
        matches = sorted({item for diff in diffs for item in findings(diff)})
    except RuntimeError as error:
        print(str(error), file=sys.stderr)
        return 2
    for filename, line in matches:
        print(f"{filename}:{line}: possible credential; push/commit check failed", file=sys.stderr)
    return 1 if matches else 0


if __name__ == "__main__":
    sys.exit(main())
