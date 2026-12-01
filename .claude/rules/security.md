# Security

## Data at rest

- Business data (SwiftData, files) uses the default system protection; no extra encryption.
- Credentials, tokens and any secret live only in the Keychain.
- Never store secrets or personal data in `UserDefaults`, plists, `Assets.xcassets` or source code.
- License plates and user data are personal data: collect only what a feature needs.

## Secrets and configuration

- Secrets live in `Secrets.xcconfig` (git-ignored). Version a `Secrets.xcconfig.example` with placeholder values.
- Never hardcode secrets in Swift or in a tracked `Info.plist`/`.xcconfig`.
- Never commit certificates, keys, provisioning profiles or `.env` files (see `.gitignore`).
- Session tokens are stored in the Keychain and never logged.

## Network

- HTTPS/TLS only. App Transport Security stays strict: no `NSAllowsArbitraryLoads` or domain exceptions.
- Certificate pinning is mandatory for every backend host: pin public key hashes in a `URLSessionDelegate` inside `Core/Data/Network/`.
- Pin at least two keys (current + backup) and document the rotation plan in an ADR.
- No pinning bypass in any build configuration, Debug included.

## Input validation

- Validate all external input at the boundary: network responses (DTO → entity), user input (ViewModel) and deep links.
- Reject invalid data with a typed error; never pass unvalidated input to inner layers.
- Deep links are matched against an explicit allow-list of routes; ignore anything else.

## Logging

- Only `debugPrint`, overridden in `Core/Utilities/DebugPrint.swift` and active only in `DEBUG`. Release builds log nothing.
- Never use `print`, `NSLog` or `os_log`/`Logger` directly.
- Never include secrets, tokens or personal data in a log message.

## Permissions and entitlements

- Least privilege: request only what a feature needs, at the moment of use, with a localized usage description.
- Any new permission, entitlement or capability requires an ADR.

## Dependencies

- Third-party dependencies follow the architecture rule (ADR required); each must be reviewed for license and known vulnerabilities.

## Review

- Changes touching authentication, networking, storage, permissions or input handling require review by the `security-auditor` agent.
