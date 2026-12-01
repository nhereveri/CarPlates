# Testing

## Scope

- Unit tests only. No UI tests, snapshot tests or performance tests.
- Test logic, not views: ViewModels, `AppCoordinator`, mappings (DTO/entity/persistence/presentation), input validation, repositories and error mapping.
- Do not test SwiftUI views, Apple APIs or trivial types (plain structs without behavior).

## Framework

- Swift Testing (`import Testing`, `@Test`, `#expect`, `#require`, `@Suite`). Do not use XCTest.
- Tests are `async`/`throws` natively; no `XCTestExpectation` or sleeps.

## Timing

- Tests are written after the feature is stable, in a dedicated change. A feature is not done for review until its logic tests exist.
- TDD is optional.

## Structure

- Tests live in the `CarPlatesTests` target, mirroring `CarPlates/` paths: `Modules/Plates/PlatesViewModel.swift` → `CarPlatesTests/Modules/Plates/PlatesViewModelTests.swift`.
- One `@Suite` per type under test; one test per behavior.
- Test names state behavior: `loadsPlatesWhenRepositorySucceeds`, `showsErrorWhenRepositoryFails`.
- Arrange / act / assert, with blank lines between phases. One logical assertion per test.
- Tests obey `coding-standards.md` (no comments, no force unwrap; use `#require`) and the 4-parameter limit.

## Test doubles

- Hand-written fakes that conform to the protocol under test; no mocking libraries.
- Fakes live in `CarPlatesTests/Fakes/`, record calls and expose settable results/errors.
- Preview fakes are separate: simple sample-data conformances in the app target under `#if DEBUG`, in `<Name>Repository+Preview.swift` next to the protocol's module. Tests never use preview fakes.
- Never use real network, disk, Keychain, clock or randomness in tests; inject them as protocols.

## Coverage

- At least 80% line coverage on ViewModels, `Core/Domain` and `Core/Data`.
- No global minimum; views are excluded.

## Determinism

- Tests are independent, order-agnostic and parallel-safe; no shared mutable state.
- No dependence on locale, time zone or current date: inject them.
