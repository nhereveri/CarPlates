# Architecture

Pattern: MVVM with Observation + a single `AppCoordinator`. Rationale: `docs/architecture/decisions/`.

## Responsibilities

- View (SwiftUI): presentation and event wiring only. No business logic or data access.
- ViewModel (`@Observable`): screen state, presentation logic, service orchestration. Knows no views or SwiftUI presentation types (`View`, `Color`).
- Models/services: data and business rules. Services with external effects (network, disk, location, camera) sit behind a protocol.
- `AppCoordinator`: sole owner of app navigation.
- No Combine, `ObservableObject` or `@Published` in new code.

## ViewModel ownership

- The view creates its ViewModel in `init` and stores it with `@State`.
- Dependencies and the navigation protocol reach the ViewModel through `init`, as protocols.

## State

- Enum for the load lifecycle (`idle`, `loading`, `loaded`, `error`); plain properties for the rest.
- No flag combinations that allow invalid states (`isLoading` + `errorMessage`).

## Actions

- Views call named ViewModel methods (`save()`, `select(_:)`).
- Async actions are launched from the view (`.task`, `Task`); ViewModels do not create loose `Task`s.

## Navigation

- One `AppCoordinator` in `Modules/Root/` owns all navigation.
- Each module defines its own navigation protocol (e.g. `PlatesNavigating`) with only the exits it needs.
- `AppCoordinator` implements those protocols; the protocol is injected into the ViewModel.
- Modules never reference `AppCoordinator` or each other.

## Files and names

- One type per file. Per module: `<Name>View.swift`, `<Name>ViewModel.swift`, `<Name>Navigating.swift`.
- Every view has a `#Preview` with sample data and fake dependencies.

## Directory structure

```
CarPlates/
├── Assets.xcassets/   # target root
├── Core/              # shared domain and data layer
├── Localization/      # String Catalogs
├── Main/              # @main, composition root, startup config only
└── Modules/
    └── <Name>/        # one folder per feature; Root/ is the root module
```

- `CarPlates/` is a synchronized folder: create or move files on disk; never edit the `.xcodeproj`.
- Modules are folders of the app target, not SPM packages.
- No new top-level directory under `CarPlates/` without an ADR.
- Module layout starts flat; add subfolders only when needed: `Components/`, `Models/`.
- `Core/` holds the domain and data layers shared by all modules. Modules depend on it; it depends on no module.
- Other shared code (design system, utilities) goes in a new sibling of `Modules/` only on the second real need.

## Concurrency

- Project default isolation is `MainActor` (`SWIFT_DEFAULT_ACTOR_ISOLATION`) with approachable concurrency: everything is `@MainActor` unless stated.
- Use `async/await`, `actor` and `nonisolated` for I/O and heavy work; never block the main thread.
- Types crossing isolation boundaries are `Sendable`.
- No `DispatchQueue` or completion callbacks in new code unless an Apple API offers no async alternative.

## Localization and resources

- All user-facing text lives in `Localization/` String Catalogs; no UI string literals elsewhere. Development language is `es-419`.
- Images and colors live in `Assets.xcassets`; no magic color values or image names in code.

## Data layer

Data comes from local storage (SwiftData) and network (`URLSession`). Everything lives in `Core/`:

```
Core/
├── Domain/      # entities, repository protocols
├── Utilities/   # cross-cutting helpers (e.g. DebugPrint)
└── Data/
    ├── Network/       # API client, DTOs
    ├── Persistence/   # SwiftData container, persistence models
    └── Repositories/  # repository implementations
```

- ViewModels access data only through repository protocols from `Core/Domain/`.
- Types per layer, with explicit mapping at each boundary:
  - DTO: network boundary only.
  - Persistence model (SwiftData `@Model`): persistence boundary only.
  - Entity: domain type used by repositories and services.
  - Presentation model: built in the ViewModel from entities for the view.
- DTOs and persistence models never leave `Core/Data/`; entities never reach views directly.
- Source of truth (local vs network) is chosen per feature and recorded in an ADR.

