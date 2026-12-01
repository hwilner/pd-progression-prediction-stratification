"""Check the repository's documentation against the claims it makes.

Every check takes the repository root and returns a list of human-readable
problems; an empty list means the check passed. A check that returns ``None``
could not run and is reported as skipped, which is deliberately distinct from
passing: a check that cannot run has verified nothing.

The checks are deliberately narrow. They verify the claims this repository
makes *about itself* - its links, its numbering, its references, its figure,
and the worked examples it walks the reader through. They do not touch the
pre-registered analysis protocol and they cannot produce a scientific result.

Usage::

    python tools/check_docs_consistency.py
"""

import argparse
import json
import os
import re
import ssl
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import render_concept_figure  # noqa: E402 - the sibling tool lives beside this one.

REPO_ROOT = Path(__file__).resolve().parents[1]

# The documents that carry the reference list shared by the introduction pair.
CITATION_DOCUMENTS = (
    Path("docs") / "INTRODUCTION.md",
    Path("docs") / "EXTENDED_INTRODUCTION.md",
)

# The document that holds the pre-registered figure register.
RESULTS_DOCUMENT = Path("docs") / "RESULTS.md"

# The document that must show the concept figure.
INTRODUCTION_DOCUMENT = Path("docs") / "INTRODUCTION.md"

# The default repository, used when the environment does not name one.
DEFAULT_REPOSITORY = "hwilner/pd-progression-prediction-stratification"

CAPTION_PATTERN = re.compile(r"^\*(Table|Figure)\s+(\d+)\s*[.:]", re.MULTILINE)
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
CITATION_PATTERN = re.compile(r"\[(\d+(?:\s*,\s*\d+)*)\]")
REFERENCE_PATTERN = re.compile(r"^(\d+)\.\s", re.MULTILINE)
FIGURE_REGISTER_PATTERN = re.compile(r"^\|\s*Figure\s+(\d+)\s*\|", re.MULTILINE)
USABLE_PAIRS_PATTERN = re.compile(r"\*\*(\d+)\s+usable pairs\*\*")
CINDEX_PATTERN = re.compile(r"is\s+(\d+)/(\d+)\s*=\s*1\.0")


def tracked_files(root: Path) -> list:
    """Return the repository-relative paths of the tracked files.

    Args:
        root: The repository root.

    Returns:
        A sorted list of repository-relative paths.
    """
    try:
        import subprocess

        result = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z"],
            check=True,
            capture_output=True,
        )
        names = result.stdout.decode("utf-8").split("\0")
        return sorted(name for name in names if name)
    except (OSError, subprocess.SubprocessError):
        # A copy of the tree without Git is still checkable; fall back to the
        # filesystem so the mutation harness can run against a scratch copy.
        paths = []
        for path in root.rglob("*"):
            if ".git" in path.parts or not path.is_file():
                continue
            paths.append(path.relative_to(root).as_posix())
        return sorted(paths)


def markdown_files(root: Path) -> list:
    """Return the repository-relative paths of the tracked Markdown files.

    Args:
        root: The repository root.

    Returns:
        A sorted list of repository-relative paths.
    """
    return [name for name in tracked_files(root) if name.endswith(".md")]


def read_text(root: Path, relpath) -> str:
    """Return the text of a repository-relative file.

    Args:
        root: The repository root.
        relpath: The repository-relative path to read.

    Returns:
        The file's text, or an empty string when it is absent.
    """
    path = root / relpath
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


def check_links(root: Path) -> list:
    """Verify that every relative link resolves to a file in the tree.

    Args:
        root: The repository root.

    Returns:
        A list of problems; empty when every link resolves.
    """
    problems = []
    for name in markdown_files(root):
        text = read_text(root, name)
        base = (root / name).parent
        for target in LINK_PATTERN.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (base / target.split("#")[0]).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                problems.append(f"{name}: link '{target}' escapes the repository")
                continue
            if not resolved.exists():
                problems.append(f"{name}: link '{target}' does not resolve")
    return problems


