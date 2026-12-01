# 0001. Modular structure and MVVM with Observation

- **Status:** Proposed (pending confirmation)
- **Date:** 2026-11-30

## Context

CarPlates is a new single-target iOS 26+ SwiftUI project. It needs a structure that scales by feature without over-engineering.

## Decision

1. Organize code into `Main/` (entry point and composition) and `Modules/<Feature>/` (one folder per feature), with `Modules/Root` as the root module.
2. Keep `Assets.xcassets` at the target root and String Catalogs in `Localization/`.
3. Use MVVM with `@Observable` and a single `AppCoordinator` in `Modules/Root/` that implements one navigation protocol per module. No Combine or `ObservableObject` in new code.
4. Inject dependencies as protocols through initializers, composed in `Main/`. No singletons.
5. Modules are folders of the app target, not SPM packages, until there is a concrete reason (build times, reuse, strict boundaries).
6. `Core/` (domain and data layers) exists from the start, shared by all modules; other shared code is added only on the second real need.
7. Data: SwiftData + `URLSession`; DTO → entity → presentation model with explicit mapping; typed `throws` per layer.
8. No third-party dependencies without an ADR.

## Alternatives considered

- **SPM package per module:** real access boundaries, but more setup with no benefit today.
- **MV (no ViewModel) with `@Query`/`@Environment`:** less code, but logic is harder to test in isolation.
- **TCA or another architecture library:** adds a third-party dependency and learning curve; not justified yet.
- **Coordinator per module:** more isolation, more wiring; a single `AppCoordinator` was chosen for simplicity.

## Consequences

- Simple, navigable structure; easy to add features.
- Module boundaries rely on convention and review, not the compiler.
- Migrating to SPM later stays possible because modules do not reference each other.
