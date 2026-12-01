#!/usr/bin/env python3
import json
import os
import re
import sys

PROTECTED = re.compile(
    r"(?:(?:^|/)Secrets\.(?:xcconfig|plist)$"
    r"|(?:^|/)\.env(?:\.(?!example$)[\w-]+)?$"
    r"|\.(?:p12|p8|pem|key|mobileprovision|cer|pfx|jks|keystore)$"
    r"|(?:^|/)id_(?:rsa|ed25519)(?:\.pub)?$"
    r"|\.xcodeproj(?:/|$))"
)


def main():
    try:
        path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")
    except Exception:
        sys.exit(0)
    if path and PROTECTED.search(os.path.normpath(path)):
        print(
            f"Blocked by edit-guard: {os.path.basename(path)} is protected "
            "(secrets, credentials and .xcodeproj are edited by the user, not by agents).",
            file=sys.stderr,
        )
        sys.exit(2)


if __name__ == "__main__":
    main()
