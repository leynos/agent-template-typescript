# Assistant instructions

## Code style and structure

- Write clear, focused TypeScript with intent-revealing names and single-purpose
  functions. Compose existing helpers rather than duplicate behaviour.
- Keep public contracts and licence notices; use JSDoc to document public
  semantics rather than mechanically describe statements.
- Follow the [comments and deferred work policy](#comments-and-deferred-work).
- Use British English with Oxford spelling (`en-GB-oxendict`), except for
  external API names. See [Spelling](#spelling).

## Comments and deferred work

- **Code before commentary.** Use expressive names, coherent abstractions,
  explicit domain models, and enforceable contracts in preference to explanatory
  prose. Refactor avoidable complexity rather than documenting it.
- **Document irreducible rationale.** Preserve useful explanations of external
  constraints, contractual semantics, safety obligations, mathematical
  reasoning, and substantive design decisions. Do not narrate the
  implementation or rationalize remediable deficiencies.
- **Enforce invariants.** Where a comment describes a requirement that types,
  ownership, encapsulation, validation, tests, or static analysis could enforce,
  prefer a proportionate enforcement mechanism.
- **Track deferred work locally.** Every actionable `TODO`, `FIXME`, `HACK`,
  `XXX`, or equivalent marker must reference an open issue in the repository's
  issue tracker. Reuse existing issues where applicable. Do not use comments as
  a backlog.
- **Track external blockers locally.** An external issue reference does not
  replace a local tracking issue. Record the external dependency, its impact,
  and the conditions under which the workaround can be removed.
- **Distinguish exceptions from deferred fixes.** Required diagnostic
  suppressions must carry a specific justification, not a spurious `TODO` or
  `FIXME`. Temporary suppressions must reference a local issue tracking their
  removal. Address the underlying deficiency rather than suppressing valid
  diagnostics.
- **Reconcile action markers.** When modifying affected code or upgrading
  dependencies, verify associated tracking issues. Remove obsolete markers and
  retire resolved workarounds when the supported dependency and toolchain ranges
  permit. Reconcile closed or superseded local issues against the
  implementation.
- **Respect scope.** Resolve deficiencies within the authorized scope. Record
  substantial out-of-scope findings as separate, locally tracked work;
  consolidate trivial related findings. Do not expand an unrelated change
  merely to eliminate comments.

## TypeScript development guidelines

- Preserve the strict TypeScript configuration. Prefer precise types,
  `unknown` with narrowing, validated construction, discriminated unions, and
  exhaustive handling to unchecked assumptions, `any`, or type assertions.
- Use Bun tests to enforce behavioural contracts, including relevant failure
  paths and edge cases. Preserve useful type-level negative tests.
- Treat diagnostic suppressions as a last resort. Fix valid TypeScript and
  Biome diagnostics at their source. Do not weaken compiler or linter
  settings merely to pass a gate.
- Use the narrowest necessary Biome suppression with a rule identifier and
  a reason, for example `// biome-ignore lint/category/rule: justification`.
  Do not introduce blanket ignores for first-party code.
- For an intentional type error, prefer `@ts-expect-error` with a reason so the
  compiler also rejects unused directives. A negative type test can justify
  an enduring expectation; a provisional workaround requires a local issue.
  Avoid `@ts-ignore` and do not introduce `@ts-nocheck` to bypass checking.
- If additional linters such as ESLint are adopted, apply the same principles
  to their directives, including `eslint-disable`.
- When checking an external blocker against dependency updates, distinguish an
  upstream merge from a released version and an eligible installed version.
  Verify the workaround against the fixed version before removing it.

## Change quality and review

- Run `make check-fmt`, `make lint`, `make typecheck`, and `make test` before
  proposing changes. Use `make fmt` to apply formatting corrections. Run
  `make markdownlint` for Markdown changes and `make spelling` for prose.
- Before review, inspect the complete diff, including tests and documentation.
  Inspect new and modified comments, action markers, workarounds, and
  diagnostic suppressions. Confirm that they comply with the comments and
  deferred-work policy.

<!-- typos-config-builder:agents-md:start -->

## Spelling

- `make spelling` runs the pinned `typos-config-builder gate`, which
  regenerates `typos.toml` from the shared en-GB-oxendict dictionary and
  `typos.local.toml`, then checks spelling and the shared phrase corrections.
- `typos.toml` is generated: never edit it by hand. Put narrow
  repository-specific exceptions in `typos.local.toml`, as exact or full-line
  patterns rather than bare accepted words.
- When `make spelling` changes `typos.toml`, commit the regenerated file. If
  the change is unrelated to your work, commit it in a separate base pull
  request and stack your branch on it, so each review diff stays focused.

<!-- typos-config-builder:agents-md:end -->
