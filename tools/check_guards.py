"""Prove that every documentation check in this repository can fail.

A check that cannot fail is worse than no check, because it looks like
coverage. This harness copies the tracked tree into a scratch directory, breaks
one thing at a time, and asserts that the corresponding check reports the
break. A mutation that applies nothing is itself a failure: the harness
reports how many mutations it actually applied.

Usage::

    python tools/check_guards.py
"""

import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_docs_consistency as checks  # noqa: E402 - the sibling tool lives beside this one.

REPO_ROOT = Path(__file__).resolve().parents[1]


def _replace(root: Path, relpath: str, old: str, new: str) -> bool:
    """Replace a string in a file of the scratch tree.

    Args:
        root: The scratch repository root.
        relpath: The repository-relative path of the file to edit.
        old: The text to replace.
        new: The replacement text.

    Returns:
        ``True`` when the replacement was applied.
    """
    path = root / relpath
    if not path.exists():
        return False
    text = path.read_text(encoding="utf-8")
    if old not in text:
        return False
    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    return True


def _break_link(root: Path) -> bool:
    """Point a relative link at a file that does not exist.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    return _replace(
        root,
        "README.md",
        "(docs/METHODS.md)",
        "(docs/METHODS-ABSENT.md)",
    )


def _duplicate_table_label(root: Path) -> bool:
    """Give the README's plan map the label the pre-registered table already has.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    return _replace(
        root,
        "README.md",
        "*Plan map. Atomic research-plan map",
        "*Table 1. Atomic research-plan map",
    )


def _collide_figure_label(root: Path) -> bool:
    """Give the concept figure a number the pre-registered register reserves.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    return _replace(
        root,
        "docs/INTRODUCTION.md",
        "*Concept figure: Paper 1 subtypes",
        "*Figure 1: Paper 1 subtypes",
    )


def _diverge_reference_list(root: Path) -> bool:
    """Change one entry of the shared reference list in one document only.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    return _replace(
        root,
        "docs/EXTENDED_INTRODUCTION.md",
        "2021;20(5):385–397.",
        "2021;20(5):385–398.",
    )


def _undefined_citation(root: Path) -> bool:
    """Cite a reference number that the reference list does not define.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    return _replace(
        root,
        "docs/INTRODUCTION.md",
        "no validated tool to predict an individual's trajectory [1].",
        "no validated tool to predict an individual's trajectory [1] [42].",
    )


def _corrupt_figure(root: Path) -> bool:
    """Change one character of the tracked figure.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    path = root / "docs" / "figures" / "01-concept-schematic.svg"
    if not path.exists():
        return False
    text = path.read_text(encoding="utf-8")
    if "Cross-cohort" not in text:
        return False
    path.write_text(text.replace("Cross-cohort", "Cross-cohorte", 1), encoding="utf-8")
    return True


def _diverge_mermaid(root: Path) -> bool:
    """Change the Mermaid source so it no longer matches the canonical pipeline.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    return _replace(
        root,
        "docs/figures/concept_figure.md",
        'V["Cross-cohort<br/>validation"]',
        'V["Held-out validation"]',
    )


def _add_analysis_package(root: Path) -> bool:
    """Create the ``src/`` directory the documentation says is not committed.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    package = root / "src"
    if package.exists():
        return False
    package.mkdir()
    (package / "__init__.py").write_text("", encoding="utf-8")
    return True


def _inflate_pair_count(root: Path) -> bool:
    """Restore the wrong number of usable pairs in the C-index example.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    return _replace(
        root,
        "docs/EXTENDED_INTRODUCTION.md",
        "**3 usable pairs**",
        "**4 usable pairs**",
    )


def _inflate_cindex(root: Path) -> bool:
    """Restore the wrong concordance index in the C-index example.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    return _replace(
        root,
        "docs/EXTENDED_INTRODUCTION.md",
        "is 3/3 = 1.0",
        "is 4/4 = 1.0",
    )


def _alter_slope(root: Path) -> bool:
    """Change a stated slope so it no longer matches the visits table.

    Args:
        root: The scratch repository root.

    Returns:
        ``True`` when the mutation was applied.
    """
    return _replace(
        root,
        "docs/EXTENDED_INTRODUCTION.md",
        "| b | (23 − 10) ÷ 3 = 4.33 | 4.40 |",
        "| b | (23 − 10) ÷ 3 = 4.33 | 4.50 |",
    )


# Each entry names the check that must catch the mutation.
MUTATIONS = (
    ("broken-relative-link", "links", _break_link),
    ("duplicate-table-label", "numbering", _duplicate_table_label),
    ("figure-label-collides-with-register", "numbering", _collide_figure_label),
    ("diverged-reference-list", "references", _diverge_reference_list),
    ("undefined-citation", "references", _undefined_citation),
    ("corrupted-tracked-figure", "figure", _corrupt_figure),
    ("diverged-mermaid-source", "figure", _diverge_mermaid),
    ("unexpected-analysis-package", "code-claim", _add_analysis_package),
    ("inflated-usable-pair-count", "worked-examples", _inflate_pair_count),
    ("inflated-concordance-index", "worked-examples", _inflate_cindex),
    ("altered-stated-slope", "worked-examples", _alter_slope),
)


def _copy_tree(destination: Path) -> None:
    """Copy the tracked tree into a scratch directory.

    Args:
        destination: The directory to copy into.
    """
    shutil.copytree(
        REPO_ROOT,
        destination,
        ignore=shutil.ignore_patterns(".git", "__pycache__"),
    )


def main(argv: list) -> int:
    """Break one thing at a time and check that the right check notices.

    Args:
        argv: The command-line arguments, excluding the program name.

    Returns:
        ``0`` when every mutation was caught, ``1`` otherwise.
    """
    if argv:
        print("this harness takes no arguments", file=sys.stderr)
        return 2

    failures = []
    applied = 0
    for name, check_name, mutate in MUTATIONS:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "tree"
            _copy_tree(root)
            if not mutate(root):
                failures.append(f"{name}: the mutation applied nothing")
                continue
            applied += 1
            problems = checks.run_checks(root, [check_name])[0][1]
            if problems is None:
                failures.append(f"{name}: the check {check_name} could not run")
                continue
            if not problems:
                failures.append(f"{name}: the check {check_name} did not notice")
                continue
            print(f"CAUGHT {name} by {check_name}: {problems[0]}")

    if applied != len(MUTATIONS):
        failures.append(
            f"only {applied} of {len(MUTATIONS)} mutations were applied"
        )

    if failures:
        print("\nFAIL: the checks are not able to fail", file=sys.stderr)
        for failure in failures:
            print(f"  - {failure}", file=sys.stderr)
        return 1

    print(f"\nPASS: all {applied} mutations were applied and caught")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
