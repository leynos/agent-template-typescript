"""Template rendering and validation tests.

Validates that the Copier template renders correctly with default values
and that the generated project passes build, typecheck, lint, test, and
format-check workflows.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from pytest_copier.plugin import CopierFixture


def _assert_agents_policy(agents: str) -> None:
    """Check complete rendered policies independently of line wrapping."""
    for heading in (
        "## Comments and deferred work",
        "## TypeScript development guidelines",
        "## Change quality and review",
        "## Spelling",
    ):
        assert heading in agents.splitlines(), f"missing guidance: {heading}"
    blocks = {
        " ".join(block.split())
        for block in re.findall(r"(?m)^- .+(?:\n  .+)*", agents)
    }
    required = (
        (
            "- **Code before commentary.** Use expressive names, coherent "
            "abstractions, explicit domain models, and enforceable contracts "
            "in preference to explanatory prose. Refactor avoidable complexity "
            "rather than documenting it."
        ),
        (
            "- **Document irreducible rationale.** Preserve useful "
            "explanations of external constraints, contractual semantics, "
            "safety obligations, mathematical reasoning, and substantive "
            "design decisions. Do not narrate the implementation or "
            "rationalize remediable deficiencies."
        ),
        (
            "- **Enforce invariants.** Where a comment describes a requirement "
            "that types, ownership, encapsulation, validation, tests, or "
            "static analysis could enforce, prefer a proportionate enforcement "
            "mechanism."
        ),
        (
            "- **Track deferred work locally.** Every actionable `TODO`, "
            "`FIXME`, `HACK`, `XXX`, or equivalent marker must reference an "
            "open issue in the repository's issue tracker. Reuse existing "
            "issues where applicable. Do not use comments as a backlog."
        ),
        (
            "- **Track external blockers locally.** An external issue "
            "reference does not replace a local tracking issue. Record the "
            "external dependency, its impact, and the conditions under which "
            "the workaround can be removed."
        ),
        (
            "- **Distinguish exceptions from deferred fixes.** Required "
            "diagnostic suppressions must carry a specific justification, not "
            "a spurious `TODO` or `FIXME`. Temporary suppressions must "
            "reference a local issue tracking their removal. Address the "
            "underlying deficiency rather than suppressing valid diagnostics."
        ),
        (
            "- **Reconcile action markers.** When modifying affected code or "
            "upgrading dependencies, verify associated tracking issues. Remove "
            "obsolete markers and retire resolved workarounds when the "
            "supported dependency and toolchain ranges permit. Reconcile "
            "closed or superseded local issues against the implementation."
        ),
        (
            "- **Respect scope.** Resolve deficiencies within the authorized "
            "scope. Record substantial out-of-scope findings as separate, "
            "locally tracked work; consolidate trivial related findings. Do "
            "not expand an unrelated change merely to eliminate comments."
        ),
        (
            "- Preserve the strict TypeScript configuration. Prefer precise "
            "types, `unknown` with narrowing, validated construction, "
            "discriminated unions, and exhaustive handling to unchecked "
            "assumptions, `any`, or type assertions."
        ),
        (
            "- Treat diagnostic suppressions as a last resort. Fix valid "
            "TypeScript and Biome diagnostics at their source. Do not weaken "
            "compiler or linter settings merely to pass a gate."
        ),
        (
            "- Use the narrowest necessary Biome suppression with a rule "
            "identifier and a reason, for example `// biome-ignore "
            "lint/category/rule: justification`. Do not introduce blanket "
            "ignores for first-party code."
        ),
        (
            "- For an intentional type error, prefer `@ts-expect-error` with a "
            "reason so the compiler also rejects unused directives. A negative "
            "type test can justify an enduring expectation; a provisional "
            "workaround requires a local issue. Avoid `@ts-ignore` and do not "
            "introduce `@ts-nocheck` to bypass checking."
        ),
        (
            "- If additional linters such as ESLint are adopted, apply the "
            "same principles to their directives, including `eslint-disable`."
        ),
        (
            "- When checking an external blocker against dependency updates, "
            "distinguish an upstream merge from a released version and an "
            "eligible installed version. Verify the workaround against the "
            "fixed version before removing it."
        ),
        (
            "- Before review, inspect the complete diff, including tests and "
            "documentation. Inspect new and modified comments, action markers, "
            "workarounds, and diagnostic suppressions. Confirm that they "
            "comply with the comments and deferred-work policy."
        ),
    )
    for block in required:
        assert block in blocks, f"missing or altered guidance: {block}"


def test_template_renders(tmp_path: Path, copier: CopierFixture) -> None:
    """Template renders with default values."""
    project = copier.copy(
        tmp_path,
        project_name="example-project",
        project_title="Example Project",
        project_description="A test project",
        github_username="testuser",
    )
    assert (project / "package.json").exists(), "package.json should exist"
    agents = project / "AGENTS.md"
    assert agents.exists(), "generated contributor guidance should exist"
    _assert_agents_policy(agents.read_text(encoding="utf-8"))
    assert (project / "tsconfig.json").exists(), "tsconfig.json should exist"
    assert (project / "biome.jsonc").exists(), "biome.jsonc should exist"
    assert (project / "Makefile").exists(), "Makefile should exist"
    assert (project / "typos.toml").exists(), "typos.toml should exist"
    assert (project / "typos.local.toml").exists(), "local overlay should exist"
    assert (project / ".github" / "workflows" / "ci.yml").exists(), (
        "generated CI should enforce the public gates"
    )
    assert (project / "src" / "index.ts").exists(), "src/index.ts should exist"
    assert (
        project / "tests" / "index.test.ts"
    ).exists(), "tests/index.test.ts should exist"


@pytest.mark.parametrize(
    ("project_name", "make_target"),
    [
        ("build-example", "build"),
        ("typecheck-example", "typecheck"),
        ("lint-example", "lint"),
        ("test-example", "test"),
        ("format-example", "check-fmt"),
        ("spelling-example", "spelling"),
    ],
    ids=["build", "typecheck", "lint", "test", "check-fmt", "spelling"],
)
def test_template_make_target(
    tmp_path: Path,
    copier: CopierFixture,
    project_name: str,
    make_target: str,
) -> None:
    """Generated project passes make target."""
    project = copier.copy(
        tmp_path,
        project_name=project_name,
        project_title=project_name.replace("-", " ").title(),
        project_description="A test project",
        github_username="testuser",
    )
    if make_target == "spelling":
        # The spelling gate reads tracked files, so the rendered project must
        # be a Git repository with its files added.
        project.run("git init --quiet && git add -A")
    project.run(f"make {make_target}")


def test_package_json_has_correct_name(tmp_path: Path, copier: CopierFixture) -> None:
    """Generated package.json has the correct project name."""
    project = copier.copy(
        tmp_path,
        project_name="my-cool-project",
        project_title="My Cool Project",
        project_description="A cool project",
        github_username="cooluser",
    )
    package_json = (project / "package.json").read_text()
    assert (
        '"name": "my-cool-project"' in package_json
    ), "package.json should contain the correct project name"
