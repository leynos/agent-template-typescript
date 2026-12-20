# Developers' guide

## Generated contributor guidance

The generated `AGENTS.md` contains the shared comments and deferred-work policy,
TypeScript-specific instructions for the strict compiler and Biome, and the
required review checks. Keep the shared policy aligned with the Python and
Rust templates. Permanent, justified diagnostic exceptions are not deferred
work; temporary exceptions need a local issue even when upstream is the blocker.

The template rendering test checks complete policy clauses rather than their
formatting. Update the assertions when making a deliberate policy change.

## Spelling gate

`make spelling` runs `typos-config-builder gate --repository .` through
`uv tool run --python 3.14`, so `uv` must be available and able to provide
Python 3.14. The builder is pinned by `TYPOS_CONFIG_BUILDER_VERSION` in the
Makefile (default `v0.1.4`); override the variable to try another release tag.

The gate regenerates the tracked `typos.toml` from the shared en-GB-oxendict
dictionary and `typos.local.toml`, then checks spelling and the shared phrase
corrections. It reads tracked files only, so stage new Markdown before
expecting it to be checked. Put repository-only exceptions in
`typos.local.toml`; never edit `typos.toml` by hand. When the authority and the
dictionary cache are both unreachable, the builder falls back to its bundled
snapshot and regenerates `typos.toml` from that.

The same target and files live under `template/`, so generated projects carry
the same gate. `template/typos.local.toml` keeps inline code spans exempt in
Markdown only, through `[patterns] markdown_only`.

## Removed machinery

The vendored `scripts/generate_typos_config.py` and `scripts/typos_rollout.py`
(also under `template/scripts/`), their tests, and the `TYPOS_VERSION` pin are
gone; the builder replaces them. `INTERROGATE_TARGETS` now defaults to `tests`,
the repository's only Python.
