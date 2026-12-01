"""Render the Paper 2 concept figure and verify the tracked copies.

The figure has a single source of truth: the node and edge table below. This
module derives from it both the rendered SVG and the canonical Mermaid source,
so the picture in the documentation and the editable Mermaid cannot drift
apart. The renderer uses only the standard library and emits a deterministic
byte stream, which is what makes the ``--check`` mode meaningful: the tracked
figure must be byte-identical to a fresh rendering.

Usage::

    python tools/render_concept_figure.py            # write the tracked figure
    python tools/render_concept_figure.py --check    # verify the tracked copies
"""

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
FIGURE_RELPATH = Path("docs") / "figures" / "01-concept-schematic.svg"

# The figure is the rendered form of the pipeline in ``docs/METHODS.md``:
# Paper 1's subtypes feed trajectory and survival models, the two model
# families are compared subtype-aware against subtype-agnostic, validated on
# held-out cohorts, and finally converted into a trial-enrichment simulation.
NODES = {
    "A": ("input", ("Paper 1 subtypes +", "harmonized longitudinal data")),
    "T": ("model", ("Trajectory models", "per-patient slopes")),
    "S": ("model", ("Survival models", "time to milestones")),
    "C": ("decision", ("Subtype-aware vs", "subtype-agnostic")),
    "V": ("output", ("Cross-cohort", "validation")),
    "E": ("output", ("Trial enrichment simulation", "fewer participants needed")),
}

EDGES = (
    ("A", "T"),
    ("A", "S"),
    ("T", "C"),
    ("S", "C"),
    ("C", "V"),
    ("V", "E"),
)

# Documents that embed the canonical Mermaid source. The figure and the
# Mermaid must describe the same pipeline, so the check compares both against
# the table above rather than against each other.
MERMAID_EMBEDDER_RELPATHS = (
    Path("docs") / "figures" / "concept_figure.md",
    Path("docs") / "EXTENDED_INTRODUCTION.md",
)

# The vertical order of the two branches: the trajectory branch on top and the
# survival branch underneath, with the shared comparison node in between.
COLUMNS = (("A",), ("T", "S"), ("C",), ("V",), ("E",))
TOP_ROW = {"T"}
BOTTOM_ROW = {"S"}

FONT_SIZE = 13
TITLE_SIZE = 16
LINE_HEIGHT = 20
CHAR_WIDTH_RATIO = 0.60  # Conservative width of one character per font size.
PAD_X = 14
PAD_Y = 16
COLUMN_GAP = 46
ROW_OFFSET = 126
DIAMOND_HALF_HEIGHT = 66
MARGIN = 26

# Presentation attributes rather than a stylesheet, so the figure renders the
# same way in a browser, in a Markdown preview, and in a PDF conversion.
STYLES = {
    "input": ("#eef2f7", "#5b6b7f"),
    "model": ("#e7f0f8", "#3f6ea5"),
    "decision": ("#fdf3e0", "#b07d2b"),
    "output": ("#eaf4ec", "#3f7d52"),
}
TEXT_COLOR = "#1f2933"
EDGE_COLOR = "#5b6b7f"
FONT_FAMILY = "Helvetica, Arial, sans-serif"


def canonical_mermaid() -> str:
    """Return the canonical Mermaid source derived from the node table.

    Every node is declared once and then referenced by its bare identifier, so
    the block stays readable and the declarations cannot contradict the edges.

    Returns:
        The Mermaid block, without the surrounding code fence.
    """
    lines = ["flowchart LR"]
    for node_id in NODES:
        lines.append(f"    {_mermaid_node(node_id)}")
    for source, target in EDGES:
        lines.append(f"    {source} --> {target}")
    return "\n".join(lines)