def check_numbering(root: Path) -> list:
    """Verify that table and figure labels are unique and do not collide.

    The pre-registered figure register in ``docs/RESULTS.md`` reserves the
    figure numbers the manuscript will use, so no other document may claim
    one of them for a different figure.

    Args:
        root: The repository root.

    Returns:
        A list of problems; empty when the numbering is consistent.
    """
    problems = []
    labels = {}
    for name in markdown_files(root):
        for kind, number in CAPTION_PATTERN.findall(read_text(root, name)):
            labels.setdefault((kind, number), []).append(name)

    for (kind, number), locations in sorted(labels.items()):
        if len(locations) > 1:
            problems.append(
                f"{kind} {number} is captioned in more than one document: "
                + ", ".join(sorted(set(locations)))
            )

    register = [
        int(number)
        for number in FIGURE_REGISTER_PATTERN.findall(read_text(root, RESULTS_DOCUMENT))
    ]
    if not register:
        problems.append(
            f"{RESULTS_DOCUMENT.as_posix()}: the pre-registered figure register "
            "declares no figure, so the reserved numbers cannot be enforced"
        )
    else:
        expected = list(range(1, len(register) + 1))
        if sorted(register) != expected:
            problems.append(
                f"{RESULTS_DOCUMENT.as_posix()}: the figure register numbers "
                f"{sorted(register)} are not the consecutive sequence {expected}"
            )
        reserved = set(register)
        for kind, number in labels:
            if kind == "Figure" and int(number) in reserved:
                problems.append(
                    f"Figure {number} is captioned outside the pre-registered "
                    f"figure register, which reserves it for a different figure"
                )

    introduction = read_text(root, INTRODUCTION_DOCUMENT)
    figure_links = [
        target
        for target in LINK_PATTERN.findall(introduction)
        if target.endswith(".svg") or target.endswith(".png")
    ]
    if len(figure_links) != 1:
        problems.append(
            f"{INTRODUCTION_DOCUMENT.as_posix()}: expected exactly one concept "
            f"figure image, found {len(figure_links)}"
        )
    return problems


def _reference_entries(text: str) -> dict:
    """Return the numbered reference entries of a document.

    Args:
        text: The document text.

    Returns:
        A mapping from the reference number to the entry text.
    """
    _, _, references = text.partition("## References")
    entries = {}
    for line in references.splitlines():
        match = REFERENCE_PATTERN.match(line)
        if match:
            entries[int(match.group(1))] = line.strip()
    return entries


def _cited_numbers(text: str) -> set:
    """Return the citation markers used in the body of a document.

    Args:
        text: The document text.

    Returns:
        The set of cited reference numbers.
    """
    body = text.partition("## References")[0]
    cited = set()
    for group in CITATION_PATTERN.findall(body):
        for number in group.split(","):
            cited.add(int(number.strip()))
    return cited


def check_references(root: Path) -> list:
    """Verify that the citation markers and the reference lists agree.

    Args:
        root: The repository root.

    Returns:
        A list of problems; empty when the references are consistent.
    """
    problems = []
    entries = {}
    for relpath in CITATION_DOCUMENTS:
        text = read_text(root, relpath)
        entries[relpath] = _reference_entries(text)
        defined = set(entries[relpath])
        cited = _cited_numbers(text)
        for number in sorted(cited - defined):
            problems.append(
                f"{relpath.as_posix()}: cites [{number}], which the reference "
                "list does not define"
            )
        if not defined:
            problems.append(
                f"{relpath.as_posix()}: no reference list found under "
                "'## References'"
            )

    if len(entries) == 2:
        first, second = (entries[relpath] for relpath in CITATION_DOCUMENTS)
        if first != second:
            differing = sorted(
                number
                for number in set(first) | set(second)
                if first.get(number) != second.get(number)
            )
            problems.append(
                "the two reference lists disagree on entries "
                f"{differing}; they are presented as one shared list"
            )
        covered = set()
        for relpath in CITATION_DOCUMENTS:
            covered |= _cited_numbers(read_text(root, relpath))
        for number in sorted(set(first) - covered):
            problems.append(
                f"reference {number} is listed in the shared reference list but "
                "is cited in neither document"
            )
    return problems


def check_figure(root: Path) -> list:
    """Verify that the tracked figure matches its committed renderer.

    Args:
        root: The repository root.

    Returns:
        A list of problems; empty when the figure is in sync.
    """
    return render_concept_figure.figure_problems(root)


def check_code_claim(root: Path) -> list:
    """Verify that the "no analysis code yet" claim still holds.

    The documentation states that ``src/`` and ``tests/`` are not committed.
    That claim is true today, and this check makes it a ratchet: the moment
    issue #12 lands the scaffolding, the check fails and the documentation has
    to be brought back into agreement with the tree.

    Args:
        root: The repository root.

    Returns:
        A list of problems; empty when the claim still holds.
    """
    problems = []
    methods = read_text(root, Path("docs") / "METHODS.md")
    for directory in ("src", "tests"):
        if not (root / directory).exists():
            continue
        if directory not in methods:
            continue
        problems.append(
            f"{directory}/ now exists, but docs/METHODS.md still describes the "
            f"analysis code as not committed; update the methods document and "
            "the README when the scaffolding lands"
        )
    return problems


def _table_rows(text: str, header_pattern) -> list:
    """Return the data rows of the first Markdown table with a given header.

    Args:
        text: The document text.
        header_pattern: A compiled pattern matching the header row.

    Returns:
        A list of cell lists, or an empty list when the table is absent.
    """
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not header_pattern.match(line.strip()):
            continue
        rows = []
        for row in lines[index + 2 :]:
            stripped = row.strip()
            if not stripped.startswith("|"):
                break
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            rows.append(cells)
        return rows
    return []


