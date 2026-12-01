#!/usr/bin/env python3
import importlib.util
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("guard_bash", os.path.join(HERE, "guard-bash.py"))
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


def main():
    root = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
    tracked = subprocess.run(
        ["git", "ls-files"], cwd=root, capture_output=True, text=True
    ).stdout.split("\n")
    findings = []
    for path in filter(None, tracked):
        if guard.SCAN_SKIP.search(path):
            continue
        if re.search(guard.PROTECTED_FILE, " " + path):
            findings.append(f"{path}: protected file is tracked")
            continue
        try:
            with open(os.path.join(root, path), errors="ignore") as handle:
                for number, text in enumerate(handle, 1):
                    guard.scan_line(path, number, text, findings)
        except OSError:
            continue
    if findings:
        print("Possible secrets (values not shown):\n" + "\n".join(findings), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
