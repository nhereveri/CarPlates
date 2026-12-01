# Coding Standards

## Language

- Swift 6 language mode (`SWIFT_VERSION = 6.0`). No build warnings.
- Identifiers, documentation, comments and commit messages in English. Only user-facing UI text is Spanish (`es-419`), in `Localization/`.

## Formatting

- `swift-format` (Apple) is the only formatter; config in `.swift-format` at the repo root.
- Run it on every changed Swift file before finishing. Do not hand-format against it.

## Naming

- Follow the Swift API Design Guidelines: `UpperCamelCase` types, `lowerCamelCase` everything else, names read as phrases, no prefixes, no abbreviations.
- Role suffixes are mandatory:

| Role | Name |
|------|------|
| View | `<Name>View` |
| ViewModel | `<Name>ViewModel` |
| Navigation protocol | `<Name>Navigating` |
| Repository protocol | `<Name>Repository` |
| DTO | `<Name>DTO` |
| Domain entity | `<Name>Entity` |
| Persistence model | `<Name>PersistenceModel` |
| Presentation model | `<Name>Presentation` |
| Error enum | `<Layer>Error` |

## Safety

- Forbidden: force unwrap (`!`), `try!`, `as!`, `fatalError` for recoverable failures, unneeded `Any`/`AnyObject`.
- `let` over `var`; value types over reference types; `final` on every class.
- `guard` for early exits; no nesting beyond 3 levels.
- Default access is `private`, then `internal`; never `public` in the app target.
- Use `@Observable` for observable state; `@MainActor` is implicit (see architecture rule).

## SwiftUI

- Keep `body` small; extract subviews instead of long modifier chains. No `AnyView`.
- Views take plain values and closures; no business logic in views.
- Every view has a `#Preview` with sample data and fake dependencies.

## Comments

- No comments. Code must be self-explanatory; rename or extract instead.
- Allowed only:
  - `TODO:`/`FIXME:` with a tracker reference.
  - The justification comment required by the architecture rule (size-limit exceptions, intentional `try?`).
- No commented-out code.

## Accessibility

- Support Dynamic Type: no fixed font sizes or fixed-height text containers.
- Every non-text control and image has an accessibility label; decorative images are hidden from VoiceOver.
- Touch targets at least 44x44 pt.
- Meet WCAG AA contrast; never convey information by color alone.
- Respect Reduce Motion: replace or remove animations when enabled.
- Support light and dark mode on every screen; colors come from `Assets.xcassets`.

## Commits

- ABSOLUTE RULE: a commit message is exactly one line in English that explains the commit. Nothing else.
- No attribution of any kind: no `Co-Authored-By`, no `Claude-Session`, no "Generated with", no trailers, no body, no links.
- Imperative mood, no type prefix required (e.g. `Add plate list screen`).
- One logical change per commit.
