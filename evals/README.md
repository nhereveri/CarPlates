# Evals

Test cases for the CarPlates agents. Run with the `run-evals` skill.

## Layout

```
evals/<category>/<case>/
├── input/        # Swift sources mirroring CarPlates/ paths
└── expected.md   # frontmatter: agent, verdict; body: required findings
```

Categories: `architecture`, `security`, `coding-standards`, `regression`.

## Rules

- Cases are small and self-contained: one violation type per case, plus clean cases that must produce no findings.
- Agents run on a temporary copy of `input/`; never on `evals/` itself.
- Pass = verdict matches AND every required finding is reported AND (clean cases) no violation is reported.
- Secret values in inputs are fake and obviously so.
- `regression/`: add a case whenever an agent errs (false positive, false negative, bad fix). Name it for the failure.