def _mermaid_node(node_id: str) -> str:
    """Return the Mermaid node declaration for ``node_id``.

    Args:
        node_id: Identifier of a node in the ``NODES`` table.

    Returns:
        The quoted node declaration, using the decision shape for comparisons.
    """
    kind, lines = NODES[node_id]
    label = "<br/>".join(lines)
    if kind == "decision":
        return f'{node_id}{{"{label}"}}'
    return f'{node_id}["{label}"]'


def _text_width(lines: tuple) -> float:
    """Return the estimated rendered width of the widest line.

    Args:
        lines: The text lines of a node label.

    Returns:
        The estimated width in user units.
    """
    return max(len(line) for line in lines) * FONT_SIZE * CHAR_WIDTH_RATIO


def _node_size(node_id: str) -> tuple:
    """Return the drawn size of a node.

    Args:
        node_id: Identifier of a node in the ``NODES`` table.

    Returns:
        A ``(width, height)`` pair in user units.
    """
    kind, lines = NODES[node_id]
    width = _text_width(lines) + 2 * PAD_X
    height = len(lines) * LINE_HEIGHT + 2 * PAD_Y
    if kind == "decision":
        # A rhombus is drawn around the text, so the inscribed width available
        # at the first and last text line is narrower than the full width.
        inset = 1.0 - (LINE_HEIGHT / 2.0) / DIAMOND_HALF_HEIGHT
        width = 2.0 * (max(_text_width(lines) / (2.0 * inset), 60.0) + 14.0)
    return width, height


def _fmt(value: float) -> str:
    """Format a coordinate without trailing zeros, so output stays stable.

    Args:
        value: The coordinate in user units.

    Returns:
        The formatted coordinate.
    """
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return "0" if text in ("", "-0") else text


def _layout() -> dict:
    """Compute the position and size of every node and the canvas.

    Returns:
        A mapping with the canvas size, the per-node geometry, and the edge
        routing points.
    """
    sizes = {node_id: _node_size(node_id) for node_id in NODES}
    column_widths = []
    for column in COLUMNS:
        width = 0.0
        for node_id in column:
            node_width = sizes[node_id][0]
            if NODES[node_id][0] == "decision":
                node_width = sizes[node_id][0]
            width = max(width, node_width)
        column_widths.append(width)

    total_width = sum(column_widths) + COLUMN_GAP * (len(COLUMNS) - 1) + 2 * MARGIN

    top_centre = TITLE_SIZE + 22 + sizes["T"][1] / 2.0
    bottom_centre = top_centre + 2 * ROW_OFFSET
    middle_centre = (top_centre + bottom_centre) / 2.0

    boxes = {}
    x = MARGIN
    for column, column_width in zip(COLUMNS, column_widths):
        centre_x = x + column_width / 2.0
        for node_id in column:
            width, height = sizes[node_id]
            if node_id in TOP_ROW:
                centre_y = top_centre
            elif node_id in BOTTOM_ROW:
                centre_y = bottom_centre
            else:
                centre_y = middle_centre
            boxes[node_id] = {
                "cx": centre_x,
                "cy": centre_y,
                "width": width,
                "height": height,
            }
        x += column_width + COLUMN_GAP

    canvas_height = bottom_centre + sizes["S"][1] / 2.0 + MARGIN
    return {
        "boxes": boxes,
        "width": total_width,
        "height": canvas_height,
        "middle_centre": middle_centre,
    }