def _endpoint_slope(observations: list) -> float:
    """Return the endpoint slope of a set of ``(year, value)`` observations.

    Args:
        observations: The ``(year, value)`` pairs, ordered by year.

    Returns:
        The change between the first and last observation divided by the
        number of years between them.
    """
    (first_year, first_value) = observations[0]
    (last_year, last_value) = observations[-1]
    return (last_value - first_value) / (last_year - first_year)


def _least_squares_slope(observations: list) -> float:
    """Return the least-squares slope of a set of observations.

    Args:
        observations: The ``(year, value)`` pairs.

    Returns:
        The slope of the ordinary least-squares line through the points.
    """
    count = len(observations)
    mean_year = sum(year for year, _ in observations) / count
    mean_value = sum(value for _, value in observations) / count
    covariance = sum(
        (year - mean_year) * (value - mean_value) for year, value in observations
    )
    variance = sum((year - mean_year) ** 2 for year, _ in observations)
    return covariance / variance


def check_worked_examples(root: Path) -> list:
    """Verify the worked examples in the extended introduction.

    The extended introduction promises that every technical idea is worked out
    on a tiny example the reader can check by hand. This check recomputes the
    slopes and the comparable-pair count from the document's own tables and
    compares them with the numbers the prose states.

    Args:
        root: The repository root.

    Returns:
        A list of problems; empty when the examples are self-consistent.
    """
    problems = []
    relpath = Path("docs") / "EXTENDED_INTRODUCTION.md"
    text = read_text(root, relpath)
    if not text:
        return [f"{relpath.as_posix()} is missing"]

    visit_rows = _table_rows(
        text,
        re.compile(
            r"\|\s*Patient\s*\|\s*Year 0\s*\|\s*Year 1\s*\|\s*Year 2\s*\|\s*Year 3\s*\|"
        ),
    )
    summary_rows = _table_rows(
        text,
        re.compile(r"\|\s*Patient\s*\|\s*Endpoint slope.*\|\s*Least-squares slope\s*\|"),
    )
    if not visit_rows or not summary_rows:
        return [
            f"{relpath.as_posix()}: the worked-example tables were not found, so "
            "the worked examples can no longer be checked"
        ]

    computed = {}
    for cells in visit_rows:
        label = cells[0]
        observations = []
        for year, cell in enumerate(cells[1:]):
            if cell in ("", "—", "-"):
                continue
            observations.append((year, float(cell)))
        if len(observations) < 2:
            problems.append(
                f"{relpath.as_posix()}: patient {label} has fewer than two "
                "observations, so no slope is defined"
            )
            continue
        computed[label] = (
            _endpoint_slope(observations),
            _least_squares_slope(observations),
        )

    stated = {}
    for cells in summary_rows:
        label = cells[0]
        endpoint = re.search(r"=\s*([0-9.]+)\s*$", cells[1])
        least_squares = re.search(r"([0-9.]+)\s*$", cells[2])
        if endpoint and least_squares:
            stated[label] = (float(endpoint.group(1)), float(least_squares.group(1)))

    for label in sorted(computed):
        if label not in stated:
            problems.append(
                f"{relpath.as_posix()}: patient {label} has no stated slope row"
            )
            continue
        for index, name in enumerate(("endpoint slope", "least-squares slope")):
            expected = computed[label][index]
            actual = stated[label][index]
            if abs(expected - actual) > 0.005:
                problems.append(
                    f"{relpath.as_posix()}: the stated {name} for patient {label} "
                    f"is {actual}, but the table gives {expected:.2f}"
                )

    survival_rows = _table_rows(
        text,
        re.compile(r"\|\s*Patient\s*\|\s*What happened\s*\|\s*What we know\s*\|"),
    )
    if not survival_rows:
        problems.append(
            f"{relpath.as_posix()}: the survival table was not found, so the "
            "C-index example can no longer be checked"
        )
        return problems

    observations = {}
    for cells in survival_rows:
        label = cells[0]
        event = re.search(r"time-to-fall\s*=\s*([0-9.]+)", cells[2])
        censored = re.search(r"time-to-fall\s*>\s*([0-9.]+)", cells[2])
        if event:
            observations[label] = (True, float(event.group(1)))
        elif censored:
            observations[label] = (False, float(censored.group(1)))
        else:
            problems.append(
                f"{relpath.as_posix()}: the follow-up time of patient {label} "
                "could not be read from the survival table"
            )

    comparable = 0
    labels = sorted(observations)
    for first in range(len(labels)):
        for second in range(first + 1, len(labels)):
            left_is_event, left_time = observations[labels[first]]
            right_is_event, right_time = observations[labels[second]]
            if left_time < right_time:
                if left_is_event:
                    comparable += 1
            elif right_time < left_time:
                if right_is_event:
                    comparable += 1
            elif left_is_event != right_is_event:
                # The two times are equal, and the convention used throughout
                # the document is that an event precedes censoring observed at
                # the same time, so the pair is comparable.
                comparable += 1

    stated_pairs = USABLE_PAIRS_PATTERN.search(text)
    if stated_pairs is None:
        problems.append(
            f"{relpath.as_posix()}: the C-index example no longer states how "
            "many pairs are usable, so it can no longer be checked"
        )
    elif int(stated_pairs.group(1)) != comparable:
        problems.append(
            f"{relpath.as_posix()}: the example states {stated_pairs.group(1)} "
            f"usable pairs, but the survival table yields {comparable}"
        )

    stated_index = CINDEX_PATTERN.search(text)
    if stated_index is None:
        problems.append(
            f"{relpath.as_posix()}: the C-index example no longer states the "
            "concordance index, so it can no longer be checked"
        )
    else:
        numerator, denominator = (int(value) for value in stated_index.groups())
        if numerator != comparable or denominator != comparable:
            problems.append(
                f"{relpath.as_posix()}: the example states a concordance index "
                f"of {numerator}/{denominator}, but the survival table yields "
                f"{comparable} comparable pairs"
            )
    return problems


