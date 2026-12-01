# CarPlates Architecture

Overview. Normative rules: `.claude/rules/architecture.md`. Decisions and rationale: `decisions/`.

## Context

- iOS 26.0+ app, SwiftUI, single app target.
- Development language: Latin American Spanish (`es-419`).
- Concurrency: default `MainActor` isolation, approachable concurrency enabled.
- Data: SwiftData (local) + `URLSession` (network); source of truth chosen per feature via ADR.
- Third parties: Apple frameworks only unless an ADR approves otherwise.

## Structure

```
CarPlates/
├── Assets.xcassets/
├── Core/
│   ├── Domain/
│   └── Data/
├── Localization/Localizable.xcstrings
├── Main/MyApp.swift
└── Modules/
    └── Root/RootView.swift
```

## Dependencies

```mermaid
flowchart TD
    Main --> Root
    Root --> Coordinator[AppCoordinator]
    Root --> A[Feature module A]
    Root --> B[Feature module B]
    A --> Domain[Core/Domain]
    B --> Domain
    Data[Core/Data] --> Domain
    Main --> Data
```

Main composes concrete implementations (`Core/Data`) and injects them as protocols (`Core/Domain`).

Feature modules never reference each other. `Root` composes them; the single `AppCoordinator` owns navigation.

## Pattern

MVVM with Observation (`@Observable`) and a single `AppCoordinator` in `Root`. Each module defines its own navigation protocol. The view creates its ViewModel with `@State`; dependencies enter through `init` as protocols.

## Decisions

| ADR | Title | Status |
|-----|-------|--------|
| [0001](decisions/0001-modular-structure-and-mvvm.md) | Modular structure and MVVM with Observation | Proposed |