def _edge_points(source: str, target: str, layout: dict) -> list:
    """Return the polyline routing one edge between two nodes.

    Args:
        source: Identifier of the upstream node.
        target: Identifier of the downstream node.
        layout: The computed layout.

    Returns:
        A list of ``(x, y)`` points; the last point is the arrow tip.
    """
    boxes = layout["boxes"]
    src = boxes[source]
    dst = boxes[target]
    kind = NODES[target][0]

    if kind == "decision":
        # Aim at the midpoint of the sloped diamond edge facing the source.
        left = (dst["cx"] - dst["width"] / 2.0, dst["cy"])
        top = (dst["cx"], dst["cy"] - DIAMOND_HALF_HEIGHT)
        bottom = (dst["cx"], dst["cy"] + DIAMOND_HALF_HEIGHT)
        anchor = (
            (left[0] + top[0]) / 2.0,
            (left[1] + top[1]) / 2.0,
        ) if source in TOP_ROW else (
            (left[0] + bottom[0]) / 2.0,
            (left[1] + bottom[1]) / 2.0,
        )
        return [
            (src["cx"] + src["width"] / 2.0, src["cy"]),
            anchor,
        ]

    start = (src["cx"] + src["width"] / 2.0, src["cy"])
    end = (dst["cx"] - dst["width"] / 2.0, dst["cy"])
    if abs(start[1] - end[1]) > 1:
        # The branch nodes sit above and below the shared comparison node, so
        # the edge is routed as a bracket rather than a diagonal that would
        # cross the other branch.
        elbow_x = start[0] + (end[0] - start[0]) / 2.0
        return [start, (elbow_x, start[1]), (elbow_x, end[1]), end]
    return [start, end]


