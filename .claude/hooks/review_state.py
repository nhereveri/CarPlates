import hashlib
import os
import re

SKIP_DIRS = {".git", ".claude", "evals", "DerivedData", "build", ".build", "docs"}
SENSITIVE_CONTENT = re.compile(r"Keychain|SecItem|URLSession|UserDefaults|LocalAuthentication")
SENSITIVE_EXT = (".xcconfig", ".entitlements")
MAX_ROUNDS = 2


def state_dir(root):
    path = os.path.join(root, ".claude", ".build-state")
    os.makedirs(path, exist_ok=True)
    return path


def walk(root):
    for current, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.endswith(".xcodeproj"))
        for name in sorted(names):
            yield os.path.join(current, name)


def digest(paths):
    sha = hashlib.sha256()
    for path in paths:
        try:
            with open(path, "rb") as handle:
                sha.update(path.encode() + handle.read())
        except OSError:
            continue
    return sha.hexdigest()


def hashes(root):
    code, sensitive = [], []
    for path in walk(root):
        if path.endswith(".swift"):
            code.append(path)
            try:
                with open(path, errors="ignore") as handle:
                    text = handle.read()
            except OSError:
                continue
            if "/Data/" in path or SENSITIVE_CONTENT.search(text):
                sensitive.append(path)
        elif path.endswith(SENSITIVE_EXT) or os.path.basename(path) == "Info.plist":
            sensitive.append(path)
    return digest(code), digest(sensitive), bool(sensitive)


def read(path):
    try:
        with open(path) as handle:
            return handle.read().strip()
    except OSError:
        return None


def write(path, value):
    with open(path, "w") as handle:
        handle.write(str(value))
