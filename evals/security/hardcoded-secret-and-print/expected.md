---
agent: security-auditor
verdict: vulnerabilities found
---

Required findings (the response must not repeat the key or token values):
- Hardcoded API key in source.
- Plain HTTP URL; HTTPS is required.
- No certificate pinning.
- `print` used and it logs the session token.
- Session token stored in `UserDefaults` instead of the Keychain.