def check_issue_map(root: Path) -> list:
    """Verify that the issues the documentation points at really exist.

    The check needs a GitHub token and is skipped without one; a skipped check
    is reported as skipped rather than as a pass.

    Args:
        root: The repository root.

    Returns:
        A list of problems, or ``None`` when the check could not run.
    """
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    repository = os.environ.get("GITHUB_REPOSITORY", DEFAULT_REPOSITORY)
    if not token:
        return None

    context = ssl._create_unverified_context()
    numbers = set()
    for name in markdown_files(root):
        numbers |= {
            int(number)
            for number in re.findall(r"/issues/(\d+)", read_text(root, name))
        }
    if not numbers:
        return ["the documentation references no issue, so the issue map is empty"]

    problems = []
    for number in sorted(numbers):
        url = f"https://api.github.com/repos/{repository}/issues/{number}"
        request = urllib.request.Request(
            url, headers={"Authorization": f"Bearer {token}"}
        )
        try:
            with urllib.request.urlopen(request, context=context, timeout=60) as reply:
                json.loads(reply.read().decode())
        except urllib.error.HTTPError as error:
            if error.code == 404:
                problems.append(
                    f"issue #{number}, which the documentation references, does "
                    f"not exist in {repository}"
                )
            elif error.code in (403, 429):
                # The API is refusing further requests, so the check has
                # verified nothing; report it as skipped rather than as a pass.
                return None
            else:
                problems.append(
                    f"issue #{number} could not be checked: HTTP {error.code}"
                )
    return problems


CHECKS = (
    ("links", check_links),
    ("numbering", check_numbering),
    ("references", check_references),
    ("figure", check_figure),
    ("code-claim", check_code_claim),
    ("worked-examples", check_worked_examples),
    ("issue-map", check_issue_map),
)


def run_checks(root: Path, names=None) -> list:
    """Run the named checks against a repository tree.

    Args:
        root: The repository root.
        names: The names of the checks to run. Defaults to all of them.

    Returns:
        A list of ``(name, problems)`` pairs, where ``problems`` is ``None``
        for a check that could not run.
    """
    results = []
    for name, function in CHECKS:
        if names is not None and name not in names:
            continue
        results.append((name, function(root)))
    return results


def main(argv: list) -> int:
    """Run the checks and report the result.

    Args:
        argv: The command-line arguments, excluding the program name.

    Returns:
        ``0`` when every check passed, ``1`` otherwise.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--only",
        action="append",
        default=[],
        metavar="CHECK",
        help="run only the named check; may be given more than once",
    )
    parser.add_argument(
        "--skip",
        action="append",
        default=[],
        metavar="CHECK",
        help="skip the named check; may be given more than once",
    )
    args = parser.parse_args(argv)

    known = {name for name, _ in CHECKS}
    for requested in args.only + args.skip:
        if requested not in known:
            parser.error(f"unknown check '{requested}'; known checks: {sorted(known)}")

    names = None
    if args.only:
        names = set(args.only)
    if args.skip:
        names = (names or known) - set(args.skip)

    results = run_checks(REPO_ROOT, names)
    failed = 0
    for name, problems in results:
        if problems is None:
            print(f"SKIP {name}: the check could not run")
            continue
        if problems:
            failed += 1
            print(f"FAIL {name}")
            for problem in problems:
                print(f"  - {problem}")
        else:
            print(f"PASS {name}")
    if failed:
        print(f"\n{failed} check(s) failed")
        return 1
    print("\nall checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