## Error handling

- Use typed `throws` per layer; no `Result` for async APIs and no untyped `throws` in project code.
- Each layer defines its own error enum (e.g. `DataError`, `DomainError`) and maps lower-layer errors at the boundary; lower-layer errors never leak upward.
- The ViewModel maps domain errors to the `error` state with a localized, user-facing message.
- Never swallow errors silently (`try?`, empty `catch`) unless the failure is explicitly irrelevant, with a comment saying why.
- No `fatalError`, `try!` or force unwrap for recoverable failures.

## Third-party dependencies

- Apple frameworks only by default.
- Any third-party library requires an ADR stating need, alternatives, license and exit plan, and `architect` review.
- Wrap approved libraries behind a protocol in `Core/` so they stay replaceable.

## Size limits

- Max 200 lines per file; max 25 lines per function or method. A view's `body` counts as a function: split into subviews.
- Exceed only with the justification comment allowed by `coding-standards.md`; first fix the design (SRP, extraction) before raising the limit.

## Parameter limit

- Max 4 parameters on any function, method, `init`, factory, callback or closure type.
- Implicit parameters count: `self` in instance methods and any implicit/captured input. An instance method takes at most 3 explicit parameters; a static function, `init` or free function takes at most 4.
- Apple APIs are exempt: call them as declared; do not wrap them only to reduce parameters.
- Over the limit, group parameters into one object and pass it. Group by cohesion: parameters that change together or describe one concept go together; never bundle unrelated values.
- Pick the object type by layer:
  - View/ViewModel: presentation model or configuration struct (e.g. `PlateRowPresentation`).
  - Domain/services: model or entity.
  - Network/persistence boundaries: DTO.
  - Dependencies and collaborators: a dedicated dependencies struct (e.g. `PlatesViewModel.Dependencies`).
- Grouping objects are value types (`struct`), immutable by default, named for the concept, not `Params`/`Options`/`Data`.
- Do not split a function just to meet the limit; fix the design (SRP) first.

## Design principles

New code MUST satisfy these; architecture review checks them.

### SOLID

- S: one reason to change per type. Never mix view, ViewModel, service and coordinator roles.
- O: extend with new types conforming to a protocol, not by editing `switch`/`if` chains. `switch` over a stable own enum is fine.
- L: any conformance (real, fake, preview) must be substitutable without the consumer noticing.
- I: small, consumer-specific protocols. No catch-all protocols.
- D: ViewModels depend on protocols, never concrete types. `Main/` picks implementations.

### DRY

- Do not duplicate knowledge: business rules, texts, constants, colors, formats have one source (model, String Catalog, `Assets.xcassets`).
- Extract on the second occurrence of the same rule, not of similar-looking code.
- Extracted code stays in its module until a second module needs it.

### KISS

- Simplest solution that meets the requirements and these rules.
- Prefer value types, functions and view composition over hierarchies, advanced generics or metaprogramming.

### YAGNI

- No modules, layers, protocols, parameters or configuration "just in case".
- Create a protocol only for an external-effects boundary, an injected collaborator or a real second implementation.
- Shared code, SPM packages and third-party libraries only for a present, real need.

### Coupling

- Modules never reference other modules' internals or `Root`; they talk through protocols and simple values.
- One dependency direction, no cycles: `Main` → `Root` → modules → shared code.
- Minimal visibility: `private`/`internal` by default; no `public` in the app target.
- Views never touch services or persistence models; they talk to their ViewModel.

### Dependency Injection

- Constructor injection only, with protocols.
- Single composition point in `Main/` creates and wires concrete implementations; nowhere else instantiates them.
- Forbidden: singletons, mutable global state, `static` dependencies, service locators.
- Every dependency must be replaceable by a fake in tests and previews.

## Architecture changes

Changing any rule here requires: review by the `architect` agent, an ADR in `docs/architecture/decisions/`, and updating this file and `docs/architecture/README.md` in the same change.
