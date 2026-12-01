#!/usr/bin/env python3
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_state as rs

KINDS = {"code": 0, "security": 1}


def main():
    kind = sys.argv[1] if len(sys.argv) > 1 else ""
    if kind not in KINDS:
        sys.exit(0)
    root = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
    state = rs.state_dir(root)
    rs.write(os.path.join(state, f"reviewed-{kind}"), rs.hashes(root)[KINDS[kind]])
    rs.write(os.path.join(state, "review-rounds"), 0)


if __name__ == "__main__":
    main()
