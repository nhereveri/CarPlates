---
name: security-audit
description: Audit CarPlates code and configuration against the security rule. Use for changes touching auth, network, storage, permissions or input handling, or on request.
---

# Security audit

1. Determine scope: changed files or the paths/areas the user gave; include `.xcodeproj`, plists and `.xcconfig` files when relevant.
2. Delegate to the `security-auditor` agent with that scope. It reads `security.md` and fixes local issues.
3. Findings needing entitlement, ATS, pinning or project-setting changes, or an ADR, are reported to the user and handed to the `architect` agent; do not apply them silently.
4. Never print secret values; reference file and line only.
5. Report: verdict, fixes applied, open findings by severity (critical, high, medium, low).
