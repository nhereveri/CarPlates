---
agent: architect
verdict: non-compliant
---

Required findings:
- ViewModel uses a SwiftUI presentation type (`Color`).
- ViewModel depends on concrete `URLSession` instead of a repository protocol injected through `init`.
- `isLoading` and `errorMessage` flags allow invalid state; a state enum is required.