def render_svg() -> str:
    """Return the rendered SVG figure.

    Returns:
        The SVG document as text.
    """
    layout = _layout()
    boxes = layout["boxes"]
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '
            f'{_fmt(layout["width"])} {_fmt(layout["height"])}" '
            f'width="{_fmt(layout["width"])}" height="{_fmt(layout["height"])}" '
            'role="img" aria-labelledby="figure-title figure-desc">'
        ),
        "  <title id=\"figure-title\">Paper 2 concept pipeline</title>",
        (
            "  <desc id=\"figure-desc\">Paper 1 subtypes and harmonized "
            "longitudinal data feed trajectory models and survival models; both "
            "are compared subtype-aware against subtype-agnostic, validated on "
            "held-out cohorts, and converted into a trial-enrichment "
            "simulation.</desc>"
        ),
        "  <defs>",
        (
            '    <marker id="arrowhead" markerWidth="12" markerHeight="10" '
            'refX="10" refY="5" orient="auto" markerUnits="userSpaceOnUse">'
        ),
        (
            f'      <path d="M 0 0 L 12 5 L 0 10 z" fill="{EDGE_COLOR}"/>'
        ),
        "    </marker>",
        "  </defs>",
        (
            f'  <rect x="0" y="0" width="{_fmt(layout["width"])}" '
            f'height="{_fmt(layout["height"])}" fill="#ffffff"/>'
        ),
        (
            f'  <text x="{_fmt(MARGIN)}" y="{_fmt(TITLE_SIZE + 8)}" '
            f'font-family="{FONT_FAMILY}" font-size="{TITLE_SIZE}" '
            f'font-weight="bold" fill="{TEXT_COLOR}">'
            "Paper 2 concept pipeline: from Paper 1 subtypes to trial design</text>"
        ),
    ]

    for source, target in EDGES:
        points = _edge_points(source, target, layout)
        path = " ".join(
            ("M" if index == 0 else "L") + f" {_fmt(x)} {_fmt(y)}"
            for index, (x, y) in enumerate(points)
        )
        parts.append(
            f'  <path d="{path}" fill="none" stroke="{EDGE_COLOR}" '
            'stroke-width="2" marker-end="url(#arrowhead)"/>'
        )

    for node_id, (kind, lines) in NODES.items():
        box = boxes[node_id]
        fill, stroke = STYLES[kind]
        if kind == "decision":
            half_w = box["width"] / 2.0
            half_h = DIAMOND_HALF_HEIGHT
            points = " ".join(
                f"{_fmt(x)},{_fmt(y)}"
                for x, y in (
                    (box["cx"], box["cy"] - half_h),
                    (box["cx"] + half_w, box["cy"]),
                    (box["cx"], box["cy"] + half_h),
                    (box["cx"] - half_w, box["cy"]),
                )
            )
            parts.append(
                f'  <polygon points="{points}" fill="{fill}" stroke="{stroke}" '
                'stroke-width="2"/>'
            )
        else:
            parts.append(
                f'  <rect x="{_fmt(box["cx"] - box["width"] / 2.0)}" '
                f'y="{_fmt(box["cy"] - box["height"] / 2.0)}" '
                f'width="{_fmt(box["width"])}" height="{_fmt(box["height"])}" '
                f'rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            )
        first_baseline = box["cy"] - (len(lines) - 1) * LINE_HEIGHT / 2.0 + FONT_SIZE / 3.0
        for index, line in enumerate(lines):
            parts.append(
                f'  <text x="{_fmt(box["cx"])}" '
                f'y="{_fmt(first_baseline + index * LINE_HEIGHT)}" '
                f'font-family="{FONT_FAMILY}" font-size="{FONT_SIZE}" '
                f'fill="{TEXT_COLOR}" text-anchor="middle">{_escape(line)}</text>'
            )

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def _escape(text: str) -> str:
    """Escape the characters that are special in XML text.

    Args:
        text: The text to escape.

    Returns:
        The escaped text.
    """
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def _mermaid_blocks(text: str) -> list:
    """Return every fenced Mermaid block found in a document.

    Args:
        text: The document text.

    Returns:
        The list of block contents, without the fences.
    """
    blocks = []
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        if lines[index].strip() == "```mermaid":
            body = []
            index += 1
            while index < len(lines) and lines[index].strip() != "```":
                body.append(lines[index].rstrip())
                index += 1
            blocks.append("\n".join(body))
        index += 1
    return blocks


def figure_problems(root: Path = None) -> list:
    """Return the ways in which the tracked figure and its source disagree.

    Args:
        root: The repository root to inspect. Defaults to the repository that
            contains this script.

    Returns:
        A list of human-readable problems; empty when everything matches.
    """
    root = Path(root) if root is not None else REPO_ROOT
    figure_path = root / FIGURE_RELPATH
    problems = []

    if not figure_path.exists():
        problems.append(f"missing tracked figure: {FIGURE_RELPATH.as_posix()}")
    else:
        tracked = figure_path.read_bytes()
        rendered = render_svg().encode("utf-8")
        if tracked != rendered:
            problems.append(
                "tracked figure differs from a fresh rendering; "
                f"run `python tools/render_concept_figure.py`"
            )

    expected = canonical_mermaid()
    for relpath in MERMAID_EMBEDDER_RELPATHS:
        path = root / relpath
        if not path.exists():
            problems.append(f"missing document: {relpath.as_posix()}")
            continue
        blocks = _mermaid_blocks(path.read_text(encoding="utf-8"))
        matches = [block for block in blocks if block.strip() == expected.strip()]
        if len(matches) != 1:
            problems.append(
                f"{relpath.as_posix()}: expected the canonical pipeline Mermaid "
                f"block exactly once, found {len(matches)} in {len(blocks)} block(s)"
            )
    return problems


def check(root: Path = None) -> int:
    """Verify the tracked figure and the embedded Mermaid sources.

    Args:
        root: The repository root to inspect. Defaults to the repository that
            contains this script.

    Returns:
        ``0`` when every tracked copy matches, ``1`` otherwise.
    """
    problems = figure_problems(root)
    if problems:
        print("FAIL: the tracked concept figure is not in sync with its source")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print(
        "PASS: the tracked concept figure matches a fresh rendering and both "
        "Mermaid sources match the canonical pipeline"
    )
    return 0


def main(argv: list) -> int:
    """Run the renderer or the consistency check.

    Args:
        argv: The command-line arguments, excluding the program name.

    Returns:
        The process exit status.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify the tracked figure and Mermaid sources instead of writing",
    )
    args = parser.parse_args(argv)

    if args.check:
        return check()

    figure_path = REPO_ROOT / FIGURE_RELPATH
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure_path.write_text(render_svg(), encoding="utf-8")
    print(f"wrote {FIGURE_RELPATH.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
