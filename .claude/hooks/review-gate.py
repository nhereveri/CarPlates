#!/usr/bin/env python3
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_state as rs


def main():
    root = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
    state = rs.state_dir(root)
    code_hash, sec_hash, has_sensitive = rs.hashes(root)
    code_marker = os.path.join(state, "reviewed-code")
    sec_marker = os.path.join(state, "reviewed-security")
    if rs.read(code_marker) is None:
        rs.write(code_marker, code_hash)
    if rs.read(sec_marker) is None:
        rs.write(sec_marker, sec_hash)
    missing = []
    if rs.read(code_marker) != code_hash:
        missing.append("the `code-review` skill (code-reviewer agent)")
    if has_sensitive and rs.read(sec_marker) != sec_hash:
        missing.append("the `security-audit` skill (security-auditor agent)")
    rounds_path = os.path.join(state, "review-rounds")
    if not missing:
        rs.write(rounds_path, 0)
        return
    rounds = int(rs.read(rounds_path) or 0) + 1
    rs.write(rounds_path, rounds)
    if rounds > rs.MAX_ROUNDS:
        print("Review gate: still unreviewed after 2 reminders; letting this turn finish.", file=sys.stderr)
        return
    print("Swift code changed since the last review. Run " + " and ".join(missing) + " before finishing.", file=sys.stderr)
    sys.exit(2)


if __name__ == "__main__":
    main()
