#!/usr/bin/env python3
import json
import os
import re
import sys

MAX_FILE_LINES = 200
STRING = re.compile(r'"(?:\\.|[^"\\])*"')
RULES = [
    ("print/log call; use debugPrint only", re.compile(r"(?<![\w.])(?:print|NSLog|os_log)\s*\(|\bLogger\s*\(")),
    ("force try", re.compile(r"\btry!")),
    ("force cast", re.compile(r"\bas!")),
    ("fatalError", re.compile(r"\bfatalError\s*\(")),
    ("force unwrap", re.compile(r"(?<=[\w\)\]])!(?![=])")),
    ("public access in app target", re.compile(r"\bpublic\b")),
    ("AnyView", re.compile(r"\bAnyView\b")),
    ("ObservableObject/@Published/Combine", re.compile(r"\bObservableObject\b|@Published\b|\bimport\s+Combine\b")),
    ("DispatchQueue", re.compile(r"\bDispatchQueue\b")),
    ("class must be final", re.compile(r"^\s*(?:(?:private|fileprivate|internal)\s+)?class\s+[A-Z]")),
]
ALLOWED_COMMENT = re.compile(r"//\s*(?:TODO|FIXME):\s*\S")


def check_text(path, text):
    findings = []
    lines = text.splitlines()
    if len(lines) > MAX_FILE_LINES:
        findings.append(f"{path}:1: file has {len(lines)} lines (max {MAX_FILE_LINES})")
    in_block = False
    for number, raw in enumerate(lines, 1):
        stripped = STRING.sub('""', raw)
        if in_block:
            findings.append(f"{path}:{number}: comment")
            in_block = "*/" not in stripped
            continue
        if "/*" in stripped:
            findings.append(f"{path}:{number}: comment")
            in_block = "*/" not in stripped
            continue
        comment = re.search(r"(?<!:)//", stripped)
        code = stripped[: comment.start()] if comment else stripped
        if comment and not ALLOWED_COMMENT.search(stripped):
            findings.append(f"{path}:{number}: comment")
        for name, pattern in RULES:
            if pattern.search(code):
                findings.append(f"{path}:{number}: {name}")
    return findings


def check_file(path, display):
    try:
        with open(path, errors="ignore") as handle:
            return check_text(display, handle.read())
    except OSError:
        return []


def all_files(root):
    for base in ("CarPlates", "CarPlatesTests"):
        for current, _, names in os.walk(os.path.join(root, base)):
            for name in names:
                if name.endswith(".swift"):
                    full = os.path.join(current, name)
                    yield full, os.path.relpath(full, root)


def main():
    root = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
    if "--all" in sys.argv:
        findings = []
        for full, display in all_files(root):
            findings += check_file(full, display)
        if findings:
            print("\n".join(findings), file=sys.stderr)
            sys.exit(1)
        return
    try:
        path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")
    except Exception:
        sys.exit(0)
    if not path.endswith(".swift") or "/evals/" in path:
        sys.exit(0)
    findings = check_file(path, os.path.relpath(path, root))
    if findings:
        print("Rule violations found; fix them now:\n" + "\n".join(findings[:30]), file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
