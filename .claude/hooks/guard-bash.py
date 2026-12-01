#!/usr/bin/env python3
import json
import os
import re
import shlex
import subprocess
import sys

PROTECTED_FILE = (
    r"(?:(?:^|[\s/=\"'])(?:Secrets\.(?:xcconfig|plist)(?!\.example)|\.env(?:\.(?!example\b)[\w-]+)?)(?=$|[\s\"';|&)])"
    r"|\.(?:p12|p8|pem|key|mobileprovision|cer|pfx|jks|keystore)(?=$|[\s\"';|&)])"
    r"|(?:^|[\s/])id_(?:rsa|ed25519)\b)"
)
SAFE_PREFIX = re.compile(r"^\s*(?:ls|test|\[|git\s+(?:check-ignore|status))\b")
RM_ALLOWED = re.compile(r"(?:^|/)(?:evals/\.runs|\.claude/\.build-state)(?:/|$)")
SECRET_PATTERNS = [
    ("private key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("live API key", re.compile(r"(?:sk|pk|rk)_live_[0-9A-Za-z]{10,}")),
    ("bearer token literal", re.compile(r"Bearer\s+[A-Za-z0-9._\-]{20,}")),
    (
        "hardcoded credential",
        re.compile(r"(?i)(?:api[_-]?key|secret|token|password)\s*[:=]\s*[\"'][^\"'\s]{12,}[\"']"),
    ),
]
SCAN_SKIP = re.compile(r"(?:^evals/|\.example$)")


def block(message):
    print(f"Blocked by guard-bash: {message}", file=sys.stderr)
    sys.exit(2)


def run(args, root):
    result = subprocess.run(args, cwd=root, capture_output=True, text=True)
    return result.stdout


def check_rm(command):
    for match in re.finditer(r"\brm\s+([^;&|]*)", command):
        try:
            tokens = shlex.split(match.group(1))
        except ValueError:
            block("could not parse rm command")
        letters = "".join(t.lstrip("-") for t in tokens if t.startswith("-") and not t.startswith("--"))
        targets = [t for t in tokens if not t.startswith("-")]
        if ("r" in letters.lower() and "f" in letters) or "--recursive" in tokens:
            if not targets or not all(RM_ALLOWED.search(t) for t in targets):
                block("recursive rm is only allowed on evals/.runs and .claude/.build-state")


def check_dangerous(command):
    if re.search(r"\bgit\s+push\b[^;&|]*(?:--force|--force-with-lease|\s-f\b)", command):
        block("force push")
    if re.search(r"\bgit\s+reset\s+--hard\b", command):
        block("git reset --hard")
    if re.search(r"\bgit\s+clean\b[^;&|]*\s-[a-zA-Z]*f", command):
        block("git clean -f")
    if re.search(r"\bgit\s+commit\b[^;&|]*--no-verify", command):
        block("git commit --no-verify")
    check_rm(command)


def check_protected(command):
    if SAFE_PREFIX.match(command):
        return
    if re.search(PROTECTED_FILE, command):
        block("command references a protected secret/credential file")


def added_lines(diff):
    path = None
    line_no = 0
    for raw in diff.splitlines():
        if raw.startswith("+++ b/"):
            path = raw[6:]
        elif raw.startswith("@@"):
            m = re.search(r"\+(\d+)", raw)
            line_no = int(m.group(1)) - 1 if m else 0
        elif raw.startswith("+") and not raw.startswith("+++"):
            line_no += 1
            yield path, line_no, raw[1:]
        elif not raw.startswith("-"):
            line_no += 1


def scan_line(path, line_no, text, findings):
    if not path or SCAN_SKIP.search(path):
        return
    for name, pattern in SECRET_PATTERNS:
        if pattern.search(text):
            findings.append(f"{path}:{line_no} ({name})")


def check_commit(command, root):
    if not re.search(r"\bgit\s+commit\b", command):
        return
    wide = bool(re.search(r"\bgit\s+add\b", command)) or bool(
        re.search(r"\bgit\s+commit\b[^;&|]*\s(?:-[a-zA-Z]*a[a-zA-Z]*|--all)\b", command)
    )
    names = run(["git", "diff", "--cached", "--name-only"], root).split()
    untracked = run(["git", "ls-files", "--others", "--exclude-standard"], root).split() if wide else []
    if wide:
        names += run(["git", "diff", "--name-only"], root).split() + untracked
    bad = [n for n in names if re.search(PROTECTED_FILE, " " + n) and not SCAN_SKIP.search(n)]
    if bad:
        block("commit would include protected files: " + ", ".join(sorted(set(bad))))
    diff = run(["git", "diff", "HEAD" if wide else "--cached", "-U0", "--no-color"], root)
    findings = [] 
    for path, line_no, text in added_lines(diff):
        scan_line(path, line_no, text, findings)
    for path in untracked:
        full = os.path.join(root, path)
        try:
            if os.path.getsize(full) > 1_000_000:
                continue
            with open(full, errors="ignore") as handle:
                for number, text in enumerate(handle, 1):
                    scan_line(path, number, text, findings)
        except OSError:
            continue
    if findings:
        block("possible secrets in commit, values not shown: " + "; ".join(findings[:10]))


def main():
    try:
        command = json.load(sys.stdin).get("tool_input", {}).get("command", "")
    except Exception:
        sys.exit(0)
    if not command:
        sys.exit(0)
    root = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
    check_dangerous(command)
    check_protected(command)
    check_commit(command, root)


if __name__ == "__main__":
    main()
